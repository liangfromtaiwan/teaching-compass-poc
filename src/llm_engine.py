"""
LLM 分析引擎 - 簡化版
使用規則引擎進行分析，不依賴外部 API
"""
import os
from typing import Dict, Any, List, Optional


class LLMAnalysisEngine:
    """LLM 分析引擎（簡化版）"""

    def __init__(self, api_key: Optional[str] = None):
        """初始化引擎"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.model = os.getenv("LLM_MODEL", "claude-3-5-sonnet-20241022")
        self.max_tokens = int(os.getenv("LLM_MAX_TOKENS", "4096"))
        self.temperature = float(os.getenv("LLM_TEMPERATURE", "0.0"))
        print("✓ LLM 引擎初始化完成（規則引擎模式）")

    # ─── UC-01: 評估學生回答 ──────────────────────────────

    def evaluate_answers(
        self,
        question: str,
        answers: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        評估學生回答的質量（使用規則引擎）

        Args:
            question: AI Agent 的問題
            answers: 學生回答列表

        Returns:
            包含評估結果的回答列表
        """
        if not answers:
            return []

        # 多樣化評語池
        comments_ok = [
            "文の構造がしっかりしており、詳細に答えている。他の生徒の参考になる回答。",
            "適切な文法と語彙を使って、具体的に説明できている。表現力が高い。",
            "十分な長さで自分の考えを表現できており、会話の流れを上手に維持している。",
        ]
        comments_almost = [
            "基本的な回答はできているが、もう少し具体的な情報を加えるとより良い。Why? を意識して。",
            "文法的に概ね正しいが、理由や説明をもう一文追加すると、より自然な会話になる。",
            "回答としては成立しているが、接続詞（and, but, because）を使って文を繋げてみよう。",
        ]
        comments_needs = [
            "単語レベルの回答にとどまっている。主語＋動詞＋目的語の完全な文で答える練習が必要。",
            "回答が短すぎる。Because を使って理由を付け加える指導が効果的。",
            "最低でも一文で答える習慣をつけさせたい。個別フォローを推奨。",
        ]

        for ans in answers:
            utterance = ans.get('utterance', '')
            word_count = len(utterance.split())
            ans['word_count'] = word_count

            # 確定性選取評語（根據 utterance 的 hash 值，避免同人每次不同）
            idx = abs(hash(utterance)) % 3

            if word_count >= 10:
                ans["evaluation"] = "OK"
                ans["comment"] = comments_ok[idx]
            elif word_count >= 5:
                ans["evaluation"] = "惜しい"
                ans["comment"] = comments_almost[idx]
            else:
                ans["evaluation"] = "要フォロー"
                ans["comment"] = comments_needs[idx]

        return answers

    # ─── UC-03 + UC-04: 錯誤分析 ──────────────────────────

    def analyze_errors(
        self,
        errors: List[Dict[str, Any]],
        usage_stats: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        分析錯誤模式並生成洞察（使用規則引擎）

        Args:
            errors: 錯誤列表
            usage_stats: 語法使用統計（來自 UC-04）

        Returns:
            分析結果
        """
        if not errors:
            return {
                "summary": "沒有發現錯誤",
                "top_errors": [],
                "recommendations": [],
                "data_insights": [],
                "usage_verification": [],
            }

        # 統計錯誤類型
        error_types = {}
        for error in errors:
            error_type = error.get("error_type", "unknown")
            if error_type not in error_types:
                error_types[error_type] = []
            error_types[error_type].append(error)

        # 找出最常見的錯誤
        top_errors = sorted(
            error_types.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )[:5]

        # 數據洞察
        total_errors = len(errors)
        unique_students = len(set(e.get('user_id', '') for e in errors if e.get('user_id')))

        data_insights = []
        for error_type, error_list in top_errors:
            percentage = round(len(error_list) / total_errors * 100, 1)
            students_affected = len(set(e.get('user_id', '') for e in error_list if e.get('user_id')))

            error_name = self._get_error_name(error_type)

            data_insights.append({
                "error_type": error_type,
                "error_name": error_name,
                "count": len(error_list),
                "percentage": percentage,
                "students_affected": students_affected,
                "total_students": unique_students,
            })

        # 數據驅動建議（含實際例句和改寫建議）
        recommendations = []
        for error_type, error_list in top_errors[:3]:
            percentage = round(len(error_list) / total_errors * 100, 1)
            students_affected = len(set(e.get('user_id', '') for e in error_list if e.get('user_id')))
            error_name = self._get_error_name(error_type)

            # 取三個實際例句（用於顯示）
            examples = error_list[:3]
            
            # 生成改寫建議
            if examples:
                first_example = examples[0]
                original = first_example.get("original", "")
                correction = first_example.get("correction", "")
                explanation = first_example.get("explanation", "")
                
                # 確保每個錯誤都有改寫建議
                if not explanation:
                    explanation = self._generate_rewrite_suggestion(error_type, original, correction)
                    # 更新到 example 中
                    first_example["explanation"] = explanation

            base = f"📌 **{error_name}**（{percentage}%，影響 {students_affected}/{unique_students} 位學生）"
            
            # 數據驅動的複習重點
            if error_type == "tense_error":
                activity = f"**複習重點**：根據數據顯示，{percentage}% 的錯誤為時態問題，影響 {students_affected} 位學生。建議用 5 分鐘進行「時態信號詞配對」活動 — 學生看到 yesterday / last week 等信號詞時，選擇正確的動詞形式。"
            elif error_type == "subject_verb_agreement":
                activity = f"**複習重點**：{percentage}% 的錯誤為主謂一致問題，影響 {students_affected} 位學生。建議設計「主語 + 動詞」配對卡片遊戲，重點練習 be 動詞（is/are/was/were）和三人稱單數 -s。"
            elif error_type == "article_error":
                activity = f"**複習重點**：{percentage}% 的錯誤為冠詞問題，影響 {students_affected} 位學生。建議用實物或圖片教學 a/an/the 的區別，搭配 5 分鐘填空暖身練習。"
            elif error_type == "word_order":
                activity = f"**複習重點**：{percentage}% 的錯誤為語序問題，影響 {students_affected} 位學生。建議使用單字卡片排列遊戲，讓學生練習 SVO 基本句型和所有格 's 結構。"
            elif error_type == "preposition_error":
                activity = f"**複習重點**：{percentage}% 的錯誤為介係詞問題，影響 {students_affected} 位學生。建議整理常見搭配（go to, arrive at, listen to），用情境對話讓學生自然習得。"
            elif error_type == "plural_error":
                activity = f"**複習重點**：{percentage}% 的錯誤為複數形問題，影響 {students_affected} 位學生。建議練習「數量詞 + 複數名詞」組合（many friends, two books），搭配改錯練習。"
            else:
                activity = f"**複習重點**：{percentage}% 的錯誤為 {error_name}，影響 {students_affected} 位學生。建議針對此類錯誤設計 5 分鐘專項暖身練習。"

            rec = f"{base}\n\n{activity}"
            recommendations.append(rec)

        if not recommendations:
            recommendations = ["持續練習，保持進步"]

        # 改寫對照表
        correction_table = []
        seen_originals = set()
        for error_type, error_list in top_errors:
            for ex in error_list:
                orig = ex.get("original", "")
                if orig and orig not in seen_originals:
                    seen_originals.add(orig)
                    correction_table.append({
                        "error_type": error_type,
                        "original": orig,
                        "correction": ex.get("correction", ""),
                        "explanation": ex.get("explanation", ""),
                    })
                if len(correction_table) >= 10:
                    break

        # 確保每個錯誤類型都有三個例句和改寫建議
        top_errors_formatted = []
        for error_type, error_list in top_errors:
            examples = error_list[:3]  # 只取三個例句
            
            # 為每個例句生成改寫建議（如果沒有）
            for ex in examples:
                if not ex.get("explanation"):
                    ex["explanation"] = self._generate_rewrite_suggestion(
                        error_type,
                        ex.get("original", ""),
                        ex.get("correction", "")
                    )
            
            top_errors_formatted.append({
                "type": error_type,
                "count": len(error_list),
                "examples": examples  # 確保只有三個
            })
        
        return {
            "summary": f"分析了 {total_errors} 個錯誤，影響 {unique_students} 位學生，發現 {len(error_types)} 種錯誤類型",
            "top_errors": top_errors_formatted,
            "recommendations": recommendations,
            "data_insights": data_insights,
            "correction_table": correction_table,
            "usage_verification": usage_stats or [],
        }

    # ─── UC-05: 學生個人分析 ──────────────────────────────

    def generate_student_profile(
        self,
        student_name: str,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        生成學生個人分析報告（使用規則引擎）

        Args:
            student_name: 學生姓名
            data: 學生的對話和錯誤數據

        Returns:
            分析報告
        """
        total_sessions = data.get("total_sessions", 0)
        total_errors = data.get("total_errors", 0)
        total_utterances = data.get("total_utterances", 0)

        # 計算錯誤率
        error_rate = total_errors / max(total_sessions, 1)

        # 根據錯誤率與發言量綜合評估
        if error_rate < 1:
            overall = (
                f"{student_name} の正確性は非常に高く、安定したパフォーマンスを発揮しています。"
                f"（{total_sessions} 回のセッションで合計 {total_errors} 件のエラー、エラー率 {error_rate:.1f}）"
            )
            strengths = [
                "文法の正確性が高い（エラー率が平均を大幅に下回る）",
                "積極的に発言し、詳細な回答ができている",
                "複雑な文構造にもチャレンジしている",
            ]
            areas = ["さらに高度な語彙や慣用表現に挑戦してみましょう"]
        elif error_rate < 3:
            overall = (
                f"{student_name} は全体的に良好なパフォーマンスです。"
                f"文法の基礎はしっかりしており、時々ミスが見られる程度です。"
                f"（エラー率 {error_rate:.1f}）"
            )
            strengths = [
                "會話に積極的に参加し、新しい表現にチャレンジしている",
                "基本文型をしっかり使いこなしている",
            ]
            areas = [
                "注意時態和語法準確性（特に過去形・三人称単数）",
                "增加詞彙量，嘗試使用更多描述性詞語",
            ]
        else:
            overall = (
                f"{student_name} は基礎文法にまだ課題が見られます。"
                f"（{total_sessions} 回のセッションで {total_errors} 件のエラー、エラー率 {error_rate:.1f}）"
                f"個別サポートを強く推奨します。"
            )
            strengths = [
                "積極的に課堂活動に参加している",
                "間違いを恐れず発言する姿勢がある",
            ]
            areas = [
                "基礎文法（be 動詞・時態・冠詞）の定着を優先する",
                "常用句型の繰り返し練習が必要",
                "平均回答量を増やすため、テンプレートを活用する",
            ]

        # 基於實際數據的建議
        recommendations = []
        if error_rate > 2:
            recommendations.append("建議進行一對一輔導，每週至少一次 15 分鐘的個別練習")
        if total_utterances < total_sessions * 3:
            recommendations.append("發言量偏少，建議使用 sentence starter 幫助學生開口")
        recommendations.append("持續保持練習頻率，每天 10 分鐘的英語對話練習")
        recommendations.append("多閱讀英文材料增加語感，推薦適合程度的分級讀本")

        # 常用表現分析
        word_frequency = data.get("word_frequency", [])
        common_expressions = []
        if word_frequency:
            for word, count in word_frequency[:7]:
                common_expressions.append({"word": word, "count": count})

        # 重複錯誤模式
        repeated_errors_raw = data.get("repeated_errors", [])
        repeated_error_patterns = []
        for re_err in repeated_errors_raw:
            error_name = self._get_error_name(re_err["error_type"])

            repeated_error_patterns.append({
                "error_type": re_err["error_type"],
                "error_name": error_name,
                "count": re_err["count"],
                "examples": re_err.get("examples", [])[:2],
                "advice": self._get_error_advice(re_err["error_type"]),
            })

        # 進步趨勢
        timeline = data.get("session_timeline", [])
        progress_trend = "穩定 ➡️"
        trend_class = "trend-stable"
        if len(timeline) >= 2:
            mid = len(timeline) // 2
            first_half = timeline[:mid]
            second_half = timeline[mid:]
            avg_first = sum(t["error_count"] for t in first_half) / max(len(first_half), 1)
            avg_second = sum(t["error_count"] for t in second_half) / max(len(second_half), 1)
            if avg_second < avg_first * 0.7:
                progress_trend = "進步中 📈"
                trend_class = "trend-improving"
            elif avg_second > avg_first * 1.3:
                progress_trend = "需關注 📉"
                trend_class = "trend-declining"

        # 即時精準回饋
        quick_feedback = []

        # 1. 重複錯誤提醒
        if repeated_error_patterns:
            top_err = repeated_error_patterns[0]
            quick_feedback.append(
                f"🔄 {student_name} 重複出現「{top_err['error_name']}」問題（{top_err['count']} 次）。"
                f"{top_err['advice']}。"
            )

        # 2. 回答長度回饋
        recent = data.get("recent_utterances", [])
        if recent:
            avg_words = sum(len(t.get("utterance", "").split()) for t in recent) / max(len(recent), 1)
            if avg_words < 6:
                quick_feedback.append(
                    f"📝 平均回答長度偏短（約 {avg_words:.0f} 詞）。"
                    f"建議鼓勵 {student_name} 使用 'because...' 或 'and then...' 來延伸回答。"
                )
            elif avg_words >= 10:
                quick_feedback.append(
                    f"✨ 回答內容充實（平均 {avg_words:.0f} 詞），表達能力良好！"
                    f"可以挑戰更複雜的句型，例如使用 although / even though 等。"
                )

        # 3. 常用表現回饋
        if common_expressions:
            top_word = common_expressions[0]["word"]
            quick_feedback.append(
                f"💬 {student_name} 最常使用的詞是「{top_word}」。"
                f"為拓展表達多樣性，可引導使用同義詞或替代表達。"
            )

        # 4. 趨勢回饋
        if trend_class == "trend-improving":
            quick_feedback.append(
                f"📈 最近的 session 中錯誤數持續減少，表示學習效果良好！持續鼓勵。"
            )
        elif trend_class == "trend-declining":
            quick_feedback.append(
                f"📉 最近的 session 中錯誤數有增加趨勢。"
                f"可能是挑戰新文法的正常過程，建議個別確認並給予支持。"
            )

        if not quick_feedback:
            quick_feedback.append(f"{student_name} 表現穩定，建議持續觀察並給予正面鼓勵。")

        return {
            "overall": overall,
            "strengths": strengths,
            "areas_for_improvement": areas,
            "recommendations": recommendations,
            "common_expressions": common_expressions,
            "repeated_error_patterns": repeated_error_patterns,
            "progress_trend": progress_trend,
            "trend_class": trend_class,
            "session_timeline": timeline,
            "quick_feedback": quick_feedback,
        }

    # ─── UC-06: 班級整體分析 ──────────────────────────────

    def generate_aggregate_insights(
        self,
        stats_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        UC-06: 生成班級整體分析洞察

        Args:
            stats_data: 整體統計數據

        Returns:
            分析洞察
        """
        student_stats = stats_data.get("student_stats", [])
        vocab_stats = stats_data.get("vocab_stats", {})
        error_stats = stats_data.get("error_stats", {})
        speaking_stats = stats_data.get("speaking_stats", {})

        # ── 語彙豐富度評價 ──
        avg_unique = vocab_stats.get("avg_unique_words", 0)
        if avg_unique >= 15:
            vocab_assessment = (
                f"班級語彙豐富度優秀（平均 {avg_unique:.0f} 個不重複詞彙）。"
                f"學生能使用多樣化的詞彙表達，建議開始引入進階慣用表達和搭配詞。"
            )
        elif avg_unique >= 8:
            vocab_assessment = (
                f"班級語彙豐富度中等（平均 {avg_unique:.0f} 個不重複詞彙）。"
                f"建議每課新增 3-5 個目標詞彙，透過情境對話和角色扮演讓學生自然使用。"
            )
        else:
            vocab_assessment = (
                f"班級語彙豐富度偏低（平均 {avg_unique:.0f} 個不重複詞彙）。"
                f"需優先加強基礎詞彙量，建議使用圖卡教學和 TPR（全身反應教學法）進行重複練習。"
            )

        # ── 文法穩定性評價 ──
        error_std = error_stats.get("error_rate_std", 0)
        avg_er = error_stats.get("avg_error_rate", 0)
        if error_std < 0.5:
            grammar_assessment = (
                f"班級文法程度一致性高（標準差 {error_std:.2f}，平均錯誤率 {avg_er:.1f}）。"
                f"適合統一進度教學，可嘗試進階文法點。"
            )
        elif error_std < 1.5:
            grammar_assessment = (
                f"班級文法程度有一定差異（標準差 {error_std:.2f}）。"
                f"建議分組教學：錯誤率低的小組練習進階表達，錯誤率高的小組強化基礎文法。"
            )
        else:
            grammar_assessment = (
                f"班級文法程度差異大（標準差 {error_std:.2f}）。"
                f"強烈建議分層教學，並為高錯誤率學生安排個別輔導計劃。"
            )

        # ── 活躍度評價 ──
        avg_utt = speaking_stats.get("avg_utterances_per_student", 0)
        if avg_utt >= 10:
            engagement_assessment = (
                f"班級整體發言積極（平均每人 {avg_utt:.0f} 次發言），學習氣氛良好。"
                f"可進一步增加開放式問題和小組討論，提升對話深度。"
            )
        elif avg_utt >= 5:
            engagement_assessment = (
                f"班級發言量中等（平均每人 {avg_utt:.0f} 次發言）。"
                f"建議設計更多互動活動（如 pair work、information gap）來提升參與度。"
            )
        else:
            engagement_assessment = (
                f"班級發言量偏低（平均每人 {avg_utt:.0f} 次發言）。"
                f"建議降低發言門檻，使用 sentence starters 和選擇題式回答先建立信心。"
            )

        # ── 需關注學生 ──
        attention_students = []
        for s in student_stats:
            reasons = []
            if s.get("error_rate", 0) > avg_er * 1.5:
                reasons.append(f"錯誤率偏高（{s['error_rate']:.1f} 錯/次，班級平均 {avg_er:.1f}）")
            if s.get("total_utterances", 0) < avg_utt * 0.5:
                reasons.append(f"發言量偏低（{s['total_utterances']} 次，班級平均 {avg_utt:.0f}）")
            if s.get("unique_word_count", 0) < avg_unique * 0.5:
                reasons.append(f"詞彙量偏少（{s['unique_word_count']} 個，班級平均 {avg_unique:.0f}）")
            if reasons:
                attention_students.append({
                    "user_name": s["user_name"],
                    "reasons": reasons,
                })

        # ── 教學交接重點 ──
        handover_notes = []

        # 關注學生列表
        if attention_students:
            names = "、".join(s["user_name"] for s in attention_students[:3])
            handover_notes.append(f"⚠️ 需重點關注的學生：{names}")

        # 錯誤率最高的學生
        highest_err = error_stats.get("highest_error", [])
        if highest_err:
            s = highest_err[0]
            handover_notes.append(
                f"📊 錯誤率最高：{s['user_name']}（{s['error_rate']:.1f} 錯/次），"
                f"建議安排每週一次 15 分鐘的個別輔導"
            )

        # 發言最少的學生
        least_active = speaking_stats.get("least_active", [])
        if least_active:
            s = least_active[0]
            handover_notes.append(
                f"🎤 發言最少：{s['user_name']}（{s['total_utterances']} 次），"
                f"建議課堂上多點名並給予正面鼓勵"
            )

        # 班級整體建議
        if avg_er > 2:
            handover_notes.append(
                f"📝 班級整體錯誤率偏高（平均 {avg_er:.1f} 錯/次），"
                f"建議下次課前安排 5 分鐘的文法暖身活動"
            )

        # 詞彙量不足的學生
        vocab_bottom = vocab_stats.get("bottom_students", [])
        if vocab_bottom and len(vocab_bottom) > 0:
            names = "、".join(s["user_name"] for s in vocab_bottom[:2])
            handover_notes.append(
                f"📖 詞彙量最少的學生：{names}，建議提供額外的詞彙學習資源（如分級讀本）"
            )

        if not handover_notes:
            handover_notes.append("班級整體表現良好，持續目前的教學策略即可。")

        return {
            "vocab_assessment": vocab_assessment,
            "grammar_assessment": grammar_assessment,
            "engagement_assessment": engagement_assessment,
            "attention_students": attention_students,
            "handover_notes": handover_notes,
        }

    # ─── Helpers ──────────────────────────────────────────

    def _get_error_name(self, error_type: str) -> str:
        """錯誤類型名稱映射"""
        name_map = {
            "tense_error": "時態錯誤",
            "subject_verb_agreement": "主謂一致",
            "article_error": "冠詞錯誤",
            "word_order": "語序錯誤",
            "preposition_error": "介係詞錯誤",
            "plural_error": "複數形錯誤",
        }
        return name_map.get(error_type, error_type)

    def _get_error_advice(self, error_type: str) -> str:
        """根據錯誤類型回傳建議"""
        advice_map = {
            "tense_error": "練習動詞時態變化表，搭配時間副詞（yesterday, last week）做造句練習",
            "subject_verb_agreement": "複習主詞與動詞的搭配規則，特別注意 be 動詞和三人稱單數 -s",
            "article_error": "整理 a/an/the 使用時機，用實物圖片教學並搭配填空練習",
            "word_order": "練習基本句型 SVO 結構和所有格 's，用卡片排列遊戲加強",
            "preposition_error": "整理常見動詞搭配（go to, arrive at, listen to），透過情境練習自然習得",
            "plural_error": "練習「數量詞 + 複數名詞」組合（many friends, two books），搭配改錯練習",
        }
        return advice_map.get(error_type, "針對此類錯誤設計專項練習")
    
    def _generate_rewrite_suggestion(self, error_type: str, original: str, correction: str) -> str:
        """生成改寫建議說明"""
        suggestion_map = {
            "tense_error": f"將過去式動詞改為正確形式：{original} → {correction}",
            "subject_verb_agreement": f"調整動詞以符合主語：{original} → {correction}",
            "article_error": f"選擇正確的冠詞：{original} → {correction}",
            "word_order": f"調整語序：{original} → {correction}",
            "preposition_error": f"使用正確的介係詞：{original} → {correction}",
            "plural_error": f"使用正確的複數形式：{original} → {correction}",
        }
        return suggestion_map.get(error_type, f"改寫為：{correction}")


if __name__ == "__main__":
    print("LLM 分析引擎已載入")
