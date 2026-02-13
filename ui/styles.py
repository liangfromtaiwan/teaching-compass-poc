"""
UI 樣式定義 — Teaching Compass Design System
對齊 company-design-system/assets/all-variables.css（Light mode）
品牌色 #033256 (equ-blue-9)
"""

# 自定義 CSS（變數與 all-variables.css 一致）
CUSTOM_CSS = """
<style>
/* ========================================
   Teaching Compass — 對齊 design system
   Ref: company-design-system/assets/all-variables.css
   ======================================== */

:root {
    /* ── Brand (equ-blue, from all-variables.css) ── */
    --colors-equ-blue-1: #fcfdfe;
    --colors-equ-blue-2: #f5fafe;
    --colors-equ-blue-3: #eaf3fc;
    --colors-equ-blue-4: #daecfe;
    --colors-equ-blue-5: #c8e3fd;
    --colors-equ-blue-6: #b3d6fa;
    --colors-equ-blue-7: #99c5f0;
    --colors-equ-blue-8: #73aee5;
    --colors-equ-blue-9: #033256;
    --colors-equ-blue-10: #022037;
    --colors-equ-blue-11: #011727;
    --colors-equ-blue-12: #000e18;

    /* ── Semantic ── */
    --colors-semantic-success-9: #30a46c;
    --colors-semantic-success-11: #218358;
    --colors-semantic-success-3: #e6f6eb;
    --colors-semantic-warning-9: #f76b15;
    --colors-semantic-warning-11: #cc4e00;
    --colors-semantic-warning-3: #ffefd6;
    --colors-semantic-error-9: #e5484d;
    --colors-semantic-error-11: #ce2c31;
    --colors-semantic-error-3: #feebec;
    --colors-semantic-info-9: #7ce2fe;
    --colors-semantic-info-11: #00749e;
    --colors-semantic-info-3: #e1f6fd;

    /* ── Neutral (slate) ── */
    --colors-slate-1: #fcfcfd;
    --colors-slate-2: #f9f9fb;
    --colors-slate-3: #f0f0f3;
    --colors-slate-4: #e8e8ec;
    --colors-slate-5: #e0e1e6;
    --colors-slate-6: #d9d9e0;
    --colors-slate-7: #cdced6;
    --colors-slate-8: #b9bbc6;
    --colors-slate-9: #8b8d98;
    --colors-slate-10: #80838d;
    --colors-slate-11: #60646c;
    --colors-slate-12: #1c2024;

    /* ── Side menu background (light, ref image) ── */
    --colors-sand-1: #fdfdfc;
    --colors-sand-2: #f9f9f8;
    --colors-sand-3: #f1f2f2;

    /* ── Spacing (100%-1..9 → 4px..64px) ── */
    --spacing-1: 4px;
    --spacing-2: 8px;
    --spacing-3: 12px;
    --spacing-4: 16px;
    --spacing-5: 24px;
    --spacing-6: 32px;
    --spacing-7: 40px;
    --spacing-8: 48px;
    --spacing-9: 64px;

    /* ── Radius (medium-1..6) ── */
    --radius-1: 3px;
    --radius-2: 4px;
    --radius-3: 6px;
    --radius-4: 8px;
    --radius-5: 12px;
    --radius-6: 16px;
    --radius-full: 9999px;

    /* ── Typography System (Radix) ── */
    --font-size-1: 12px;
    --font-size-2: 14px;
    --font-size-3: 16px;
    --font-size-4: 18px;
    --font-size-5: 20px;
    --font-size-6: 24px;
    --font-size-7: 28px;
    --font-size-8: 35px;
    --font-size-9: 60px;
    
    --line-height-1: 16px;
    --line-height-2: 20px;
    --line-height-3: 24px;
    --line-height-4: 26px;
    --line-height-5: 28px;
    --line-height-6: 30px;
    --line-height-7: 36px;
    --line-height-8: 40px;
    --line-height-9: 60px;

    --letter-spacing-1: 0.04px;
    --letter-spacing-2: 0;
    --letter-spacing-3: 0;
    --letter-spacing-4: -0.04px;
    --letter-spacing-5: -0.08px;
    --letter-spacing-6: -0.1px;

    --font-weight-light: 300;
    --font-weight-regular: 400;
    --font-weight-medium: 500;
    --font-weight-bold: 700;

    --font-family-text: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans TC", "Noto Sans JP", sans-serif;
    --font-family-code: Menlo, "Courier New", monospace;

    /* ── Shadows (Radix style) ── */
    --shadow-1: 0 1px 2px rgba(0, 0, 0, 0.04);
    --shadow-2: 0 2px 4px rgba(0, 0, 0, 0.04);
    --shadow-3: 0 4px 8px rgba(0, 0, 0, 0.06);
    --shadow-4: 0 8px 16px rgba(0, 0, 0, 0.08);
    --shadow-5: 0 16px 32px rgba(0, 0, 0, 0.12);

    /* ── Transitions ── */
    --transition-fast: 100ms ease;
    --transition-base: 200ms ease;
    --transition-slow: 300ms ease;

    /* ── Legacy aliases (for backward compatibility) ── */
    --tc-primary: var(--colors-equ-blue-9);
    --tc-primary-light: var(--colors-equ-blue-8);
    --tc-primary-dark: var(--colors-equ-blue-10);
    --tc-success: var(--colors-semantic-success-9);
    --tc-success-light: var(--colors-semantic-success-3);
    --tc-warning: var(--colors-semantic-warning-9);
    --tc-warning-light: var(--colors-semantic-warning-3);
    --tc-danger: var(--colors-semantic-error-9);
    --tc-danger-light: var(--colors-semantic-error-3);
    --tc-info: var(--colors-semantic-info-9);
    --tc-info-light: var(--colors-semantic-info-3);
    
    --tc-radius-sm: var(--radius-3);
    --tc-radius-md: var(--radius-4);
    --tc-radius-lg: var(--radius-5);
    --tc-radius-xl: var(--radius-6);
    
    --tc-shadow-sm: var(--shadow-1);
    --tc-shadow-md: var(--shadow-3);
    --tc-shadow-lg: var(--shadow-4);
    
    --tc-transition: var(--transition-base);
}

/* ── Global Base (design system) ── */
.stApp {
    font-family: var(--font-family-text);
    font-size: var(--font-size-3);
    line-height: var(--line-height-3);
    color: var(--colors-slate-12);
    background: var(--colors-slate-1);
}

/* Main content area: white background (ref: platform table view) */
[data-testid="stAppViewContainer"] > section > div {
    background: #ffffff;
}

/* Streamlit main block container: fixed viewport height */
.st-emotion-cache-15uh7qh.e1f1d6gn2 {
    max-height: 76vh;
    min-height: 76vh;
}

.st-emotion-cache-gefyf6.e1f1d6gn2 {
    width: 100%;
}

.st-emotion-cache-1eo1bbe.e1f1d6gn2 {
    width: 100%;
}

.st-emotion-cache-8atqhb.ea3mdgi4 {
    margin-top: 32px;
}

/* 輸入框背景色與外框顏色 */
[data-testid="stAppViewContainer"] input[type="text"],
[data-testid="stAppViewContainer"] input[type="search"],
[data-testid="stAppViewContainer"] textarea {
    background-color: #FFFFFF !important;
    border-color: #E0E1E6 !important;
}

/* ── Header（右側標題；左側為 sidebar-brand）── */
.main-header {
    height: 56px;
    min-height: 56px;
    color: var(--colors-slate-12);
    margin-bottom: var(--spacing-5);
    padding-left: 0px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.main-header .title {
    font-size: var(--font-size-7);
    font-weight: var(--font-weight-bold);
    letter-spacing: var(--letter-spacing-5);
    margin: 0;
    line-height: var(--line-height-7);
}

.main-header .subtitle {
    font-size: var(--font-size-3);
    opacity: 0.85;
    margin-top: var(--spacing-2);
    font-weight: var(--font-weight-regular);
    line-height: var(--line-height-3);
}

/* ── Stat Cards ── */
/* 三張 stat card 的欄位對齊上方 */
[data-testid="stHorizontalBlock"]:has([data-testid="column"] .stat-card),
[data-testid="stHorizontalBlock"]:has([data-testid="column"] .stat-card-clickable-wrap) {
    align-items: flex-start;
}
.stat-card {
    display: flex;
    flex-direction: column;
    min-height: 120px;
    background: white;
    padding: var(--spacing-4) var(--spacing-5);
    border-radius: var(--radius-4);
    border: 1px solid var(--colors-slate-4);
    margin-bottom: var(--spacing-3);
    box-shadow: var(--shadow-1);
    transition: var(--transition-base);
    position: relative;
    overflow: hidden;
}

.stat-card:hover {
    box-shadow: var(--shadow-3);
    border-color: var(--colors-equ-blue-4);
    transform: translateY(-1px);
}

.stat-card h3 {
    margin: 0;
    font-size: var(--font-size-1);
    font-weight: var(--font-weight-medium);
    color: var(--colors-slate-9);
    text-transform: uppercase;
    letter-spacing: var(--letter-spacing-1);
    line-height: var(--line-height-3);
    word-wrap: break-word;
    max-width: 100%;
}

.stat-card .number {
    font-size: var(--font-size-6);
    font-weight: var(--font-weight-bold);
    margin-top: auto;
    padding-top: var(--spacing-3);
    color: var(--colors-slate-12);
    letter-spacing: var(--letter-spacing-4);
    line-height: var(--line-height-6);
    text-align: center;
}

.stat-card .accent-bar {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
}

.stat-card.accent-navy .accent-bar { background: var(--colors-equ-blue-9); }
.stat-card.accent-emerald .accent-bar { background: var(--colors-semantic-success-9); }
.stat-card.accent-amber .accent-bar { background: var(--colors-semantic-warning-9); }
.stat-card.accent-rose .accent-bar { background: var(--colors-semantic-error-9); }

/* 可點擊 stat card：按鈕在前、卡片在後，按鈕疊在卡片上且不佔空間、不顯示 */
[data-testid="column"]:has(.stat-card-clickable-wrap) {
    position: relative;
}
.stat-card-clickable-wrap {
    margin-bottom: var(--spacing-3);
}
/* 該欄第一個子元素（按鈕區）疊在卡片上，不佔版面空間 */
[data-testid="column"]:has(.stat-card-clickable-wrap) > *:first-child {
    position: absolute !important;
    inset: 0;
    z-index: 1;
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
}
[data-testid="column"]:has(.stat-card-clickable-wrap) > *:first-child .stButton,
[data-testid="column"]:has(.stat-card-clickable-wrap) > *:first-child .stButton > button {
    width: 100% !important;
    height: 100% !important;
    min-height: 100% !important;
    background: transparent !important;
    border: none !important;
    cursor: pointer;
    box-shadow: none !important;
    font-size: 0 !important;
    color: transparent !important;
}
[data-testid="column"]:has(.stat-card-clickable-wrap) > *:first-child .stButton > button:hover {
    background: rgba(0, 0, 0, 0.04) !important;
}

/* ── Answers Modal (centered dialog, scrollable body) ── */
.answers-modal-overlay {
    position: fixed;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 9999;
    padding: var(--spacing-6);
    box-sizing: border-box;
    pointer-events: none;
}
.answers-modal-overlay > * {
    pointer-events: auto;
}
.answers-modal-backdrop {
    position: absolute;
    inset: 0;
    background: rgba(0, 0, 0, 0.4);
    z-index: 0;
    cursor: pointer;
}
.answers-modal-box {
    position: relative;
    z-index: 1;
    background: white;
    border-radius: var(--radius-4);
    box-shadow: var(--shadow-3);
    border: 1px solid var(--colors-slate-4);
    max-width: 560px;
    width: 100%;
    max-height: 80vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
}
.answers-modal-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: var(--spacing-4) var(--spacing-5);
    font-size: var(--font-size-4);
    font-weight: var(--font-weight-semibold);
    color: var(--colors-slate-12);
    border-bottom: 1px solid var(--colors-slate-4);
    flex-shrink: 0;
}
.answers-modal-title {
    padding: 0;
}
.answers-modal-close-slot {
    position: relative;
    width: 32px;
    height: 32px;
    flex-shrink: 0;
}
.answers-modal-close-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 32px;
    height: 32px;
    padding: 0;
    border: none;
    background: transparent;
    color: var(--colors-slate-10);
    cursor: pointer;
    border-radius: var(--radius-2);
    transition: background 0.15s, color 0.15s;
    text-decoration: none;
}
.answers-modal-close-icon:hover {
    background: var(--colors-slate-3);
    color: var(--colors-slate-12);
}
.answers-modal-close-icon svg {
    display: block;
}
.answers-modal-body {
    padding: var(--spacing-4) var(--spacing-5);
    overflow-y: auto;
    max-height: calc(80vh - 120px);
}
.answers-modal-item {
    padding: var(--spacing-3) 0;
    border-bottom: 1px solid var(--colors-slate-3);
}
.answers-modal-item:last-child { border-bottom: none; }
.answers-modal-name {
    font-weight: var(--font-weight-medium);
    color: var(--colors-slate-11);
    display: block;
    margin-bottom: var(--spacing-1);
}
.answers-modal-utterance {
    font-size: var(--font-size-3);
    line-height: var(--line-height-4);
    color: var(--colors-slate-10);
    font-style: italic;
}
.answers-modal-comment {
    font-size: var(--font-size-1);
    color: var(--colors-slate-8);
    margin-top: var(--spacing-2);
}
/* 關閉按鈕已改為 dialog 內 HTML cross icon，此處不再需要 */

/* 隱藏 Streamlit tooltip 圖示（可點擊 stat card 與 dialog 不需顯示） */
[data-testid="stTooltipIcon"],
.stTooltipIcon {
    display: none !important;
}

/* ── Evaluation Badges (semantic colors — green/amber/red) ── */
.eval-badge {
    display: inline-flex;
    align-items: center;
    gap: var(--spacing-1);
    padding: var(--spacing-1) var(--spacing-2);
    border-radius: var(--radius-full);
    font-size: var(--font-size-1);
    font-weight: var(--font-weight-medium);
    letter-spacing: var(--letter-spacing-1);
}

.eval-ok {
    background-color: var(--colors-semantic-success-3);
    color: var(--colors-semantic-success-11);
}

.eval-almost {
    background-color: var(--colors-semantic-warning-3);
    color: var(--colors-semantic-warning-11);
}

.eval-needs {
    background-color: var(--colors-semantic-error-3);
    color: var(--colors-semantic-error-11);
}

/* ── Error Badges ── */
.error-badge {
    display: inline-flex;
    align-items: center;
    padding: 0.2rem 0.65rem;
    border-radius: 100px;
    background-color: #fef2f2;
    color: #b91c1c;
    font-size: 0.78rem;
    font-weight: 500;
    margin-right: 0.4rem;
    border: 1px solid #fecaca;
}

/* ── Answer Cards ── */
.answer-card {
    background: white;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-4);
    padding: var(--spacing-3) var(--spacing-4);
    margin-bottom: var(--spacing-2);
    box-shadow: var(--shadow-1);
    transition: var(--transition-base);
}

.answer-card:hover {
    box-shadow: var(--shadow-3);
    border-color: var(--colors-slate-5);
}

.student-name {
    font-weight: var(--font-weight-medium);
    color: var(--colors-slate-12);
    margin-bottom: var(--spacing-2);
    font-size: var(--font-size-2);
    line-height: var(--line-height-2);
}

.utterance-text {
    color: var(--colors-slate-11);
    font-size: var(--font-size-3);
    line-height: var(--line-height-4);
    margin: var(--spacing-2) 0;
}

.comment-text {
    color: var(--colors-slate-9);
    font-size: var(--font-size-2);
    font-style: italic;
    margin-top: var(--spacing-2);
    line-height: var(--line-height-2);
}

/* ── Top Example Cards ── */
.top-example-card {
    background: var(--colors-semantic-success-3);
    border: 1px solid var(--colors-semantic-success-9);
    border-left: 4px solid var(--colors-semantic-success-9);
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-4);
    margin-bottom: var(--spacing-2);
    transition: var(--transition-base);
}

.top-example-card:hover {
    box-shadow: var(--shadow-3);
}

.top-example-card .student-name {
    color: var(--colors-semantic-success-11);
}

.top-example-card .utterance-text {
    color: var(--colors-semantic-success-11);
}

/* ── Quick Feedback Card ── */
.quick-feedback-card {
    background: var(--colors-equ-blue-1);
    border: 1px solid var(--colors-equ-blue-4);
    border-left: 4px solid var(--colors-equ-blue-9);
    padding: var(--spacing-4) var(--spacing-5);
    border-radius: var(--radius-4);
    margin: var(--spacing-3) 0;
    color: var(--colors-equ-blue-12);
    font-size: var(--font-size-3);
    line-height: var(--line-height-4);
}

/* ── Expression Tags ── */
.expression-tag {
    display: inline-flex;
    align-items: center;
    padding: var(--spacing-1) var(--spacing-2);
    border-radius: var(--radius-full);
    background-color: var(--colors-equ-blue-2);
    color: var(--colors-equ-blue-9);
    font-size: var(--font-size-2);
    font-weight: var(--font-weight-medium);
    margin: var(--spacing-1);
    border: 1px solid var(--colors-equ-blue-4);
    transition: var(--transition-base);
}

.expression-tag:hover {
    background-color: var(--colors-equ-blue-3);
}

/* ── Plan Display ── */
.plan-display {
    background: var(--colors-slate-2);
    border-left: 3px solid var(--colors-equ-blue-9);
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-3);
    margin: var(--spacing-3) 0;
}

/* ── Chat Messages ── */
.chat-message {
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-4);
    margin-bottom: var(--spacing-3);
}

.chat-message.user {
    background: var(--colors-equ-blue-1);
    border-left: 3px solid var(--colors-equ-blue-9);
}

.chat-message.assistant {
    background: var(--colors-semantic-success-3);
    border-left: 3px solid var(--colors-semantic-success-9);
}

/* ── AI Chat Interface ── */

.chat-bubble {
    display: flex;
    flex-direction: column;
    max-width: 75%;
    margin-bottom: var(--spacing-2);
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.chat-bubble.user {
    align-self: flex-end;
    align-items: flex-end;
    margin-left: auto;
    margin-right: 0;
    width: fit-content;
    max-width: 75%;
}

.chat-bubble.assistant {
    align-self: flex-start;
    align-items: flex-start;
}

.chat-bubble-content {
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-4);
    word-wrap: break-word;
    line-height: var(--line-height-4);
    font-size: var(--font-size-3);
}

.chat-bubble.user .chat-bubble-content {
    background: var(--colors-equ-blue-9);
    color: white;
    border-bottom-right-radius: var(--radius-1);
}

.chat-bubble.assistant .chat-bubble-content {
    background: var(--colors-slate-2);
    color: var(--colors-slate-12);
    border-bottom-left-radius: var(--radius-1);
    border: 1px solid var(--colors-slate-4);
}

.chat-bubble-time {
    font-size: var(--font-size-1);
    color: var(--colors-slate-9);
    margin-top: var(--spacing-1);
    padding: 0 var(--spacing-2);
    text-align: right;
}

.chat-bubble.user .chat-bubble-time {
    text-align: right;
}

.chat-bubble.assistant .chat-bubble-time {
    text-align: left;
}

.chat-result-container {
    width: 100%;
    margin-top: var(--spacing-2);
    margin-bottom: var(--spacing-3);
}

.chat-input-container {
    border-top: 1px solid var(--colors-slate-4);
    padding: var(--spacing-3) var(--spacing-4);
    background: var(--colors-slate-1);
    display: flex;
    gap: var(--spacing-2);
    align-items: center;
}

.chat-input-wrapper {
    flex: 1;
    position: relative;
}

.chat-quick-questions {
    display: flex;
    flex-direction: row;
    flex-wrap: wrap;
    gap: var(--spacing-1);
    padding: var(--spacing-2) var(--spacing-3);
    background: var(--colors-slate-1);
    border-top: 1px solid var(--colors-slate-4);
    align-items: center;
    justify-content: flex-start;
}

.chat-quick-question-btn {
    background: white;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-full);
    padding: var(--spacing-1) var(--spacing-3);
    font-size: var(--font-size-2);
    color: var(--colors-slate-11);
    cursor: pointer;
    transition: var(--transition-base);
    white-space: nowrap;
}

.chat-quick-question-btn:hover {
    background: var(--colors-equ-blue-1);
    border-color: var(--colors-equ-blue-4);
    color: var(--colors-equ-blue-9);
}

/* ── AI Chat 頁：對話匡上方與左邊無空隙；sidebar 打開時主內容不被遮住 ── */
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) .block-container {
    padding: 0 16px 16px 0;
    max-width: 100%;
    overflow-x: visible;
}

/* 對話匡：固定高度、匡內捲動；預留底部給固定輸入+常見問題區；左與上無空隙 */
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-conversation-box):not(:has([data-testid="stHorizontalBlock"])) {
    max-height: min(55vh, calc(100vh - 140px));
    min-height: 200px;
    overflow-y: auto;
    overflow-x: hidden;
    padding: var(--spacing-2);
    margin: 0 0 var(--spacing-2) 0;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-4);
    background: var(--colors-slate-1);
}

.ai-chat-conversation-box {
    padding: var(--spacing-2);
}

/* AI chat 頁標題（對話匡上方） */
.ai-chat-page-title {
    font-size: var(--font-size-6);
    font-weight: var(--font-weight-bold);
    color: var(--colors-slate-12);
    margin: 0 0 var(--spacing-2) 0;
    line-height: var(--line-height-6);
}

/* 對話氣泡 */
.ai-chat-msg {
    padding: var(--spacing-2) var(--spacing-3);
    border-radius: var(--radius-4);
    margin-bottom: var(--spacing-1);
    font-size: var(--font-size-2);
    line-height: var(--line-height-3);
}

.ai-chat-msg-user {
    background: var(--colors-slate-3);
    color: var(--colors-slate-12);
    margin-left: auto;
    max-width: 85%;
}

.ai-chat-msg-assistant {
    background: transparent;
    color: var(--colors-slate-11);
}

.ai-chat-msg-assistant strong {
    color: var(--colors-slate-12);
}

.ai-chat-msg.ai-chat-embed {
    padding: var(--spacing-2);
    background: var(--colors-slate-1);
    border-radius: var(--radius-4);
    border: 1px solid var(--colors-slate-4);
}

/* 輸入框 + 常見問題：固定在畫面最下面；sidebar 打開時不覆蓋左側（從 sidebar 右緣開始） */
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) {
    position: fixed !important;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 10;
    margin: 0 !important;
    padding: var(--spacing-2) 16px var(--spacing-3);
    background: var(--colors-slate-1);
    border-top: 1px solid var(--colors-slate-4);
    box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.06);
}
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title):has(section[data-testid="stSidebar"]) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) {
    left: 21rem;
}

[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:first-of-type {
    margin-bottom: var(--spacing-1);
    width: 100%;
}
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:first-of-type > div {
    background: #FFFFFF;
    border: 1px solid #E0E1E6;
    border-radius: var(--radius-5);
    padding: var(--spacing-2) var(--spacing-3);
    box-shadow: var(--shadow-1);
    width: 100%;
}
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:first-of-type input {
    background-color: #FFFFFF !important;
}

[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:last-of-type {
    display: flex !important;
    flex-wrap: wrap;
    gap: var(--spacing-2);
    align-items: center;
    justify-content: flex-start;
}
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:last-of-type > div {
    flex: 0 1 auto !important;
    max-width: none !important;
}

/* 送出按鈕：在輸入框右側，accent #033256 */
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"] {
    background: #033256 !important;
    border: none !important;
    border-radius: var(--radius-4) !important;
    color: white !important;
    min-width: 56px;
    min-height: 38px;
    box-shadow: var(--shadow-2);
}
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:first-of-type .stButton > button[kind="primary"]:hover {
    background: var(--colors-equ-blue-10) !important;
}

/* 常問問題：無 emoji、12px、padding 4px */
[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:last-of-type .stButton > button {
    background: #FFFFFF !important;
    border: 1px solid #E0E1E6 !important;
    border-radius: 9999px !important;
    color: var(--colors-slate-11) !important;
    font-size: 12px !important;
    font-weight: var(--font-weight-medium) !important;
    padding: 4px !important;
    box-shadow: none !important;
    white-space: nowrap;
    width: fit-content !important;
}

[data-testid="stAppViewContainer"]:has(.ai-chat-page-title) [data-testid="stVerticalBlock"]:has(.ai-chat-input-row) [data-testid="stHorizontalBlock"]:last-of-type .stButton > button:hover {
    background: var(--colors-slate-2) !important;
    border-color: var(--colors-slate-5) !important;
    color: var(--colors-slate-12) !important;
}

/* 聊天界面優化 */

/* ── Correction Table：縮減多餘留白、平衡欄寬 ── */
.correction-table {
    width: 100%;
    table-layout: fixed;
    border-collapse: separate;
    border-spacing: 0;
    margin: var(--spacing-2) 0;
    border-radius: var(--radius-3);
    overflow: hidden;
    border: 1px solid var(--colors-slate-4);
}

.correction-table th:nth-child(1),
.correction-table td:nth-child(1) { width: 28%; }
.correction-table th:nth-child(2),
.correction-table td:nth-child(2) { width: 28%; }
.correction-table th:nth-child(3),
.correction-table td:nth-child(3) { width: 44%; }

.correction-table th {
    background: var(--colors-slate-2);
    padding: var(--spacing-1) var(--spacing-2);
    text-align: left;
    font-size: var(--font-size-2);
    font-weight: var(--font-weight-medium);
    color: var(--colors-slate-11);
    border-bottom: 1px solid var(--colors-slate-4);
}

.correction-table td {
    padding: var(--spacing-1) var(--spacing-2);
    border-bottom: 1px solid var(--colors-slate-2);
    font-size: var(--font-size-2);
    color: var(--colors-slate-11);
    line-height: var(--line-height-3);
    word-wrap: break-word;
    overflow-wrap: break-word;
}

.correction-table tr:last-child td {
    border-bottom: none;
}

.correction-original {
    color: var(--colors-semantic-error-9);
    text-decoration: line-through;
    text-decoration-color: rgba(229, 72, 77, 0.4);
}

.correction-fixed {
    color: var(--colors-semantic-success-9);
    font-weight: var(--font-weight-medium);
}

/* ── Correction Suggestion ── */
.correction-suggestion {
    background: var(--colors-slate-2);
    border-left: 4px solid var(--colors-equ-blue-9);
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-3);
    margin: var(--spacing-3) 0;
    font-size: var(--font-size-2);
    line-height: var(--line-height-4);
    color: var(--colors-slate-12);
}

/* ── Trend Indicators ── */
.trend-improving {
    color: var(--colors-semantic-success-9);
    font-weight: var(--font-weight-medium);
    font-size: var(--font-size-3);
}

.trend-stable {
    color: var(--colors-semantic-warning-9);
    font-weight: var(--font-weight-medium);
    font-size: var(--font-size-3);
}

.trend-declining {
    color: var(--colors-semantic-error-9);
    font-weight: var(--font-weight-medium);
    font-size: var(--font-size-3);
}

/* ── Data Insight Card ── */
.data-insight-card {
    background: white;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-4);
    padding: var(--spacing-3) var(--spacing-4);
    margin-bottom: var(--spacing-2);
    box-shadow: var(--shadow-1);
}

/* ── Usage Status ── */
.usage-status-mastered {
    color: var(--colors-semantic-success-9);
    font-weight: var(--font-weight-medium);
}

.usage-status-practicing {
    color: var(--colors-semantic-warning-9);
    font-weight: var(--font-weight-medium);
}

.usage-status-needs-work {
    color: var(--colors-semantic-error-9);
    font-weight: var(--font-weight-medium);
}

/* ── Handover Card ── */
.handover-card {
    background: var(--colors-semantic-warning-3);
    border: 1px solid var(--colors-semantic-warning-9);
    border-left: 4px solid var(--colors-semantic-warning-9);
    padding: var(--spacing-3) var(--spacing-4);
    border-radius: var(--radius-4);
    margin-bottom: var(--spacing-2);
    font-size: var(--font-size-2);
    color: var(--colors-semantic-warning-11);
    line-height: var(--line-height-3);
}

/* ── Section Headers ── */
.section-header {
    font-size: var(--font-size-5);
    font-weight: var(--font-weight-bold);
    color: var(--colors-slate-12);
    margin: var(--spacing-5) 0 var(--spacing-3) 0;
    padding-bottom: var(--spacing-2);
    border-bottom: 2px solid var(--colors-equ-blue-3);
    display: flex;
    align-items: center;
    gap: var(--spacing-2);
    line-height: var(--line-height-5);
}

<<<<<<< HEAD
=======
/* ── Data Tables (Platform style: light header, subtle border, rounded) ── */
div[data-testid="stDataFrame"] {
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-4);
    overflow: hidden;
    margin-top: var(--spacing-2);
    box-shadow: 0 1px 2px var(--overlays-black-alpha-1, rgba(0,0,0,0.05));
}
div[data-testid="stDataFrame"] table {
    margin: 0;
}
div[data-testid="stDataFrame"] thead tr th {
    background: var(--colors-slate-2) !important;
    color: var(--colors-slate-12) !important;
    font-weight: var(--font-weight-bold);
    padding: var(--spacing-2) var(--spacing-3);
    border-bottom: 1px solid var(--colors-slate-4);
}
div[data-testid="stDataFrame"] tbody tr td {
    padding: var(--spacing-2) var(--spacing-3);
    border-bottom: 1px solid var(--colors-slate-3);
    color: var(--colors-slate-11);
}
div[data-testid="stDataFrame"] tbody tr:hover td {
    background: var(--colors-slate-2);
}

>>>>>>> c2a1bd16115af1cea2fabe7402657b25846f1d76
/* ── Sidebar (ref: SideMenu_Open — light bg, active dark blue, right-only radius) ── */
section[data-testid="stSidebar"] {
    background: var(--colors-sand-1);
    border-right: 1px solid var(--colors-slate-4);
    padding: 0;
}

section[data-testid="stSidebar"] .stSidebarUserContent,
.stSidebarUserContent {
    padding: 32px 20px;
}

section[data-testid="stSidebar"] .stMarkdown h1 {
    font-size: var(--font-size-5);
    color: var(--colors-slate-12);
}

/* ── Sidebar Brand：固定在 header 左側（主內容區左緣，與 header 同高）── */
.sidebar-brand {
    position: fixed;
    top: 0;
    left: 21rem;  /* 緊接 sidebar 右緣，即 header 左側 */
    width: 14rem;
    height: 56px;
    min-height: 43px;
    z-index: 2;
    margin: 0;
    margin-left: 40px;
    padding: 0 var(--spacing-4);
    border: none;
    background: transparent;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    flex-wrap: nowrap;
}

/* Sidebar 的 close/collapse (X) icon 留在 sidebar 左上角 */
section[data-testid="stSidebar"] [class*="e2wxzia1"] {
    top: 0 !important;
    left: 0 !important;
    right: auto !important;
    z-index: 3;
}

.sidebar-brand .brand-icon {
    font-size: var(--font-size-6);
    display: inline-block;
    margin-right: var(--spacing-2);
    vertical-align: middle;
}

.sidebar-brand .brand-name {
    font-size: var(--font-size-4);
    font-weight: var(--font-weight-bold);
    color: var(--colors-slate-12);
    letter-spacing: var(--letter-spacing-3);
    line-height: var(--line-height-4);
    display: inline-block;
    vertical-align: middle;
}

.sidebar-brand .brand-tagline {
    font-size: var(--font-size-1);
    color: var(--colors-slate-9);
    margin-top: var(--spacing-1);
    line-height: var(--line-height-2);
    display: none;  /* header 列內只顯示 icon + 名稱，配合 56px 高 */
}
.sidebar-brand .brand-icon,
.sidebar-brand .brand-name {
    margin-top: 0;
    margin-bottom: 0;
}

/* ── Sidebar Section Title (group label) ── */
.sidebar-section-title {
    font-size: var(--font-size-1);
    font-weight: var(--font-weight-medium);
    text-transform: uppercase;
    letter-spacing: var(--letter-spacing-1);
    color: var(--colors-slate-8);
    margin: var(--spacing-4) var(--spacing-4) var(--spacing-2);
    padding-top: var(--spacing-3);
    border-top: 1px solid var(--colors-slate-4);
}

.sidebar-section-title:first-child {
    border-top: none;
    padding-top: 0;
    margin-top: var(--spacing-3);
}

/* ── Sidebar Divider (thin grey between groups) ── */
section[data-testid="stSidebar"] hr {
    border: none;
    border-top: 1px solid var(--colors-slate-4);
    margin: var(--spacing-2) var(--spacing-4);
}

/* ── Sidebar Nav Buttons (ref: open menu — active = dark blue, right-only radius) ── */
section[data-testid="stSidebar"] .stButton {
    width: 100%;
    margin: var(--spacing-1) 0;
}

section[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    background: transparent;
    border: none;
    color: var(--colors-slate-11);
    font-weight: var(--font-weight-regular);
    text-align: left;
    padding: var(--spacing-2) var(--spacing-4);
    border-radius: 0 var(--radius-3) var(--radius-3) 0;
    transition: var(--transition-base);
    margin: 0;
    justify-content: flex-start;
    font-size: var(--font-size-2);
    line-height: var(--line-height-3);
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--colors-sand-2);
    color: var(--colors-slate-12);
}

section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: var(--colors-equ-blue-9) !important;
    color: white !important;
    box-shadow: none;
    font-weight: var(--font-weight-medium) !important;
    border-radius: 0 var(--radius-3) var(--radius-3) 0;
}

section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
    background: var(--colors-equ-blue-10) !important;
    box-shadow: none;
}

/* Fallback: active nav when set via inline style */
section[data-testid="stSidebar"] .stButton > button[style*="background: var(--colors-equ-blue-9)"],
section[data-testid="stSidebar"] .stButton > button[style*="background:#033256"] {
    background: var(--colors-equ-blue-9) !important;
    color: white !important;
    font-weight: var(--font-weight-medium) !important;
    border-radius: 0 var(--radius-3) var(--radius-3) 0;
}

/* ── Sidebar Selectbox ── */
section[data-testid="stSidebar"] .stSelectbox > div > div {
    background: white;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-2);
    padding: var(--spacing-2) var(--spacing-3);
    font-size: var(--font-size-2);
    transition: var(--transition-base);
}

section[data-testid="stSidebar"] .stSelectbox > div > div:hover {
    border-color: var(--colors-slate-6);
}

/* ── Sidebar Caption ── */
section[data-testid="stSidebar"] .stCaption {
    color: var(--colors-slate-9);
    font-size: var(--font-size-1);
    margin-top: var(--spacing-1);
    padding: 0 var(--spacing-4);
}

/* ── Sidebar Expander ── */
section[data-testid="stSidebar"] .streamlit-expanderHeader {
    padding: var(--spacing-2) var(--spacing-4);
    color: var(--colors-slate-11);
    font-size: var(--font-size-2);
}

section[data-testid="stSidebar"] .streamlit-expanderHeader:hover {
    color: var(--colors-slate-12);
}

/* ── Button Overrides ── */
.stButton > button {
    border-radius: var(--radius-3);
    font-weight: var(--font-weight-medium);
    font-size: var(--font-size-2);
    transition: var(--transition-base);
    padding: var(--spacing-2) var(--spacing-4);
}

.stButton > button[kind="primary"] {
    background: var(--colors-equ-blue-9);
    border: none;
    box-shadow: var(--shadow-2);
    color: white;
}

.stButton > button[kind="primary"]:hover {
    background: var(--colors-equ-blue-10);
    box-shadow: var(--shadow-3);
}

/* ── Tab Overrides ── */
.stTabs [data-baseweb="tab-list"] {
    gap: var(--spacing-1);
    border-bottom: 2px solid var(--colors-slate-2);
}

.stTabs [data-baseweb="tab"] {
    border-radius: var(--radius-3) var(--radius-3) 0 0;
    font-weight: var(--font-weight-medium);
    font-size: var(--font-size-2);
    padding: var(--spacing-2) var(--spacing-3);
}

/* ── Expander Overrides ── */
.streamlit-expanderHeader {
    font-weight: var(--font-weight-medium);
    color: var(--colors-slate-11);
    font-size: var(--font-size-2);
}

/* ── Metric Overrides ── */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--colors-slate-4);
    border-radius: var(--radius-4);
    padding: var(--spacing-3) var(--spacing-3);
    box-shadow: var(--shadow-1);
}

[data-testid="stMetricLabel"] {
    font-size: var(--font-size-1);
    text-transform: uppercase;
    letter-spacing: var(--letter-spacing-1);
    color: var(--colors-slate-9);
}

/* ── Info / Warning / Success boxes ── */
.stAlert {
    border-radius: var(--radius-3);
    font-size: var(--font-size-2);
    line-height: var(--line-height-3);
    padding: var(--spacing-3) var(--spacing-4);
}

/* ── Divider ── */
hr {
    border: none;
    border-top: 1px solid var(--colors-slate-3);
    margin: var(--spacing-5) 0;
}

/* ── Footer ── */
.app-footer {
    text-align: center;
    color: var(--colors-slate-8);
    font-size: var(--font-size-1);
    padding: var(--spacing-5) 0 var(--spacing-2);
    letter-spacing: var(--letter-spacing-1);
    line-height: var(--line-height-1);
}

.app-footer a {
    color: var(--colors-equ-blue-9);
    text-decoration: none;
}

/* ── Empty State ── */
.empty-state {
    text-align: center;
    padding: var(--spacing-7) var(--spacing-5);
    color: var(--colors-slate-8);
}

.empty-state .empty-icon {
    font-size: var(--font-size-8);
    margin-bottom: var(--spacing-3);
    display: block;
}

.empty-state .empty-text {
    font-size: var(--font-size-3);
    color: var(--colors-slate-9);
    line-height: var(--line-height-3);
}

/* ── UC-04 Usage Summary ── */
.usage-summary {
    background: var(--colors-equ-blue-1);
    border: 1px solid var(--colors-equ-blue-3);
    border-radius: var(--radius-4);
    padding: var(--spacing-3) var(--spacing-4);
    margin-bottom: var(--spacing-3);
    font-size: var(--font-size-2);
    color: var(--colors-equ-blue-12);
    display: flex;
    align-items: center;
    gap: var(--spacing-3);
    flex-wrap: wrap;
    line-height: var(--line-height-3);
}

.usage-summary .usage-count {
    font-weight: var(--font-weight-medium);
}

/* ── Scrollbar ── */
::-webkit-scrollbar {
    width: var(--spacing-2);
    height: var(--spacing-2);
}

::-webkit-scrollbar-track {
    background: transparent;
}

::-webkit-scrollbar-thumb {
    background: var(--colors-slate-5);
    border-radius: var(--radius-1);
}

::-webkit-scrollbar-thumb:hover {
    background: var(--colors-slate-6);
}
</style>
"""

# 表情符號
EMOJI = {
    "teacher": "👨‍🏫",
    "student": "👨‍🎓",
    "class": "🏫",
    "check": "✅",
    "warning": "⚠️",
    "error": "❌",
    "chart": "📊",
    "search": "🔍",
    "lightbulb": "💡",
    "star": "⭐",
    "trophy": "🏆",
    "target": "🎯",
    "book": "📚",
    "chat": "💬",
    "compass": "🧭",
}

# 顏色主題
COLORS = {
    "primary": "#033256",
    "secondary": "#5680a6",
    "success": "#10b981",
    "warning": "#f59e0b",
    "danger": "#ef4444",
    "info": "#3b82f6",
    "gray": "#64748b",
}

# Stat Card 配色
STAT_ACCENTS = ["accent-navy", "accent-emerald", "accent-amber", "accent-rose"]
