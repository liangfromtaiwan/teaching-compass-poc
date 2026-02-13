"""
分析計劃生成器
將教師的自然語言問題轉換為結構化的分析計劃
"""
from typing import Dict, Any, Optional, List
from pydantic import BaseModel
from datetime import datetime
import json


class AnalysisPlan(BaseModel):
    """分析計劃數據模型"""
    plan_id: str
    question: str
    analysis_type: str  # utterance_list, error_analysis, usage_check, student_profile, aggregate, timeseries
    date_range: Optional[Dict[str, str]] = None
    class_ids: Optional[List[str]] = None
    user_ids: Optional[List[str]] = None
    utterance_filter: Optional[Dict[str, Any]] = None
    limit: int = 50
    evaluate_quality: bool = False
    target_grammar: Optional[str] = None
    target_expression: Optional[str] = None


class PlanGenerator:
    """分析計劃生成器"""
    
    def __init__(self):
        self.plan_counter = 0
    
    def generate_plan_id(self) -> str:
        """生成唯一的計劃 ID"""
        self.plan_counter += 1
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"plan_{timestamp}_{self.plan_counter:03d}"
    
    def create_plan_from_question(
        self,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """
        從自然語言問題創建分析計劃
        
        Args:
            question: 教師的自然語言問題
            context: 上下文信息（班級、學生等）
        
        Returns:
            AnalysisPlan: 結構化的分析計劃
        """
        # 簡化版：使用關鍵字匹配來判斷分析類型
        # 在完整版中，這裡會調用 LLM 來生成計劃
        
        question_lower = question.lower()
        
        # 判斷分析類型
        analysis_type = self._detect_analysis_type(question_lower)
        
        # 構建計劃
        plan = AnalysisPlan(
            plan_id=self.generate_plan_id(),
            question=question,
            analysis_type=analysis_type,
            class_ids=[context.get("class_id")] if context.get("class_id") else None,
            user_ids=[context.get("user_id")] if context.get("user_id") else None,
        )
        
        # 根據分析類型設置特定參數
        if analysis_type == "utterance_list":
            plan = self._configure_utterance_list(plan, question, context)
        elif analysis_type == "error_analysis":
            plan = self._configure_error_analysis(plan, question, context)
        elif analysis_type == "usage_check":
            plan = self._configure_usage_check(plan, question, context)
        elif analysis_type == "student_profile":
            plan = self._configure_student_profile(plan, question, context)
        elif analysis_type == "aggregate":
            plan = self._configure_aggregate(plan, question, context)
        
        return plan
    
    def _detect_analysis_type(self, question: str) -> str:
        """檢測分析類型"""
        
        # UC-01: 回答列表
        if any(kw in question for kw in ["回答", "答案", "answer", "response", "說了什麼"]):
            return "utterance_list"
        
        # UC-02: 好的範例
        if any(kw in question for kw in ["範例", "example", "好的", "優秀", "使用了"]):
            return "usage_check"
        
        # UC-03: 錯誤分析
        if any(kw in question for kw in ["錯誤", "error", "mistake", "問題", "弱點", "常犯"]):
            return "error_analysis"
        
        # UC-04: 使用確認
        if any(kw in question for kw in ["用了", "使用", "有沒有用", "是否使用", "usage"]):
            return "usage_check"
        
        # UC-05: 個別學生
        if any(kw in question for kw in ["學生", "student", "個別", "individual", "的狀況"]):
            return "student_profile"
        
        # UC-06: 整體概覽
        if any(kw in question for kw in ["整體", "全班", "class", "overview", "統計", "趨勢"]):
            return "aggregate"
        
        # 默認
        return "utterance_list"
    
    def _configure_utterance_list(
        self,
        plan: AnalysisPlan,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """配置 UC-01: 回答列表"""
        
        # 檢查是否指定了特定問題
        agent_question = context.get("agent_question")
        # 如果問題中包含「所有回答」或「所有學生」，不設置過濾器
        if agent_question and "所有" not in question and "all" not in question.lower():
            plan.utterance_filter = {
                "agent_utterance_contains": agent_question,
                "speaker": "user"
            }
        # 否則不設置 utterance_filter，這樣會顯示所有回答
        
        plan.evaluate_quality = True
        plan.limit = 10000  # 顯示所有回答（設置一個很大的數字）
        
        return plan
    
    def _configure_error_analysis(
        self,
        plan: AnalysisPlan,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """配置 UC-03: 錯誤分析"""
        plan.limit = 20
        return plan
    
    def _configure_usage_check(
        self,
        plan: AnalysisPlan,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """配置 UC-02/04: 使用確認"""
        
        # 嘗試從問題中提取目標語法或表達
        # 簡化版：使用關鍵字
        if "past tense" in question.lower() or "過去式" in question:
            plan.target_grammar = "past_tense"
        
        plan.limit = 20
        return plan
    
    def _configure_student_profile(
        self,
        plan: AnalysisPlan,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """配置 UC-05: 個別學生分析"""
        
        # 確保有指定學生
        if not plan.user_ids:
            # 嘗試從問題中提取學生名
            pass
        
        plan.limit = 30
        return plan
    
    def _configure_aggregate(
        self,
        plan: AnalysisPlan,
        question: str,
        context: Dict[str, Any]
    ) -> AnalysisPlan:
        """配置 UC-06: 整體概覽"""
        return plan
    
    def plan_to_dict(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """將計劃轉換為字典"""
        return plan.model_dump()
    
    def plan_to_json(self, plan: AnalysisPlan) -> str:
        """將計劃轉換為 JSON"""
        return plan.model_dump_json(indent=2)


# 預定義的示例計劃（用於快速測試）
EXAMPLE_PLANS = {
    "uc01_answer_list": {
        "question": "顯示所有學生對 'What did you do last weekend?' 的回答",
        "analysis_type": "utterance_list",
        "utterance_filter": {
            "agent_utterance_contains": "What did you do last weekend?",
            "speaker": "user"
        },
        "evaluate_quality": True,
        "limit": 100,
    },
    "uc03_common_errors": {
        "question": "找出全班最常犯的文法錯誤",
        "analysis_type": "error_analysis",
        "limit": 20,
    },
    "uc05_student_profile": {
        "question": "分析田中太郎的學習狀況",
        "analysis_type": "student_profile",
        "user_ids": ["u001"],
        "limit": 30,
    },
}
