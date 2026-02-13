"""
Teaching Compass API Server
提供分析服務的 REST API
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional
import os
from dotenv import load_dotenv

from src.session_manager import SessionManager
from src.plan_generator import PlanGenerator, AnalysisPlan
from src.llm_engine import LLMAnalysisEngine

# 載入環境變數
load_dotenv()

app = FastAPI(title="Teaching Compass API", version="1.0.0")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生產環境應該設置具體的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局變量（在實際生產環境中應該使用依賴注入）
session_manager = None
plan_generator = None
llm_engine = None


def ensure_services_initialized():
    """初始化服務"""
    global session_manager, plan_generator, llm_engine
    
    if session_manager is None:
        # API 服務器使用只讀模式連接數據庫，避免與 Streamlit 應用衝突
        session_manager = SessionManager(read_only=True)
    
    if plan_generator is None:
        plan_generator = PlanGenerator()
    
    if llm_engine is None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            llm_engine = LLMAnalysisEngine(api_key)
        else:
            llm_engine = None


# 請求模型
class AnalysisRequest(BaseModel):
    question: str
    context: Dict[str, Any]
    class_id: Optional[str] = None
    user_id: Optional[str] = None


class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: Optional[str] = None


class ChatRequest(BaseModel):
    message: str
    context: Dict[str, Any]
    chat_history: Optional[list] = None


@app.on_event("startup")
async def startup_event():
    """應用啟動時初始化服務（延遲數據庫連接）"""
    # 不在此處初始化，改為在首次請求時初始化，避免數據庫鎖衝突
    # init_services()
    pass


@app.get("/")
async def root():
    """根路徑"""
    return {"message": "Teaching Compass API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    """健康檢查"""
    return {"status": "healthy"}


@app.post("/api/analyze")
async def analyze(request: AnalysisRequest):
    """
    執行分析請求
    
    Args:
        request: 分析請求，包含問題和上下文
        
    Returns:
        分析結果
    """
    try:
        ensure_services_initialized()
        
        # 創建分析計劃
        plan = plan_generator.create_plan_from_question(
            request.question,
            request.context
        )
        
        # 執行計劃
        result = session_manager.execute_plan(plan)
        
        # LLM 增強
        if plan.analysis_type == "utterance_list" and plan.evaluate_quality:
            if llm_engine and result.get("answers"):
                question_text = result["answers"][0].get("question", request.question)
                evaluated_answers = llm_engine.evaluate_answers(
                    question_text,
                    result["answers"]
                )
                result["answers"] = evaluated_answers

        elif plan.analysis_type == "error_analysis":
            if llm_engine and result.get("all_errors"):
                class_id = request.context.get("class_id")
                usage_stats = None
                if class_id:
                    usage_stats = session_manager.get_grammar_usage_stats(class_id)
                analysis = llm_engine.analyze_errors(result["all_errors"], usage_stats=usage_stats)
                result.update(analysis)

        elif plan.analysis_type == "student_profile":
            if llm_engine:
                profile = llm_engine.generate_student_profile(
                    result["user_name"],
                    result
                )
                result.update(profile)

        elif plan.analysis_type == "aggregate":
            if llm_engine:
                insights = llm_engine.generate_aggregate_insights(result)
                result.update(insights)
        
        # 生成結果摘要
        result_summary = _generate_result_summary(result, plan)
        
        return {
            "success": True,
            "result": result,
            "plan": {
                "analysis_type": plan.analysis_type,
                "question": plan.question,
            },
            "summary": result_summary
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失敗: {str(e)}")


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """
    處理聊天消息
    
    Args:
        request: 聊天請求，包含消息和上下文
        
    Returns:
        聊天回復
    """
    try:
        ensure_services_initialized()
        
        # 創建分析計劃
        plan = plan_generator.create_plan_from_question(
            request.message,
            request.context
        )
        
        # 執行計劃
        result = session_manager.execute_plan(plan)
        
        # LLM 增強
        if plan.analysis_type == "utterance_list" and plan.evaluate_quality:
            if llm_engine and result.get("answers"):
                question_text = result["answers"][0].get("question", request.message)
                evaluated_answers = llm_engine.evaluate_answers(
                    question_text,
                    result["answers"]
                )
                result["answers"] = evaluated_answers

        elif plan.analysis_type == "error_analysis":
            if llm_engine and result.get("all_errors"):
                class_id = request.context.get("class_id")
                usage_stats = None
                if class_id:
                    usage_stats = session_manager.get_grammar_usage_stats(class_id)
                analysis = llm_engine.analyze_errors(result["all_errors"], usage_stats=usage_stats)
                result.update(analysis)

        elif plan.analysis_type == "student_profile":
            if llm_engine:
                profile = llm_engine.generate_student_profile(
                    result["user_name"],
                    result
                )
                result.update(profile)

        elif plan.analysis_type == "aggregate":
            if llm_engine:
                insights = llm_engine.generate_aggregate_insights(result)
                result.update(insights)
        
        # 生成結果摘要
        result_summary = _generate_result_summary(result, plan)
        
        return {
            "success": True,
            "message": result_summary,
            "result": result,
            "plan": {
                "analysis_type": plan.analysis_type,
                "question": plan.question,
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"處理失敗: {str(e)}",
            "error": str(e)
        }


def _generate_result_summary(result: Dict[str, Any], plan: AnalysisPlan) -> str:
    """生成分析結果的簡短摘要"""
    analysis_type = result.get("analysis_type")
    
    if analysis_type == "utterance_list":
        count = result.get("total_count", len(result.get("answers", [])))
        return f"✅ 找到了 {count} 個學生回答"
    elif analysis_type == "error_analysis":
        error_count = len(result.get("all_errors", []))
        return f"✅ 分析了 {error_count} 個錯誤，已生成詳細報告"
    elif analysis_type == "student_profile":
        student_name = result.get("user_name", "學生")
        return f"✅ 已完成 {student_name} 的學習分析"
    elif analysis_type == "aggregate":
        return "✅ 已完成整體統計分析"
    elif analysis_type == "usage_check":
        count = result.get("total_found", 0)
        return f"✅ 找到了 {count} 個使用範例"
    else:
        return "✅ 分析完成"


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
