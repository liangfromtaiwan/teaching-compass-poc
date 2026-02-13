"""
Teaching Compass PoC - Streamlit Admin Dashboard
Enterprise admin style with left sidebar, top header, data tables.
"""
import streamlit as st
from src.session_manager import SessionManager
from src.plan_generator import PlanGenerator, AnalysisPlan
from src.llm_engine import LLMAnalysisEngine
from ui.styles import CUSTOM_CSS, EMOJI, COLORS
from ui.components import (
    render_stat_card,
    render_answer_list,
    render_error_analysis,
    render_student_profile,
    render_aggregate_stats,
    render_usage_examples,
)
import os
import re
from dotenv import load_dotenv

load_dotenv()

<<<<<<< HEAD
# ── ChatGPT API (AI チャット用) ──
def _call_chatgpt(messages: list) -> str:
    """調用 ChatGPT API 取得回覆"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY が設定されていません。.env に OPENAI_API_KEY を追加してください。"
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        # 將 app 的對話格式轉為 OpenAI API 格式
        api_messages = [
            {"role": "system", "content": (
                "あなたは Teaching Compass の AI アシスタントです。"
                "日本の英語教育・ティーチング分析をサポートします。"
                "生徒の回答、エラー分析、プロフィール、クラス概要などに関する質問に簡潔に答えてください。"
            )}
        ]
        for msg in messages:
            role = msg.get("role")
            content = msg.get("content", "")
            content_type = msg.get("content_type")
            if content_type == "page_preview":
                content = f"[関連ページを表示しました]"
            if role in ("user", "assistant") and content:
                api_messages.append({"role": role, "content": content})
        resp = client.chat.completions.create(
            model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini"),
            messages=api_messages,
            max_tokens=int(os.getenv("OPENAI_MAX_TOKENS", "1024")),
            temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.7")),
        )
        return resp.choices[0].message.content or ""
    except Exception as e:
        return f"エラーが発生しました: {str(e)}"

# ── Page Config ──
st.set_page_config(
    page_title="Teaching Compass",
=======
# ── Page Config ──
st.set_page_config(
    page_title="teaching-compass-poc-v2",
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Inject Design System CSS ──
# 使用 company-design-system all-variables.css（若存在則先注入，再套用本專案樣式）
DESIGN_SYSTEM_CSS_PATH = "/Users/liang/Desktop/files/company-design-system/assets/all-variables.css"
if os.path.isfile(DESIGN_SYSTEM_CSS_PATH):
    try:
        with open(DESIGN_SYSTEM_CSS_PATH, encoding="utf-8") as f:
            _ds = f.read()
        st.markdown(f"<style>\n{_ds}\n</style>", unsafe_allow_html=True)
    except Exception:
        pass
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ── Init Services (cached) ──
@st.cache_resource
def init_session_manager():
    return SessionManager()


@st.cache_resource
def init_plan_generator():
    return PlanGenerator()


@st.cache_resource
def init_llm_engine():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        return LLMAnalysisEngine(api_key)
    return None


session_manager = init_session_manager()
plan_generator = init_plan_generator()
llm_engine = init_llm_engine()


# ── Session State Defaults ──
if "current_page" not in st.session_state:
    st.session_state.current_page = "dashboard"
if "selected_class" not in st.session_state:
    st.session_state.selected_class = None
if "selected_student" not in st.session_state:
    st.session_state.selected_student = None
if "selected_question" not in st.session_state:
    st.session_state.selected_question = None
if "ai_chat_messages" not in st.session_state:
    st.session_state.ai_chat_messages = []


# ── Helper: navigate ──
def navigate(page: str):
    st.session_state.current_page = page


# ══════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════
with st.sidebar:
    # Brand
    st.markdown("""
    <div class="sidebar-brand">
<<<<<<< HEAD
        <span class="brand-name">Teaching Compass</span>
