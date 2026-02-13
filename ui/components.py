"""
可重複使用的 UI 組件 — Teaching Compass Design System
"""
import streamlit as st
from typing import List, Dict, Any
import html
import pandas as pd
from ui.styles import EMOJI, STAT_ACCENTS


def render_stat_card(title: str, value: str, icon: str = "", index: int = 0):
    """渲染統計卡片 — 現代白底風格搭配頂部彩色條"""
    accent = STAT_ACCENTS[index % len(STAT_ACCENTS)]
    st.markdown(f"""
    <div class="stat-card {accent}">
        <div class="accent-bar"></div>
        <h3>{icon} {title}</h3>
        <div class="number">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def render_clickable_stat_card(
    title: str,
    value: str,
    icon: str,
    index: int,
    key_suffix: str,
    evaluation_filter: str,
):
    """渲染可點擊的統計卡片（OK / Needs Follow-up），整張卡片可點，無下方按鈕。"""
    accent = STAT_ACCENTS[index % len(STAT_ACCENTS)]
    # 先放按鈕（由 CSS 疊在卡片上、不佔空間），無 help 以不顯示 tooltip 圖示
    if st.button(" ", key=key_suffix):
        st.session_state["answers_modal"] = evaluation_filter
        st.rerun()
    st.markdown(
        f"""
        <div class="stat-card-clickable-wrap">
            <div class="stat-card {accent}">
                <div class="accent-bar"></div>
                <h3>{icon} {title}</h3>
                <div class="number">{value}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _close_answers_modal():
    if "answers_modal" in st.session_state:
        del st.session_state["answers_modal"]
    st.rerun()


def render_answers_modal(answers: List[Dict[str, Any]], evaluation_type: str):
    """
    顯示 ✅ OK 或 ⚠️ Needs Follow-up 的回答列表 modal。
    置中、內容多時可捲動；右上角 × 關閉、點擊 dialog 外也可關閉。
    """
    if evaluation_type == "要フォロー":
        modal_title = "⚠️ 要フォロー"
        filtered = [a for a in answers if a.get("evaluation") == "要フォロー"]
    else:
        modal_title = "✅ OK"
        filtered = [a for a in answers if a.get("evaluation") == "OK"]

    # 單行 HTML，避免被 markdown 當成 code block 而顯示原始標籤；只顯示可讀句子
    def item_line(ans: dict, i: int) -> str:
        name = html.escape(str(ans.get("user_name", "不明")))
        utterance = html.escape(str(ans.get("utterance", "")))
        comment = ans.get("comment")
        comment_part = f'<div class="answers-modal-comment">💬 {html.escape(str(comment))}</div>' if comment else ""
        return f'<div class="answers-modal-item"><span class="answers-modal-name">{i}. {name}</span><div class="answers-modal-utterance">"{utterance}"</div>{comment_part}</div>'

    items_html = "".join(item_line(ans, i) for i, ans in enumerate(filtered, 1))

    # 背景與右上角 cross 用連結關閉（target="_self" 同一分頁），點擊後 dialog 消失
    close_url = "?close_modal=1"
    overlay_html = (
        '<div class="answers-modal-overlay">'
        '<a class="answers-modal-backdrop" href="' + close_url + '" target="_self" aria-label="Close"></a>'
        '<div class="answers-modal-box">'
        '<div class="answers-modal-header">'
        f'<div class="answers-modal-title">{html.escape(modal_title)} — {len(filtered)} 件</div>'
        '<div class="answers-modal-close-slot">'
        '<a class="answers-modal-close-icon" href="' + close_url + '" target="_self" aria-label="Close">'
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>'
        '</a></div></div>'
        f'<div class="answers-modal-body">{items_html}</div>'
        '</div></div>'
    )
    st.markdown(overlay_html, unsafe_allow_html=True)


def render_evaluation_badge(evaluation: str) -> str:
    """渲染評分標籤 — OK / 惜しい / 要フォロー"""
    badge_map = {
        "OK": ("eval-ok", "✓"),
        "惜しい": ("eval-almost", "△"),
        "要フォロー": ("eval-needs", "!"),
        "Almost": ("eval-almost", "△"),
        "Needs follow-up": ("eval-needs", "!"),
        "不明": ("eval-almost", "?"),
        "Unknown": ("eval-almost", "?"),
    }
    badge_class, indicator = badge_map.get(evaluation, ("eval-almost", "?"))
    return f'<span class="eval-badge {badge_class}">{indicator} {evaluation}</span>'


def render_error_badge(error_type: str) -> str:
    """渲染錯誤類型標籤"""
    return f'<span class="error-badge">{error_type.replace("_", " ").title()}</span>'


def render_answer_list(answers: List[Dict[str, Any]], show_evaluation: bool = True):
    """渲染學生回答列表"""
    if not answers:
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">🔍</span>
            <span class="empty-text">条件に一致する回答がありません</span>
        </div>
        """, unsafe_allow_html=True)
        return

    # === Top 3 優秀回答範例 ===
    if show_evaluation:
        ok_answers = [a for a in answers if a.get('evaluation') == 'OK']
        ok_answers.sort(key=lambda x: x.get('word_count', len(x.get('utterance', '').split())), reverse=True)
        top_3 = ok_answers[:3]

        if top_3:
            st.markdown('<div class="section-header">⭐ 優秀な回答例（参考用）</div>', unsafe_allow_html=True)
            st.caption("以下の回答は詳細で、他の生徒の参考になります")
            for i, ans in enumerate(top_3, 1):
                st.markdown(f"""
                <div class="top-example-card">
                    <span class="student-name">{i}. {ans.get('user_name', '不明')}</span>
                    {render_evaluation_badge('OK')}
                    <div class="utterance-text">"{ans.get('utterance', '')}"</div>
                </div>
                """, unsafe_allow_html=True)
            st.divider()

    # 全生徒の回答
    st.markdown(
        f'<div class="section-header">{EMOJI["chat"]} 全生徒の回答（合計 {len(answers)} 件）</div>',
        unsafe_allow_html=True
    )

    for i, ans in enumerate(answers, 1):
        with st.container():
            # 確保每個回答都有 evaluation（如果沒有，根據字數設置默認值）
            if 'evaluation' not in ans or not ans.get('evaluation'):
                utterance = ans.get('utterance', '')
                word_count = len(utterance.split())
                if word_count >= 10:
                    ans['evaluation'] = 'OK'
                elif word_count >= 5:
                    ans['evaluation'] = '惜しい'
                else:
                    ans['evaluation'] = '要フォロー'
            
            utterance = ans.get('utterance', '')
            evaluation = ans.get('evaluation', '不明')
            badge_html = render_evaluation_badge(evaluation)
            
            # 生徒名
            st.markdown(f"**{i}. {ans.get('user_name', '不明')}**")
            
            # 句子和標籤顯示在同一行（標籤在句子後面）
            st.markdown(f"""
            <div style="display: flex; align-items: flex-start; gap: var(--spacing-3); margin: var(--spacing-2) 0 var(--spacing-3) 0;">
                <em style="flex: 1; line-height: var(--line-height-4); font-size: var(--font-size-3);">"{utterance}"</em>
                <div style="flex-shrink: 0; margin-top: 2px;">
                    {badge_html}
                </div>
            </div>
            """, unsafe_allow_html=True)

            if show_evaluation and 'comment' in ans and ans['comment']:
                st.caption(f"💬 {ans['comment']}")

            st.divider()


def render_error_analysis(error_data: Dict[str, Any]):
    """渲染錯誤分析結果"""

    st.markdown(
        f'<div class="section-header">{EMOJI["warning"]} エラー分析結果</div>',
        unsafe_allow_html=True
    )

    # タイトル下に例文を表示
    st.markdown("#### 📝 典型的な誤用例")
    st.caption("以下はよくある誤用例と正しい書き換えです")
    
    example_errors = [
        {
            "original": "I go to park yesterday.",
            "correction": "I went to the park yesterday.",
            "explanation": "時制の誤り：過去形 'went' を用い、定冠詞 'the' が必要"
        },
        {
            "original": "She like playing soccer.",
            "correction": "She likes playing soccer.",
            "explanation": "主語と動詞の一致：三人称単数には 's' が必要"
        },
        {
            "original": "I want to be teacher.",
            "correction": "I want to be a teacher.",
            "explanation": "冠詞の誤り：職業の前には不定冠詞 'a' が必要"
        },
        {
            "original": "My friend name is Tom.",
            "correction": "My friend's name is Tom.",
            "explanation": "語順の誤り：所有格 's' で所属を表す"
        },
        {
            "original": "I went to shopping center.",
            "correction": "I went to the shopping center.",
            "explanation": "冠詞の誤り：特定の場所には定冠詞 'the' が必要"
        },
        {
            "original": "He very tall and play basketball.",
            "correction": "He is very tall and plays basketball.",
            "explanation": "主語と動詞の一致：'is' が必要、三人称単数には 's' が必要"
        },
    ]
    
    # 顯示前三個例句
    st.markdown("""
    <table class="correction-table">
        <tr>
            <th>❌ 原文（誤り）</th>
            <th>✅ 正しい書き換え</th>
            <th>💡 説明</th>
        </tr>
    """, unsafe_allow_html=True)
    
    for ex in example_errors[:3]:
        st.markdown(f"""
        <tr>
            <td><span class="correction-original">{ex['original']}</span></td>
            <td><span class="correction-fixed">{ex['correction']}</span></td>
            <td>{ex['explanation']}</td>
        </tr>
        """, unsafe_allow_html=True)
    
    st.markdown("</table>", unsafe_allow_html=True)
    st.divider()

    if 'summary' in error_data:
        st.info(error_data['summary'])

    # 數據概覽
    if 'data_insights' in error_data and error_data['data_insights']:
        st.markdown('<div class="section-header">📊 データ概要</div>', unsafe_allow_html=True)
        cols = st.columns(len(error_data['data_insights'][:4]))
        for idx, insight in enumerate(error_data['data_insights'][:4]):
            with cols[idx]:
                st.metric(
                    label=insight['error_name'],
                    value=f"{insight['count']} 次",
                    delta=f"{insight['percentage']}% | {insight['students_affected']}人",
                    delta_color="inverse",
                )

    # 最常見的錯誤（每個錯誤類型顯示三個例句）
    if 'top_errors' in error_data:
        st.markdown('<div class="section-header">🔍 最も多いエラー類型</div>', unsafe_allow_html=True)

        for error in error_data['top_errors']:
            error_name = {
                "tense_error": "時制の誤り",
                "subject_verb_agreement": "主語と動詞の一致",
                "article_error": "冠詞の誤り",
                "word_order": "語順の誤り",
                "preposition_error": "前置詞の誤り",
                "plural_error": "複数形の誤り",
            }.get(error['type'], error['type'])

            with st.expander(f"{error_name} ({error['type'].replace('_', ' ').title()}) — {error['count']} 回", expanded=True):
                examples = error.get('examples', [])[:3]
                if examples:
                    st.markdown("#### 📝 3つの典型例")
                    st.markdown("""
                    <table class="correction-table">
                        <tr>
                            <th>❌ 原文（誤り）</th>
                            <th>✅ 正しい書き換え</th>
                            <th>💡 説明</th>
                        </tr>
                    """, unsafe_allow_html=True)

                    for ex in examples:
                        original = ex.get('original', '')
                        correction = ex.get('correction', '')
                        explanation = ex.get('explanation', '')
                        st.markdown(f"""
                        <tr>
                            <td><span class="correction-original">{original}</span></td>
                            <td><span class="correction-fixed">{correction}</span></td>
                            <td>{explanation}</td>
                        </tr>
                        """, unsafe_allow_html=True)

                    st.markdown("</table>", unsafe_allow_html=True)
                    
                    # 書き換え提案
                    if len(examples) > 0:
                        st.markdown("#### ✏️ 書き換え提案")
                        first_example = examples[0]
                        if first_example.get('correction'):
                            st.markdown(f"""
                            <div class="correction-suggestion">
                                <strong>推奨書き換え：</strong><br>
                                「{first_example.get('original', '')}」→「{first_example.get('correction', '')}」<br>
                                <em>{first_example.get('explanation', '')}</em>
                            </div>
                            """, unsafe_allow_html=True)

    # UC-04 教學內容使用確認（整合在錯誤分析中）
    if 'usage_verification' in error_data and error_data['usage_verification']:
        st.markdown("---")
        st.markdown('<div class="section-header">📚 教授内容の実際の活用状況（UC-04）</div>', unsafe_allow_html=True)
        st.warning("⚠️ 教えた ≠ 習得：以下のデータは教授した文法の実際の使用状況を示します。「教えた＝できる」と誤解しないようご注意ください")

        usage_data = error_data['usage_verification']
        
        # 可視化使用頻率和準確度
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📊 使用頻度")
            usage_chart_data = {
                "文法項目": [u["name"] for u in usage_data],
                "使用回数": [u["usage_count"] for u in usage_data],
            }
            df_usage = pd.DataFrame(usage_chart_data)
            st.bar_chart(df_usage.set_index("文法項目"))
        
        with col2:
            st.markdown("#### 📈 正答率")
            accuracy_chart_data = {
                "文法項目": [u["name"] for u in usage_data],
                "正答率": [u["accuracy"] for u in usage_data],
            }
            df_accuracy = pd.DataFrame(accuracy_chart_data)
            st.bar_chart(df_accuracy.set_index("文法項目"))
        
        # 詳細テーブル
        table_rows = []
        for u in usage_data:
            table_rows.append({
                "文法項目": u["name"],
                "使用生徒": f"{u['students_used']}/{u['total_students']}",
                "使用回数": u["usage_count"],
                "誤り回数": u["error_count"],
                "正答率": f"{u['accuracy']}%",
                "状態": f"{u['status_emoji']} {u['status']}",
            })

        df = pd.DataFrame(table_rows)
        st.dataframe(df, use_container_width=True, hide_index=True)

    # データに基づく復習のポイント
    if 'recommendations' in error_data:
        st.markdown("---")
        st.markdown('<div class="section-header">💡 データに基づく復習のポイント</div>', unsafe_allow_html=True)
        st.caption("以下の提案は実際の誤りデータに基づいており、主観的な印象ではありません")
        for i, rec in enumerate(error_data['recommendations'], 1):
            st.markdown(f"**{i}.** {rec}")

    # 改寫對照總表
    if 'correction_table' in error_data and error_data['correction_table']:
        st.markdown("---")
        with st.expander("📝 書き換え対照表（展開して表示）"):
            ct_rows = []
            for ct in error_data['correction_table']:
                error_name = {
                    "tense_error": "時制",
                    "subject_verb_agreement": "主述一致",
                    "article_error": "冠詞",
                    "word_order": "語順",
                }.get(ct['error_type'], ct['error_type'])
                ct_rows.append({
                    "エラー類型": error_name,
                    "原文": ct['original'],
                    "正答": ct['correction'],
                    "説明": ct['explanation'],
                })
            df_ct = pd.DataFrame(ct_rows)
            st.dataframe(df_ct, use_container_width=True, hide_index=True)


def render_student_profile(profile_data: Dict[str, Any]):
    """生徒プロフィール表示 - UC-05"""

    student_name = profile_data.get('user_name', '不明')
    st.markdown(
        f'<div class="section-header">{EMOJI["student"]} {student_name} の学習分析</div>',
        unsafe_allow_html=True
    )
    st.caption("よく使う表現、繰り返しの誤り、進捗傾向を素早く確認し、短時間でフィードバックを提供します")

    # === 1. 即時フィードバック ===
    if 'quick_feedback' in profile_data and profile_data['quick_feedback']:
        st.markdown('<div class="section-header">⚡ 即時フィードバック</div>', unsafe_allow_html=True)
        st.caption("短時間で得られるフィードバックで、生徒の状況を素早く把握できます")
        feedback_html = "<br><br>".join([f"• {fb}" for fb in profile_data['quick_feedback']])
        st.markdown(f"""
        <div class="quick-feedback-card">
            {feedback_html}
        </div>
        """, unsafe_allow_html=True)
        st.divider()

    # === 2. 常用表達（快速查看）===
    # 處理數據：從 word_frequency 轉換為 common_expressions 格式
    common_expressions = profile_data.get('common_expressions', [])
    if not common_expressions and 'word_frequency' in profile_data:
        # 如果沒有 common_expressions，從 word_frequency 轉換
        word_freq = profile_data.get('word_frequency', [])
        common_expressions = [{"word": word, "count": count} for word, count in word_freq]
    
    if common_expressions:
        st.markdown('<div class="section-header">💬 よく使う表現</div>', unsafe_allow_html=True)
        st.caption("生徒がよく使う語彙・表現を素早く確認できます")
        tags_html = ""
        for expr in common_expressions[:10]:  # 只顯示前10個
            word = expr.get("word", "") if isinstance(expr, dict) else expr[0] if isinstance(expr, (list, tuple)) else str(expr)
            count = expr.get("count", 0) if isinstance(expr, dict) else expr[1] if isinstance(expr, (list, tuple)) and len(expr) > 1 else 0
            tags_html += f'<span class="expression-tag">{word} ({count})</span> '
        st.markdown(tags_html, unsafe_allow_html=True)
        st.divider()
    else:
        st.markdown('<div class="section-header">💬 よく使う表現</div>', unsafe_allow_html=True)
        st.info("データがありません")
        st.divider()

    # === 3. 繰り返しの誤りパターン ===
    repeated_error_patterns = profile_data.get('repeated_error_patterns', [])
    if not repeated_error_patterns and 'repeated_errors' in profile_data:
        repeated_errors = profile_data.get('repeated_errors', [])
        error_name_map = {
            "tense_error": "時制の誤り",
            "subject_verb_agreement": "主語と動詞の一致",
            "article_error": "冠詞の誤り",
            "word_order": "語順の誤り",
            "preposition_error": "前置詞の誤り",
            "plural_error": "複数形の誤り",
        }
        repeated_error_patterns = []
        for re_err in repeated_errors:
            error_type = re_err.get('error_type', 'unknown')
            error_name = error_name_map.get(error_type, error_type.replace('_', ' ').title())
            repeated_error_patterns.append({
                "error_type": error_type,
                "error_name": error_name,
                "count": re_err.get('count', 0),
                "examples": re_err.get('examples', []),
            })
    
    if repeated_error_patterns:
        st.markdown('<div class="section-header">🔄 繰り返しの誤りパターン</div>', unsafe_allow_html=True)
        st.caption("生徒がよくする誤りを素早く把握し、指導に活かせます")
        
        sorted_patterns = sorted(
            repeated_error_patterns,
            key=lambda x: x.get('count', 0),
            reverse=True
        )
        
        for idx, pattern in enumerate(sorted_patterns[:5]):
            error_name = pattern.get('error_name', pattern.get('error_type', '不明'))
            count = pattern.get('count', 0)
            error_key = f"uc05_error_detail_{error_name}_{count}_{idx}"
            if error_key not in st.session_state:
                st.session_state[error_key] = False
            
            col1, col2 = st.columns([1, 20])
            with col1:
                toggle_icon = "▼" if st.session_state[error_key] else "▶"
                if st.button(toggle_icon, key=f"toggle_{error_key}", help="展開/折りたたみ"):
                    st.session_state[error_key] = not st.session_state[error_key]
                    st.rerun()
            
            with col2:
                st.markdown(f"**⚠️ {error_name} — {count} 回**")
            
            if st.session_state[error_key]:
                st.markdown(f"**エラー類型：** {error_name}")
                st.markdown(f"**出現回数：** {count} 回")
                examples = pattern.get('examples', [])
                if examples:
                    st.markdown("**誤り例：**")
                    for ex in examples[:3]:
                        if isinstance(ex, dict):
                            original = ex.get('original', ex.get('utterance', ''))
                            correction = ex.get('correction', '')
                            st.markdown(f"- ❌ *{original}* → ✅ *{correction}*" if correction else f"- ❌ *{original}*")
                        else:
                            st.markdown(f"- {ex}")
                if pattern.get('advice'):
                    st.markdown(f"**💡 提案：** {pattern.get('advice', '')}")
            st.divider()
        st.divider()
    else:
        st.markdown('<div class="section-header">🔄 繰り返しの誤りパターン</div>', unsafe_allow_html=True)
        st.info("繰り返しの誤りはありません")
        st.divider()

    # === 4. 進步趨勢 ===
    progress_trend = profile_data.get('progress_trend')
    trend_class = profile_data.get('trend_class', 'trend-stable')
    timeline = profile_data.get('session_timeline', [])
    
    # 如果沒有 progress_trend，根據 timeline 計算
    if not progress_trend and timeline and len(timeline) >= 2:
        mid = len(timeline) // 2
        first_half = timeline[:mid]
        second_half = timeline[mid:]
        avg_first = sum(t.get("error_count", 0) for t in first_half) / max(len(first_half), 1)
        avg_second = sum(t.get("error_count", 0) for t in second_half) / max(len(second_half), 1)
        if avg_second < avg_first * 0.7:
            progress_trend = "改善中 📈"
            trend_class = "trend-improving"
        elif avg_second > avg_first * 1.3:
            progress_trend = "要注目 📉"
            trend_class = "trend-declining"
        else:
            progress_trend = "安定 ➡️"
            trend_class = "trend-stable"
    elif not progress_trend:
        progress_trend = "データ不足"
        trend_class = "trend-stable"
    
    st.markdown('<div class="section-header">📈 進捗傾向</div>', unsafe_allow_html=True)
    st.caption("生徒の学習の進捗を追跡します")
    
    st.markdown(f'<div style="font-size: var(--font-size-4); margin: var(--spacing-3) 0;"><span class="{trend_class}">{progress_trend}</span></div>', unsafe_allow_html=True)

    if timeline and len(timeline) > 1:
        timeline_data = {
            "セッション": [f"#{i+1}" for i in range(len(timeline))],
            "エラー数": [t.get("error_count", 0) for t in timeline],
        }
        df_timeline = pd.DataFrame(timeline_data)
        st.bar_chart(df_timeline.set_index("セッション"), use_container_width=True)
    elif timeline:
        st.info(f"現在 {len(timeline)} 回の会話記録のみです。傾向分析にはさらにデータが必要です")
    else:
        st.info("タイムラインのデータがありません")
    st.divider()

    # === 5. 統計カード ===
    col1, col2, col3 = st.columns(3)

    with col1:
        render_stat_card(
            "会話回数",
            str(profile_data.get('total_sessions', 0)),
            EMOJI['chat'],
            index=0
        )

    with col2:
        render_stat_card(
            "発言総数",
            str(profile_data.get('total_utterances', 0)),
            EMOJI['book'],
            index=1
        )

    with col3:
        render_stat_card(
            "エラー回数",
            str(profile_data.get('total_errors', 0)),
            EMOJI['warning'],
            index=3
        )

    # 総合評価
    if 'overall' in profile_data:
        st.markdown('<div class="section-header">📝 総合評価</div>', unsafe_allow_html=True)
        st.write(profile_data['overall'])

    # 強み
    if 'strengths' in profile_data:
        st.markdown(
            f'<div class="section-header">{EMOJI["star"]} 強み</div>',
            unsafe_allow_html=True
        )
        for strength in profile_data['strengths']:
            st.markdown(f"- {strength}")

    # 改善分野
    if 'areas_for_improvement' in profile_data:
        st.markdown(
            f'<div class="section-header">{EMOJI["target"]} 改善が必要な分野</div>',
            unsafe_allow_html=True
        )
        for area in profile_data['areas_for_improvement']:
            st.markdown(f"- {area}")

    # 学習提案
    if 'recommendations' in profile_data:
        st.markdown(
            f'<div class="section-header">{EMOJI["lightbulb"]} 学習提案</div>',
            unsafe_allow_html=True
        )
        for rec in profile_data['recommendations']:
            st.markdown(f"- {rec}")

    # よくある誤りテーブル
    if 'common_errors' in profile_data and profile_data['common_errors']:
        st.markdown('<div class="section-header">よくあるエラー類型</div>', unsafe_allow_html=True)
<<<<<<< HEAD
        error_df = pd.DataFrame(profile_data['common_errors'])
        st.dataframe(error_df, use_container_width=True)
=======
        error_name_map = {
            "tense_error": "時制",
            "subject_verb_agreement": "主述一致",
            "article_error": "冠詞",
            "word_order": "語順",
        }
        rows = []
        for item in profile_data['common_errors']:
            raw_type = item.get('error_type', '')
            label = error_name_map.get(raw_type, raw_type.replace('_', ' ').title() if raw_type else 'その他')
            rows.append({"エラー類型": label, "回数": item.get('count', 0)})
        error_df = pd.DataFrame(rows)
        st.dataframe(
            error_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "エラー類型": st.column_config.TextColumn("エラー類型", width="medium"),
                "回数": st.column_config.NumberColumn("回数", format="%d 回", width="small"),
            },
        )
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76


def render_aggregate_stats(stats_data: Dict[str, Any]):
    """クラス全体の統計表示 - UC-06"""

    st.markdown(
        f'<div class="section-header">{EMOJI["chart"]} 全体概要</div>',
        unsafe_allow_html=True
    )
    st.caption("語彙の幅、文法の安定性、発話量、参加度を分析し、指導のばらつきを減らし、チーム連携・引き継ぎに役立てます")

    st.metric("会話総数", stats_data.get('total_sessions', 0))

    # クラス統計
    if 'class_statistics' in stats_data:
        st.markdown('<div class="section-header">🏫 クラス統計</div>', unsafe_allow_html=True)

        for class_id, stats in stats_data['class_statistics'].items():
            with st.expander(f"{EMOJI['class']} {class_id}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("生徒数", stats['student_count'])
                with col2:
                    st.metric("会話回数", stats['session_count'])

    # 語彙の幅の分析
    if 'vocab_stats' in stats_data:
        vs = stats_data['vocab_stats']
        st.markdown("---")
        st.markdown('<div class="section-header">📖 語彙の幅の分析</div>', unsafe_allow_html=True)
        st.caption("生徒の語彙の多様性・豊かさを分析します")

        if 'vocab_assessment' in stats_data:
            st.info(stats_data['vocab_assessment'])

        st.metric("クラス平均ユニーク語彙数", vs.get('avg_unique_words', 0))

        student_stats = stats_data.get('student_stats', [])
        if student_stats:
            chart_data = pd.DataFrame([
                {"生徒": s["user_name"], "ユニーク語彙数": s["unique_word_count"]}
                for s in sorted(student_stats, key=lambda x: x["unique_word_count"], reverse=True)
            ])
            st.bar_chart(chart_data.set_index("生徒"))

    # 文法の安定性分析
    if 'error_stats' in stats_data:
        es = stats_data['error_stats']
        st.markdown("---")
        st.markdown('<div class="section-header">✏️ 文法の安定性分析</div>', unsafe_allow_html=True)
        st.caption("クラス全体の文法の正確性・一貫性を評価します")

        if 'grammar_assessment' in stats_data:
            st.info(stats_data['grammar_assessment'])

        col1, col2 = st.columns(2)
        with col1:
            st.metric("平均誤り率（誤り/回）", es.get('avg_error_rate', 0))
        with col2:
            st.metric("標準偏差", es.get('error_rate_std', 0))

        student_stats = stats_data.get('student_stats', [])
        if student_stats:
            chart_data = pd.DataFrame([
                {"生徒": s["user_name"], "誤り率": s["error_rate"]}
                for s in sorted(student_stats, key=lambda x: x["error_rate"], reverse=True)
            ])
            st.bar_chart(chart_data.set_index("生徒"))

    # 発話量・参加度の分析
    if 'speaking_stats' in stats_data:
        ss = stats_data['speaking_stats']
        st.markdown("---")
        st.markdown('<div class="section-header">🎤 発話量・参加度の分析</div>', unsafe_allow_html=True)
        st.caption("生徒の参加度・発言の積極性を評価します")

        if 'engagement_assessment' in stats_data:
            st.info(stats_data['engagement_assessment'])

        st.metric("1人あたり平均発言数", ss.get('avg_utterances_per_student', 0))

        student_stats = stats_data.get('student_stats', [])
        if student_stats:
            chart_data = pd.DataFrame([
                {"生徒": s["user_name"], "発言数": s["total_utterances"]}
                for s in sorted(student_stats, key=lambda x: x["total_utterances"], reverse=True)
            ])
            st.bar_chart(chart_data.set_index("生徒"))

    # チーム連携・引き継ぎ
    if 'attention_students' in stats_data or 'handover_notes' in stats_data:
        st.markdown("---")
        st.markdown('<div class="section-header">🤝 チーム連携（引き継ぎのポイント）</div>', unsafe_allow_html=True)

        attention = stats_data.get('attention_students', [])
        if attention:
            st.markdown("##### ⚠️ 重点的に見る生徒")
            for s in attention:
                reasons = "、".join(s['reasons'])
                st.markdown(f"""
                <div class="handover-card">
                    <strong>{s['user_name']}</strong>：{reasons}
                </div>
                """, unsafe_allow_html=True)

        notes = stats_data.get('handover_notes', [])
        if notes:
            st.markdown("##### 📋 引き継ぎメモ")
            for note in notes:
                st.markdown(f"- {note}")


def render_usage_examples(usage_data: Dict[str, Any]):
    """使用例を表示"""

    st.markdown(
        f'<div class="section-header">{EMOJI["check"]} 使用例</div>',
        unsafe_allow_html=True
    )

    target = usage_data.get('target', '目標文法')
    total = usage_data.get('total_found', 0)

    st.info(f"**{target}** の使用例を {total} 件見つけました")

    if 'examples' in usage_data and usage_data['examples']:
        for i, ex in enumerate(usage_data['examples'], 1):
            st.markdown(f"**{i}. {ex.get('user_name', '不明')}**: \"{ex.get('utterance', '')}\"")


def render_plan_display(plan: Dict[str, Any]):
    """分析計画を表示"""

    with st.expander("📋 分析計画を表示", expanded=False):
        st.json(plan)


def render_chat_message(role: str, content: str):
    """チャットメッセージを表示"""

    if role == "user":
        st.markdown(f"""
        <div class="chat-message user">
            <strong>{EMOJI['teacher']} 先生:</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message assistant">
            <strong>{EMOJI['compass']} Teaching Compass:</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)
