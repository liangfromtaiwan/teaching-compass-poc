"""
Session 管理器
處理數據載入、緩存和查詢邏輯
實現兩階段載入策略
"""
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import Counter
from src.db_manager import DatabaseManager
from src.plan_generator import AnalysisPlan


class SessionManager:
    """Session 管理器"""
    
    def __init__(self, db_path: str = "data/teaching_compass.db", read_only: bool = False):
        """初始化 Session"""
        self.db = DatabaseManager(db_path, read_only=read_only)
        self.session_data = []
        self.grammar_data = []
        self.error_data = []
        self.turn_data = []
        self.session_start_time = datetime.now()
        self.session_duration = timedelta(minutes=30)
        
        # 載入階段 1 數據
        self._load_stage1_data()
    
    def _load_stage1_data(self):
        """階段 1：載入 session 和文法分析數據"""
        # 載入對話 sessions
        self.session_data = self.db.query("""
            SELECT * FROM dialogue_data
            ORDER BY timestamp DESC
            LIMIT 10000
        """)
        
        # 載入文法分析
        self.grammar_data = self.db.query("""
            SELECT * FROM grammar_analysis
            LIMIT 10000
        """)
        
        # 載入錯誤詳情
        self.error_data = self.db.query("""
            SELECT * FROM grammar_errors
            LIMIT 10000
        """)
        
        print(f"✓ 階段 1 數據載入完成:")
        print(f"  - Sessions: {len(self.session_data)}")
        print(f"  - Grammar analyses: {len(self.grammar_data)}")
        print(f"  - Errors: {len(self.error_data)}")
    
    def _load_turn_data(self, session_ids: List[str]):
        """階段 2：按需載入對話 turns"""
        if not session_ids:
            return
        
        placeholders = ",".join(["?" for _ in session_ids])
        sql = f"""
            SELECT * FROM dialogue_turns
            WHERE session_id IN ({placeholders})
            AND speaker = 'user'
            ORDER BY session_id, turn_index
            LIMIT 50000
        """
        
        new_turns = self.db.query(sql, tuple(session_ids))
        
        # 合併到現有數據（避免重複）
        existing_ids = {t["id"] for t in self.turn_data}
        for turn in new_turns:
            if turn["id"] not in existing_ids:
                self.turn_data.append(turn)
        
        print(f"✓ 載入 {len(new_turns)} 個對話 turns")
    
    def is_session_valid(self) -> bool:
        """檢查 session 是否仍然有效"""
        return datetime.now() - self.session_start_time < self.session_duration
    
    def execute_plan(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """
        執行分析計劃
        
        Args:
            plan: 分析計劃
        
        Returns:
            分析結果
        """
        if plan.analysis_type == "utterance_list":
            return self._execute_utterance_list(plan)
        elif plan.analysis_type == "error_analysis":
            return self._execute_error_analysis(plan)
        elif plan.analysis_type == "usage_check":
            return self._execute_usage_check(plan)
        elif plan.analysis_type == "student_profile":
            return self._execute_student_profile(plan)
        elif plan.analysis_type == "aggregate":
            return self._execute_aggregate(plan)
        else:
            return {"error": f"不支援的分析類型: {plan.analysis_type}"}
    
    def _execute_utterance_list(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """執行 UC-01: 回答列表"""
        
        # 過濾 sessions
        filtered_sessions = self._filter_sessions(plan)
        session_ids = [s["id"] for s in filtered_sessions]
        
        # 載入 turn 數據
        self._load_turn_data(session_ids)
        
        # 查找對應的問答對
        qa_pairs = []
        
        if plan.utterance_filter and plan.utterance_filter.get("agent_utterance_contains"):
            # 如果指定了特定問題，查找對應的回答
            agent_question = plan.utterance_filter.get("agent_utterance_contains")
            
            # 找出所有 agent turns
            agent_turns = [
                t for t in self.db.query("SELECT * FROM dialogue_turns WHERE speaker = 'agent'")
                if agent_question.lower() in t["utterance"].lower()
            ]
            
            # 找出對應的 user 回答
            for agent_turn in agent_turns:
                # 找下一個 user turn
                user_turn = next(
                    (t for t in self.turn_data 
                     if t["session_id"] == agent_turn["session_id"] 
                     and t["turn_index"] == agent_turn["turn_index"] + 1
                     and t["speaker"] == "user"),
                    None
                )
                
                if user_turn:
                    # 找學生名字
                    session = next((s for s in self.session_data if s["id"] == user_turn["session_id"]), None)
                    if session:
                        qa_pairs.append({
                            "user_id": session["user_id"],
                            "user_name": session["user_name"],
                            "class_id": session["class_id"],
                            "question": agent_turn["utterance"],
                            "utterance": user_turn["utterance"],
                            "turn_id": user_turn["id"],
                            "session_id": user_turn["session_id"],
                        })
        else:
            # 如果沒有指定問題，顯示所有學生的所有回答
            # 找出所有 user turns（學生的回答）
            user_turns = [t for t in self.turn_data if t["speaker"] == "user"]
            
            for user_turn in user_turns:
                # 找對應的 session
                session = next((s for s in self.session_data if s["id"] == user_turn["session_id"]), None)
                if session:
                    # 找對應的 agent question（前一個 agent turn）
                    agent_turn = next(
                        (t for t in self.turn_data 
                         if t["session_id"] == user_turn["session_id"] 
                         and t["turn_index"] == user_turn["turn_index"] - 1
                         and t["speaker"] == "agent"),
                        None
                    )
                    
                    qa_pairs.append({
                        "user_id": session["user_id"],
                        "user_name": session["user_name"],
                        "class_id": session["class_id"],
                        "question": agent_turn["utterance"] if agent_turn else "未知問題",
                        "utterance": user_turn["utterance"],
                        "turn_id": user_turn["id"],
                        "session_id": user_turn["session_id"],
                    })
        
        # 限制數量（如果設置了 limit）
        if plan.limit and plan.limit < len(qa_pairs):
            qa_pairs = qa_pairs[:plan.limit]
        
        return {
            "analysis_type": "utterance_list",
            "question": plan.question,
            "total_count": len(qa_pairs),
            "answers": qa_pairs,
            "needs_evaluation": plan.evaluate_quality,
        }
    
    def _execute_error_analysis(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """執行 UC-03: 錯誤分析"""
        
        # 過濾錯誤數據
        filtered_errors = self.error_data
        
        if plan.class_ids:
            # 需要 join session 數據
            class_sessions = [s["id"] for s in self.session_data if s["class_id"] in plan.class_ids]
            filtered_errors = [e for e in filtered_errors if e["session_id"] in class_sessions]
        
        # 統計錯誤類型
        error_types = {}
        for error in filtered_errors:
            error_type = error.get("error_type", "unknown")
            if error_type not in error_types:
                error_types[error_type] = []
            error_types[error_type].append(error)
        
        # 排序
        top_errors = sorted(
            error_types.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )[:plan.limit]
        
        return {
            "analysis_type": "error_analysis",
            "question": plan.question,
            "total_errors": len(filtered_errors),
            "error_types": [
                {
                    "type": error_type,
                    "count": len(errors),
                    "examples": errors[:5]
                }
                for error_type, errors in top_errors
            ],
            "all_errors": filtered_errors[:plan.limit],
        }
    
    def _execute_usage_check(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """執行 UC-02/04: 使用確認"""
        
        # 過濾 sessions
        filtered_sessions = self._filter_sessions(plan)
        session_ids = [s["id"] for s in filtered_sessions]
        
        # 載入 turn 數據
        self._load_turn_data(session_ids)
        
        # 簡化版：查找包含特定語法的句子
        target_grammar = plan.target_grammar or "past"
        
        matching_utterances = [
            {
                "user_id": s["user_id"],
                "user_name": s["user_name"],
                "utterance": t["utterance"],
                "session_id": t["session_id"],
            }
            for t in self.turn_data
            for s in self.session_data
            if t["session_id"] == s["id"] and target_grammar.lower() in t["utterance"].lower()
        ][:plan.limit]
        
        return {
            "analysis_type": "usage_check",
            "question": plan.question,
            "target": target_grammar,
            "total_found": len(matching_utterances),
            "examples": matching_utterances,
        }
    
    def _execute_student_profile(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """執行 UC-05: 個別學生分析"""

        if not plan.user_ids:
            return {"error": "需要指定學生 ID"}

        user_id = plan.user_ids[0]

        # 找學生的所有 sessions
        student_sessions = [s for s in self.session_data if s["user_id"] == user_id]
        session_ids = [s["id"] for s in student_sessions]

        # 載入對話 turns
        self._load_turn_data(session_ids)

        # 找學生的所有回答
        student_turns = [t for t in self.turn_data if t["session_id"] in session_ids]

        # 找學生的錯誤
        student_errors = [e for e in self.error_data if e["user_id"] == user_id]

        # 統計常見錯誤
        error_types = {}
        for error in student_errors:
            error_type = error.get("error_type", "unknown")
            error_types[error_type] = error_types.get(error_type, 0) + 1

        student_name = student_sessions[0]["user_name"] if student_sessions else "Unknown"

        # === 新增：詞頻分析 ===
        stop_words = {"i", "a", "an", "the", "is", "am", "are", "was", "were", "be",
                       "in", "on", "at", "to", "for", "of", "and", "but", "or", "my",
                       "it", "do", "did", "have", "has", "with", "this", "that", "very"}
        all_words = []
        for t in student_turns:
            words = t.get("utterance", "").lower().split()
            all_words.extend([w.strip(".,!?\"'") for w in words if w.strip(".,!?\"'") not in stop_words and len(w.strip(".,!?\"'")) > 1])
        word_freq = Counter(all_words).most_common(10)

        # === 新增：重複錯誤分析 ===
        repeated_errors = []
        for error_type, count in error_types.items():
            if count >= 2:
                examples = [e for e in student_errors if e.get("error_type") == error_type][:3]
                repeated_errors.append({
                    "error_type": error_type,
                    "count": count,
                    "examples": examples,
                })

        # === 新增：Session 時間線 ===
        session_timeline = []
        sorted_sessions = sorted(student_sessions, key=lambda s: s.get("timestamp", ""))
        for sess in sorted_sessions:
            sess_errors = [e for e in student_errors if e.get("session_id") == sess["id"]]
            session_timeline.append({
                "session_id": sess["id"],
                "timestamp": sess.get("timestamp", ""),
                "error_count": len(sess_errors),
                "turn_count": sess.get("turn_count", 0),
            })

        return {
            "analysis_type": "student_profile",
            "question": plan.question,
            "user_id": user_id,
            "user_name": student_name,
            "total_sessions": len(student_sessions),
            "total_utterances": len(student_turns),
            "total_errors": len(student_errors),
            "common_errors": [
                {"error_type": error_type, "count": count}
                for error_type, count in sorted(error_types.items(), key=lambda x: x[1], reverse=True)
            ],
            "recent_utterances": student_turns[:10],
            "recent_errors": student_errors[:10],
            "word_frequency": word_freq,
            "repeated_errors": repeated_errors,
            "session_timeline": session_timeline,
        }
    
    def _execute_aggregate(self, plan: AnalysisPlan) -> Dict[str, Any]:
        """執行 UC-06: 整體概覽"""

        filtered_sessions = self._filter_sessions(plan)
        session_ids = [s["id"] for s in filtered_sessions]

        # 載入 turn 數據
        self._load_turn_data(session_ids)

        # 統計班級
        class_stats = {}
        for session in filtered_sessions:
            class_id = session["class_id"]
            if class_id not in class_stats:
                class_stats[class_id] = {
                    "student_count": 0,
                    "session_count": 0,
                    "students": set()
                }
            class_stats[class_id]["session_count"] += 1
            class_stats[class_id]["students"].add(session["user_id"])

        for class_id in class_stats:
            class_stats[class_id]["student_count"] = len(class_stats[class_id]["students"])
            class_stats[class_id]["students"] = list(class_stats[class_id]["students"])

        # === 新增：每位學生的詳細統計 ===
        stop_words = {"i", "a", "an", "the", "is", "am", "are", "was", "were", "be",
                       "in", "on", "at", "to", "for", "of", "and", "but", "or", "my",
                       "it", "do", "did", "have", "has", "with", "this", "that", "very"}

        student_metrics = {}
        for sess in filtered_sessions:
            uid = sess["user_id"]
            uname = sess["user_name"]
            if uid not in student_metrics:
                student_metrics[uid] = {
                    "user_name": uname,
                    "session_count": 0,
                    "total_words": 0,
                    "total_utterances": 0,
                    "unique_words": set(),
                    "total_errors": 0,
                }
            student_metrics[uid]["session_count"] += 1

        # 詞彙與發言量統計
        for t in self.turn_data:
            if t["session_id"] in session_ids and t.get("speaker") == "user":
                sess = next((s for s in filtered_sessions if s["id"] == t["session_id"]), None)
                if sess:
                    uid = sess["user_id"]
                    if uid in student_metrics:
                        words = t.get("utterance", "").lower().split()
                        cleaned = [w.strip(".,!?\"'") for w in words if len(w.strip(".,!?\"'")) > 1]
                        student_metrics[uid]["total_words"] += len(cleaned)
                        student_metrics[uid]["total_utterances"] += 1
                        student_metrics[uid]["unique_words"].update(
                            w for w in cleaned if w not in stop_words
                        )

        # 錯誤統計
        for e in self.error_data:
            if e["session_id"] in session_ids:
                uid = e.get("user_id")
                if uid and uid in student_metrics:
                    student_metrics[uid]["total_errors"] += 1

        # 轉換 set 為 count
        student_stats_list = []
        for uid, m in student_metrics.items():
            m["unique_word_count"] = len(m["unique_words"])
            m["error_rate"] = round(m["total_errors"] / max(m["session_count"], 1), 2)
            m["avg_words_per_utterance"] = round(m["total_words"] / max(m["total_utterances"], 1), 1)
            m["user_id"] = uid
            del m["unique_words"]  # 不需要傳完整 set
            student_stats_list.append(m)

        # 班級平均
        total_students = len(student_stats_list) or 1
        avg_unique_words = round(sum(s["unique_word_count"] for s in student_stats_list) / total_students, 1)
        avg_error_rate = round(sum(s["error_rate"] for s in student_stats_list) / total_students, 2)
        avg_utterances = round(sum(s["total_utterances"] for s in student_stats_list) / total_students, 1)

        # 標準差（error rate）
        mean_er = avg_error_rate
        variance = sum((s["error_rate"] - mean_er) ** 2 for s in student_stats_list) / total_students
        error_rate_std = round(variance ** 0.5, 2)

        return {
            "analysis_type": "aggregate",
            "question": plan.question,
            "total_sessions": len(filtered_sessions),
            "class_statistics": class_stats,
            "student_stats": student_stats_list,
            "vocab_stats": {
                "avg_unique_words": avg_unique_words,
                "top_students": sorted(student_stats_list, key=lambda x: x["unique_word_count"], reverse=True)[:5],
                "bottom_students": sorted(student_stats_list, key=lambda x: x["unique_word_count"])[:3],
            },
            "error_stats": {
                "avg_error_rate": avg_error_rate,
                "error_rate_std": error_rate_std,
                "highest_error": sorted(student_stats_list, key=lambda x: x["error_rate"], reverse=True)[:3],
                "lowest_error": sorted(student_stats_list, key=lambda x: x["error_rate"])[:3],
            },
            "speaking_stats": {
                "avg_utterances_per_student": avg_utterances,
                "most_active": sorted(student_stats_list, key=lambda x: x["total_utterances"], reverse=True)[:3],
                "least_active": sorted(student_stats_list, key=lambda x: x["total_utterances"])[:3],
            },
        }
    
    def _filter_sessions(self, plan: AnalysisPlan) -> List[Dict[str, Any]]:
        """根據計劃過濾 sessions"""
        filtered = self.session_data
        
        if plan.class_ids:
            filtered = [s for s in filtered if s["class_id"] in plan.class_ids]
        
        if plan.user_ids:
            filtered = [s for s in filtered if s["user_id"] in plan.user_ids]
        
        if plan.date_range:
            # TODO: 實現日期過濾
            pass
        
        return filtered
    
    def get_grammar_usage_stats(self, class_id: str) -> List[Dict[str, Any]]:
        """
        UC-04: 取得已教授語法的使用統計
        驗證教過的語法/表達是否真正被使用
        """
        # 已教授語法清單與偵測標記
        taught_patterns = [
            {
                "name": "過去式 (Past Tense)",
                "grammar_key": "past_tense",
                "markers": ["went", "played", "watched", "studied", "visited", "ate", "had", "made", "came", "did"],
                "error_type": "tense_error",
            },
            {
                "name": "冠詞 (Articles)",
                "grammar_key": "articles",
                "markers": [" a ", " an ", " the "],
                "error_type": "article_error",
            },
            {
                "name": "主謂一致 (Subject-Verb Agreement)",
                "grammar_key": "sv_agreement",
                "markers": [" is ", " are ", " was ", " were ", " has ", " plays ", " likes ", " wants "],
                "error_type": "subject_verb_agreement",
            },
            {
                "name": "語序 (Word Order)",
                "grammar_key": "word_order",
                "markers": ["'s ", "my ", "his ", "her "],
                "error_type": "word_order",
            },
        ]

        # 過濾出該班級的 sessions
        class_sessions = [s for s in self.session_data if s["class_id"] == class_id]
        class_session_ids = [s["id"] for s in class_sessions]
        class_student_ids = list(set(s["user_id"] for s in class_sessions))

        # 載入 turn 數據
        self._load_turn_data(class_session_ids)

        # 該班學生的所有回答
        class_turns = [t for t in self.turn_data
                       if t["session_id"] in class_session_ids and t.get("speaker") == "user"]

        # 該班的錯誤
        class_errors = [e for e in self.error_data if e["session_id"] in class_session_ids]

        results = []
        for pattern in taught_patterns:
            # 統計使用次數與使用學生
            usage_count = 0
            students_used = set()
            for t in class_turns:
                utterance = f" {t.get('utterance', '').lower()} "
                if any(m.lower() in utterance for m in pattern["markers"]):
                    usage_count += 1
                    sess = next((s for s in class_sessions if s["id"] == t["session_id"]), None)
                    if sess:
                        students_used.add(sess["user_id"])

            # 統計錯誤數
            error_count = len([e for e in class_errors if e.get("error_type") == pattern["error_type"]])

            # 計算正確率
            total_attempts = usage_count + error_count
            accuracy = round((usage_count / max(total_attempts, 1)) * 100, 1)

            # 狀態判定
            if accuracy >= 80:
                status = "掌握"
                status_emoji = "🟢"
            elif accuracy >= 50:
                status = "練習中"
                status_emoji = "🟡"
            else:
                status = "需加強"
                status_emoji = "🔴"

            results.append({
                "name": pattern["name"],
                "grammar_key": pattern["grammar_key"],
                "students_used": len(students_used),
                "total_students": len(class_student_ids),
                "usage_count": usage_count,
                "error_count": error_count,
                "accuracy": accuracy,
                "status": status,
                "status_emoji": status_emoji,
            })

        return results

    def get_classes(self) -> List[str]:
        """獲取所有班級"""
        return self.db.get_classes()
    
    def get_students(self, class_id: str) -> List[Dict[str, str]]:
        """獲取班級學生"""
        return self.db.get_students(class_id)
    
    def get_agent_questions(self, class_id: str) -> List[str]:
        """獲取 AI 問過的問題"""
        return self.db.get_agent_questions(class_id)