=======
        <span class="brand-name">teaching-compass-poc-v2</span>
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76
        <div class="brand-tagline">AI ティーチング分析</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Class Selector ──
    st.markdown('<div class="sidebar-section-title">クラス</div>', unsafe_allow_html=True)
    classes = session_manager.get_classes()
    if classes:
        selected_class = st.selectbox(
            "クラスを選択",
            classes,
            index=0 if st.session_state.selected_class is None else classes.index(st.session_state.selected_class) if st.session_state.selected_class in classes else 0,
            label_visibility="collapsed",
        )
        st.session_state.selected_class = selected_class
    else:
        st.warning("クラスのデータが見つかりません")
        selected_class = None

    # ── Navigation ──
    st.markdown('<div class="sidebar-section-title">ナビゲーション</div>', unsafe_allow_html=True)

    nav_items = [
        ("dashboard", f"{EMOJI['chart']} ダッシュボード"),
        ("ai_chat", f"{EMOJI['chat']} AI チャット"),
        ("answers", f"{EMOJI['chat']} 生徒の回答"),
        ("errors", f"{EMOJI['warning']} エラー分析"),
        ("students", f"{EMOJI['student']} 生徒プロフィール"),
        ("overview", f"{EMOJI['class']} クラス概要"),
    ]

    for page_key, label in nav_items:
        is_active = st.session_state.current_page == page_key
        if is_active:
            st.button(
                label,
                key=f"nav_{page_key}",
                type="primary",
                use_container_width=True,
            )
        else:
            if st.button(label, key=f"nav_{page_key}", use_container_width=True):
                navigate(page_key)
                st.rerun()

<<<<<<< HEAD
    # ── Student Selector (for student profile page) ──
    if st.session_state.current_page == "students" and selected_class:
        st.markdown('<div class="sidebar-section-title">生徒</div>', unsafe_allow_html=True)
        students = session_manager.get_students(selected_class)
        if students:
            student_options = {s["user_name"]: s["user_id"] for s in students}
            selected_name = st.selectbox(
                "生徒を選択",
                list(student_options.keys()),
                label_visibility="collapsed",
            )
            st.session_state.selected_student = student_options[selected_name]

=======
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="app-footer">
        Teaching Compass PoC v1.0<br>
        LangX Intelligence 提供
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════
#  MAIN CONTENT
# ══════════════════════════════════════════

def _ensure_evaluation(answers: list) -> None:
    """為沒有 evaluation 的回答依字數設定預設評分（與 LLM 規則一致），避免 tab 篩選全為 0。"""
    for ans in answers:
        if ans.get("evaluation"):
            continue
        utterance = ans.get("utterance", "")
        word_count = len(utterance.split())
        ans["word_count"] = word_count
        if word_count >= 10:
            ans["evaluation"] = "OK"
        elif word_count >= 5:
            ans["evaluation"] = "惜しい"
        else:
            ans["evaluation"] = "要フォロー"


def render_header(title: str, subtitle: str = ""):
    """Render top header bar."""
    sub_html = f'<div class="subtitle">{subtitle}</div>' if subtitle else ""
    st.markdown(f"""
    <div class="main-header">
        <div class="title">{title}</div>
        {sub_html}
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────
# PAGE: Dashboard
# ─────────────────────────────────────────
def page_dashboard():
    render_header(
        f"{EMOJI['compass']} Teaching Compass",
        f"クラス：{st.session_state.selected_class or '—'}"
    )

    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return

    class_id = st.session_state.selected_class

    # Stats row
    students = session_manager.get_students(class_id)
    sessions = [s for s in session_manager.session_data if s["class_id"] == class_id]
    errors = [e for e in session_manager.error_data if e["session_id"] in {s["id"] for s in sessions}]
    questions = session_manager.get_agent_questions(class_id)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_stat_card("生徒数", str(len(students)), EMOJI["student"], 0)
    with col2:
        render_stat_card("セッション数", str(len(sessions)), EMOJI["chat"], 1)
    with col3:
        render_stat_card("エラー数", str(len(errors)), EMOJI["warning"], 2)
    with col4:
        render_stat_card("質問数", str(len(questions)), EMOJI["search"], 3)

    st.markdown("---")

    # Quick actions
    st.markdown(f'<div class="section-header">{EMOJI["target"]} クイックアクション</div>', unsafe_allow_html=True)

    qcol1, qcol2, qcol3 = st.columns(3)
    with qcol1:
        if st.button(f"{EMOJI['chat']} 生徒の回答", use_container_width=True):
            navigate("answers")
            st.rerun()
    with qcol2:
        if st.button(f"{EMOJI['warning']} エラー分析", use_container_width=True):
            navigate("errors")
            st.rerun()
    with qcol3:
        if st.button(f"{EMOJI['chart']} クラス概要", use_container_width=True):
            navigate("overview")
            st.rerun()

    st.markdown("---")

    # Recent sessions table
    st.markdown(f'<div class="section-header">{EMOJI["book"]} 最近のセッション</div>', unsafe_allow_html=True)

    if sessions:
        import pandas as pd
        df = pd.DataFrame([
            {
                "生徒": s["user_name"],
                "トピック": s.get("topic", "—"),
                "ターン数": s.get("turn_count", 0),
                "所要時間": f"{s.get('duration_seconds', 0) // 60}分{s.get('duration_seconds', 0) % 60}秒",
                "日付": s.get("timestamp", "—"),
            }
            for s in sorted(sessions, key=lambda x: x.get("timestamp", ""), reverse=True)[:15]
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">📭</span>
            <span class="empty-text">このクラスにセッションがありません</span>
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────
# PAGE: Student Answers (UC-01)
# ─────────────────────────────────────────
def page_answers():
    render_header(
        f"{EMOJI['chat']} 生徒の回答",
        f"クラス：{st.session_state.selected_class or '—'}"
    )

    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return

    class_id = st.session_state.selected_class
    context = {"class_id": class_id}

    if st.session_state.selected_question:
        context["agent_question"] = st.session_state.selected_question

    if st.session_state.selected_question:
        st.caption(f"フィルター：{st.session_state.selected_question}")
    else:
        st.caption("生徒の回答をすべて表示")

    if "answers_result" not in st.session_state:
        with st.spinner("生徒の回答を分析中..."):
            question_text = st.session_state.selected_question or "すべての生徒の回答を表示"
            plan = plan_generator.create_plan_from_question(question_text, context)
            result = session_manager.execute_plan(plan)

            # LLM enhancement
            if plan.evaluate_quality and llm_engine and result.get("answers"):
                q_text = result["answers"][0].get("question", question_text)
                result["answers"] = llm_engine.evaluate_answers(q_text, result["answers"])

            st.session_state.answers_result = result
            st.session_state.answers_result_question = st.session_state.selected_question

    result = st.session_state.get("answers_result")
    if result:
        answers = result.get("answers", [])
        _ensure_evaluation(answers)
        total = len(answers)
        ok_answers = [a for a in answers if a.get("evaluation") == "OK"]
        almost_answers = [a for a in answers if a.get("evaluation") in ("惜しい", "Almost")]
        needs_answers = [a for a in answers if a.get("evaluation") == "要フォロー"]
        ok_count = len(ok_answers)
        almost_count = len(almost_answers)
        needs_count = len(needs_answers)

        # Filter by question（置頂）
        questions = session_manager.get_agent_questions(class_id)
        q_options = ["すべての質問"] + (questions or [])
        current = st.session_state.selected_question
        idx = q_options.index(current) if current and current in q_options else 0
        selected_q = st.selectbox(
            "質問でフィルター",
            q_options,
            index=idx,
            key="answers_question_filter",
        )
        new_question = None if selected_q == "すべての質問" else selected_q
        if st.session_state.get("answers_result_question") != new_question:
            st.session_state.selected_question = new_question
            if "answers_result" in st.session_state:
                del st.session_state["answers_result"]
            if "answers_result_question" in st.session_state:
                del st.session_state["answers_result_question"]
            st.rerun()
        st.session_state.selected_question = new_question

        # Tabs：All / OK / Almost / Needs follow-up，點選後下面只顯示該類回答
        tab_all, tab_ok, tab_almost, tab_needs = st.tabs([
            f"すべて ({total})",
            f"OK ({ok_count})",
            f"惜しい ({almost_count})",
            f"要フォロー ({needs_count})",
        ])
        with tab_all:
            render_answer_list(answers, show_evaluation=True)
        with tab_ok:
            render_answer_list(ok_answers, show_evaluation=True)
        with tab_almost:
            render_answer_list(almost_answers, show_evaluation=True)
        with tab_needs:
            render_answer_list(needs_answers, show_evaluation=True)


# ─────────────────────────────────────────
# PAGE: Error Analysis (UC-03)
# ─────────────────────────────────────────
def page_errors():
    render_header(
        f"{EMOJI['warning']} エラー分析",
        f"クラス：{st.session_state.selected_class or '—'}"
    )

    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return

    class_id = st.session_state.selected_class
    context = {"class_id": class_id}

    st.caption("クラス全体のよくある文法エラー")

    if "errors_result" not in st.session_state:
        with st.spinner("文法エラーを分析中..."):
            plan = plan_generator.create_plan_from_question("Find the most common grammar errors", context)
            result = session_manager.execute_plan(plan)

            # LLM enhancement
            if llm_engine and result.get("all_errors"):
                usage_stats = session_manager.get_grammar_usage_stats(class_id)
                analysis = llm_engine.analyze_errors(result["all_errors"], usage_stats=usage_stats)
                result.update(analysis)

            st.session_state.errors_result = result

    result = st.session_state.get("errors_result")
    if result:
        render_error_analysis(result)


# ─────────────────────────────────────────
# PAGE: Student Profiles (UC-05)
# ─────────────────────────────────────────
def page_students():
    render_header(
        f"{EMOJI['student']} 生徒プロフィール",
        f"クラス：{st.session_state.selected_class or '—'}"
    )

    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return

<<<<<<< HEAD
    if not st.session_state.selected_student:
        students = session_manager.get_students(st.session_state.selected_class)
        if students:
            st.session_state.selected_student = students[0]["user_id"]
        else:
            st.info("生徒が見つかりません。")
            return
=======
    students = session_manager.get_students(st.session_state.selected_class)
    if not students:
        st.info("生徒が見つかりません。")
        return

    # 生徒選択（主內容區・「○○ の学習分析」の上に表示）
    student_names = [s["user_name"] for s in students]
    name_to_id = {s["user_name"]: s["user_id"] for s in students}
    current_id = st.session_state.selected_student
    try:
        idx = next(i for i, s in enumerate(students) if s["user_id"] == current_id)
    except StopIteration:
        idx = 0
    selected_name = st.selectbox(
        "生徒を選択",
        student_names,
        index=idx,
        key="main_student_select",
        label_visibility="visible",
    )
    st.session_state.selected_student = name_to_id[selected_name]
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76

    user_id = st.session_state.selected_student
    class_id = st.session_state.selected_class
    context = {"class_id": class_id, "user_id": user_id}

    st.caption("選択した生徒の詳細な学習プロフィール")

    cache_key = f"student_result_{user_id}"
    if cache_key not in st.session_state:
        with st.spinner("生徒プロフィールを分析中..."):
            plan = plan_generator.create_plan_from_question(
                "Analyze student profile",
                context,
            )
            result = session_manager.execute_plan(plan)

            # LLM enhancement
            if llm_engine:
                profile = llm_engine.generate_student_profile(result.get("user_name", "Unknown"), result)
                result.update(profile)

            st.session_state[cache_key] = result

    result = st.session_state.get(cache_key)
    if result:
        render_student_profile(result)


# ─────────────────────────────────────────
# PAGE: Class Overview (UC-06)
# ─────────────────────────────────────────
def page_overview():
    render_header(
        f"{EMOJI['class']} クラス概要",
        f"クラス：{st.session_state.selected_class or '—'}"
    )

    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return

    class_id = st.session_state.selected_class
    context = {"class_id": class_id}

    st.caption("語彙の幅、文法の安定性、発話量と参加度")

    if "overview_result" not in st.session_state:
        with st.spinner("クラス概要を生成中..."):
            plan = plan_generator.create_plan_from_question(
                "Show class overview and statistics",
                context,
            )
            result = session_manager.execute_plan(plan)

            # LLM enhancement
            if llm_engine:
                insights = llm_engine.generate_aggregate_insights(result)
                result.update(insights)

            st.session_state.overview_result = result

    result = st.session_state.get("overview_result")
    if result:
        render_aggregate_stats(result)


# ─────────────────────────────────────────
# PAGE: AI Chat（對話區固定高度可捲動、輸入框+常問問題固定視窗底部、點常問顯示對應答案）
# ─────────────────────────────────────────
def _ai_greeting():
    from datetime import datetime
    h = datetime.now().hour
    if h < 12:
        time_label = "Good morning"
    elif h < 18:
        time_label = "Good afternoon"
    else:
        time_label = "Good evening"
    name = "Liang"  # 可改為登入使用者
    return time_label, name


# よくある質問 → 対応する回答（押下後に会話エリアに表示）
AI_CHAT_FAQ = {
    "生徒の回答": (
        "サイドバーから**生徒の回答**に移動し、クラス・質問で回答を表示・フィルターできます。"
        "**分析実行**で回答品質（OK / 惜しい / 要フォロー）を評価できます。"
    ),
    "エラー分析": (
        "**エラー分析**でクラス全体のよくある文法エラー、典型的な訂正例、"
        "データに基づく復習の提案を確認できます。"
    ),
    "生徒プロフィール": (
        "**生徒プロフィール**を開き、クラスと生徒を選択して**分析実行**すると、"
        "簡易フィードバック、よく使う表現、繰り返しの誤りパターン、進捗傾向を確認できます。"
    ),
    "クラス概要": (
        "**クラス概要**では語彙の幅、文法の安定性、発話量、参加度を表示します。"
        "引き継ぎメモやチーム共有にご利用ください。"
    ),
    "ダッシュボード": (
        "**ダッシュボード**ではクラス統計（生徒数、セッション、エラー、質問）、"
        "回答・エラー分析・概要へのクイックリンク、最近のセッションを表示します。"
    ),
}

QUICK_LABELS = list(AI_CHAT_FAQ.keys())
# よくある質問 → 埋め込み page key
QUICK_LABEL_TO_PAGE = {
    "生徒の回答": "answers",
    "エラー分析": "errors",
    "生徒プロフィール": "students",
    "クラス概要": "overview",
    "ダッシュボード": "dashboard",
}
QUICK_LABEL_ICONS = {
    "生徒の回答": "💬",
    "エラー分析": "⚠️",
    "生徒プロフィール": "👤",
    "クラス概要": "🏫",
    "ダッシュボード": "📊",
}


def _render_embed_answers(key_prefix: str):
    """会話エリアに生徒の回答ページと同じ内容（フィルター + タブ + リスト）を表示。"""
    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return
    class_id = st.session_state.selected_class
    context = {"class_id": class_id}
    q_key = f"{key_prefix}_q"
    data_key = f"{key_prefix}_data"
    if q_key not in st.session_state:
        st.session_state[q_key] = st.session_state.selected_question
    selected_q = st.session_state[q_key]
    context["agent_question"] = selected_q
    if data_key not in st.session_state or st.session_state.get(f"{key_prefix}_data_question") != selected_q:
        with st.spinner("回答を読み込み中..."):
            question_text = selected_q or "すべての生徒の回答を表示"
            plan = plan_generator.create_plan_from_question(question_text, context)
            result = session_manager.execute_plan(plan)
            if plan.evaluate_quality and llm_engine and result.get("answers"):
                q_text = result["answers"][0].get("question", question_text)
                result["answers"] = llm_engine.evaluate_answers(q_text, result["answers"])
            st.session_state[data_key] = result
            st.session_state[f"{key_prefix}_data_question"] = selected_q
    result = st.session_state.get(data_key)
    if not result:
        return
    answers = result.get("answers", [])
    _ensure_evaluation(answers)
    total = len(answers)
    ok_answers = [a for a in answers if a.get("evaluation") == "OK"]
    almost_answers = [a for a in answers if a.get("evaluation") in ("惜しい", "Almost")]
    needs_answers = [a for a in answers if a.get("evaluation") == "要フォロー"]
    ok_count = len(ok_answers)
    almost_count = len(almost_answers)
    needs_count = len(needs_answers)
    questions = session_manager.get_agent_questions(class_id)
    q_options = ["すべての質問"] + (questions or [])
    idx = q_options.index(selected_q) if selected_q and selected_q in q_options else 0
    new_q = st.selectbox("質問でフィルター", q_options, index=idx, key=f"{key_prefix}_filter")
    new_val = None if new_q == "すべての質問" else new_q
    if new_val != selected_q:
        st.session_state[q_key] = new_val
        if data_key in st.session_state:
            del st.session_state[data_key]
        if f"{key_prefix}_data_question" in st.session_state:
            del st.session_state[f"{key_prefix}_data_question"]
        st.rerun()
    tab_all, tab_ok, tab_almost, tab_needs = st.tabs([
        f"すべて ({total})", f"OK ({ok_count})", f"惜しい ({almost_count})", f"要フォロー ({needs_count})",
    ])
    with tab_all:
        render_answer_list(answers, show_evaluation=True)
    with tab_ok:
        render_answer_list(ok_answers, show_evaluation=True)
    with tab_almost:
        render_answer_list(almost_answers, show_evaluation=True)
    with tab_needs:
        render_answer_list(needs_answers, show_evaluation=True)


def _render_embed_errors(key_prefix: str):
    """会話エリアにエラー分析ページと同じ内容を表示。"""
    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return
    class_id = st.session_state.selected_class
    context = {"class_id": class_id}
    data_key = f"{key_prefix}_errors_data"
    if data_key not in st.session_state:
        with st.spinner("エラー分析を読み込み中..."):
            plan = plan_generator.create_plan_from_question("Find the most common grammar errors", context)
            result = session_manager.execute_plan(plan)
            if llm_engine and result.get("all_errors"):
                usage_stats = session_manager.get_grammar_usage_stats(class_id)
                analysis = llm_engine.analyze_errors(result["all_errors"], usage_stats=usage_stats)
                result.update(analysis)
            st.session_state[data_key] = result
    result = st.session_state.get(data_key)
    if result:
        render_error_analysis(result)


def _render_embed_dashboard(key_prefix: str):
    """会話エリアにダッシュボードページと同じ内容を表示。"""
    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return
    class_id = st.session_state.selected_class
    students = session_manager.get_students(class_id)
    sessions = session_manager.get_sessions(class_id)
    errors = session_manager.get_errors(class_id)
    questions = session_manager.get_agent_questions(class_id)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_stat_card("生徒数", str(len(students)), EMOJI["student"], 0)
    with col2:
        render_stat_card("セッション数", str(len(sessions)), EMOJI["chat"], 1)
    with col3:
        render_stat_card("エラー数", str(len(errors)), EMOJI["warning"], 2)
    with col4:
        render_stat_card("質問数", str(len(questions)), EMOJI["search"], 3)
    st.markdown(f'<div class="section-header">{EMOJI["target"]} クイックアクション</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-header">{EMOJI["book"]} 最近のセッション</div>', unsafe_allow_html=True)


def _render_embed_overview(key_prefix: str):
    """会話エリアにクラス概要ページと同じ内容を表示。"""
    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return
    class_id = st.session_state.selected_class
    context = {"class_id": class_id}
    data_key = f"{key_prefix}_overview_data"
    if data_key not in st.session_state:
        with st.spinner("クラス概要を読み込み中..."):
            plan = plan_generator.create_plan_from_question("Show class overview and statistics", context)
            result = session_manager.execute_plan(plan)
            if llm_engine:
                insights = llm_engine.generate_aggregate_insights(result)
                result.update(insights)
            st.session_state[data_key] = result
    result = st.session_state.get(data_key)
    if result:
        render_aggregate_stats(result)


def _render_embed_students(key_prefix: str):
    """会話エリアに生徒プロフィールページと同じ内容を表示（生徒選択が必要）。"""
    if not st.session_state.selected_class:
        st.info("サイドバーからクラスを選択してください。")
        return
    class_id = st.session_state.selected_class
    students = session_manager.get_students(class_id)
    if not students:
        st.info("生徒が見つかりません。")
        return
    user_id_key = f"{key_prefix}_user_id"
    if user_id_key not in st.session_state:
        st.session_state[user_id_key] = students[0]["user_id"]
    user_id = st.session_state[user_id_key]
    opts = [s["user_name"] for s in students]
    idx = next((i for i, s in enumerate(students) if s["user_id"] == user_id), 0)
    sel = st.selectbox("生徒を選択", opts, index=idx, key=f"{key_prefix}_student")
    new_user_id = next(s["user_id"] for s in students if s["user_name"] == sel)
    if new_user_id != user_id:
        st.session_state[user_id_key] = new_user_id
        if f"{key_prefix}_profile" in st.session_state:
            del st.session_state[f"{key_prefix}_profile"]
        st.rerun()
    user_id = st.session_state[user_id_key]
    context = {"class_id": class_id, "user_id": user_id}
    cache_key = f"{key_prefix}_profile"
    if cache_key not in st.session_state:
        with st.spinner("生徒プロフィールを読み込み中..."):
            plan = plan_generator.create_plan_from_question("Analyze student profile", context)
            result = session_manager.execute_plan(plan)
            if llm_engine:
                result.update(llm_engine.generate_student_profile(result.get("user_name", "Unknown"), result))
            st.session_state[cache_key] = result
    result = st.session_state.get(cache_key)
    if result:
        render_student_profile(result)


def page_ai_chat():
    EMBED_RENDERERS = {
        "answers": _render_embed_answers,
        "errors": _render_embed_errors,
        "dashboard": _render_embed_dashboard,
        "overview": _render_embed_overview,
        "students": _render_embed_students,
    }

    # ── 對話匡上方標題 + 對話匡（僅含 ai-chat-msg，過多時匡內 scroll）──
    st.markdown('<h1 class="ai-chat-page-title">AI チャット</h1>', unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="ai-chat-conversation-box">', unsafe_allow_html=True)
        if st.session_state.ai_chat_messages:
            for i, msg in enumerate(st.session_state.ai_chat_messages):
                role = msg["role"]
                content = msg.get("content", "")
                if role == "user":
                    st.markdown(
                        f'<div class="ai-chat-msg ai-chat-msg-user">{content}</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    if msg.get("content_type") == "page_preview" and msg.get("page") in EMBED_RENDERERS:
                        st.markdown(
                            '<div class="ai-chat-msg ai-chat-msg-assistant ai-chat-embed">',
                            unsafe_allow_html=True,
                        )
                        EMBED_RENDERERS[msg["page"]](f"ai_embed_{i}_{msg['page']}")
                        st.markdown("</div>", unsafe_allow_html=True)
                    else:
                        html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", content)
                        st.markdown(
                            f'<div class="ai-chat-msg ai-chat-msg-assistant">{html}</div>',
                            unsafe_allow_html=True,
                        )
        st.markdown('</div>', unsafe_allow_html=True)  # .ai-chat-conversation-box

    # ── 輸入匡與按鍵在對話匡外（下方），用標記讓 CSS 只對對話區塊加框、不包住輸入列 ──
    st.markdown('<div class="ai-chat-input-row"></div>', unsafe_allow_html=True)
    c_input, c_send = st.columns([4, 1])
    with c_input:
        user_input = st.text_input(
            "AI入力",
            placeholder="返信...",
            label_visibility="collapsed",
            key="ai_chat_input",
        )
    with c_send:
        send_clicked = st.button("送信", type="primary", key="ai_chat_send", use_container_width=True)

    # 常問問題：無 emoji、12px、padding 4px
    st.markdown('<div class="ai-chat-quick-section">', unsafe_allow_html=True)
    qcols = st.columns(len(QUICK_LABELS))
    for i, label in enumerate(QUICK_LABELS):
        with qcols[i]:
            if st.button(
                label,
                key=f"ai_quick_{i}",
                use_container_width=True,
            ):
                page_key = QUICK_LABEL_TO_PAGE.get(label)
                st.session_state.ai_chat_messages.append({"role": "user", "content": label})
                if page_key:
                    st.session_state.ai_chat_messages.append({
                        "role": "assistant",
                        "content": "",
                        "content_type": "page_preview",
                        "page": page_key,
                    })
                else:
                    st.session_state.ai_chat_messages.append({
                        "role": "assistant",
                        "content": AI_CHAT_FAQ.get(label, ""),
                    })
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    if send_clicked and user_input:
        st.session_state.ai_chat_messages.append({"role": "user", "content": user_input})
<<<<<<< HEAD
        with st.spinner("返信を生成中..."):
            assistant_content = _call_chatgpt(st.session_state.ai_chat_messages)
        st.session_state.ai_chat_messages.append({"role": "assistant", "content": assistant_content})
=======
>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76
        st.rerun()


# ══════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════
PAGES = {
    "dashboard": page_dashboard,
    "ai_chat": page_ai_chat,
    "answers": page_answers,
    "errors": page_errors,
    "students": page_students,
    "overview": page_overview,
}

page_fn = PAGES.get(st.session_state.current_page, page_dashboard)
page_fn()
