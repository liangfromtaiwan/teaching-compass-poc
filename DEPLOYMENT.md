# Teaching Compass PoC - 完整部署指南

## 📋 目錄

1. [環境準備](#環境準備)
2. [專案安裝](#專案安裝)
3. [配置設定](#配置設定)
4. [數據初始化](#數據初始化)
5. [啟動應用](#啟動應用)
6. [功能演示](#功能演示)
7. [常見問題](#常見問題)

---

## 🚀 環境準備

### 系統要求

- Python 3.11 或以上
- 8GB RAM（建議）
- 500MB 磁碟空間

### 必備工具

1. **Python 安裝**
   ```bash
   # macOS (使用 Homebrew)
   brew install python@3.11
   
   # Windows (從官網下載)
   # https://www.python.org/downloads/
   
   # Linux (Ubuntu/Debian)
   sudo apt update
   sudo apt install python3.11 python3.11-venv
   ```

2. **Git 安裝**（如果從 Git 獲取專案）
   ```bash
   # macOS
   brew install git
   
   # Windows
   # https://git-scm.com/download/win
   
   # Linux
   sudo apt install git
   ```

---

## 📦 專案安裝

### Step 1: 獲取專案代碼

如果專案在 Git repository:
```bash
git clone <repository-url>
cd teaching-compass-poc
```

如果使用本地文件，直接進入專案目錄:
```bash
cd teaching-compass-poc
```

### Step 2: 創建虛擬環境

```bash
# 創建虛擬環境
python3 -m venv venv

# 啟動虛擬環境
# macOS/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

你應該看到命令提示符前面出現 `(venv)`。

### Step 3: 安裝依賴套件

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

這會安裝以下套件:
- streamlit (Web UI)
- anthropic (Claude API)
- duckdb (本地數據庫)
- pandas (數據處理)
- python-dotenv (環境變數)
- pydantic (數據驗證)
- plotly (圖表)
- openpyxl (Excel 導出)

---

## ⚙️ 配置設定

### Step 1: 創建環境變數文件

```bash
# 複製範例文件
cp .env.example .env

# 編輯 .env 文件
# macOS/Linux:
nano .env

# Windows:
notepad .env
```

### Step 2: 配置 Anthropic API Key

1. **獲取 API Key**
   - 訪問 https://console.anthropic.com/
   - 登入或註冊帳號
   - 進入 "API Keys" 頁面
   - 點擊 "Create Key"
   - 複製生成的 API key

2. **填入 .env 文件**
   ```env
   ANTHROPIC_API_KEY=sk-ant-api03-your-actual-api-key-here
   
   # 其他設定（通常不需要修改）
   DB_PATH=data/teaching_compass.db
   LLM_MODEL=claude-3-5-sonnet-20241022
   LLM_MAX_TOKENS=4096
   LLM_TEMPERATURE=0.0
   ```

3. **保存並關閉文件**

⚠️ **重要提醒**: 
- 不要將 `.env` 文件提交到 Git
- 不要分享你的 API key
- API key 會產生費用，請妥善保管

---

## 🗄️ 數據初始化

### Step 1: 初始化數據庫

```bash
python scripts/init_data.py
```

你應該看到類似以下的輸出:
```
============================================================
Teaching Compass - 數據庫初始化
============================================================

✓ 刪除舊數據庫: data/teaching_compass.db
✓ 連接到數據庫: data/teaching_compass.db
✓ 所有表格創建完成

載入模擬數據...
生成模擬數據...
✓ 生成 50 個對話 sessions
✓ 生成 XXX 個對話 turns
✓ 生成 50 個文法分析
✓ 生成 XXX 個文法錯誤記錄

✓ 插入 50 筆數據到 dialogue_data
✓ 插入 XXX 筆數據到 dialogue_turns
✓ 插入 50 筆數據到 grammar_analysis
✓ 插入 XXX 筆數據到 grammar_errors

數據驗證:
  dialogue_data: 50 筆
  dialogue_turns: XXX 筆
  grammar_analysis: 50 筆
  grammar_errors: XXX 筆

✓ 數據庫初始化完成！

============================================================
初始化完成！現在可以運行: streamlit run app.py
============================================================
```

### Step 2: 驗證數據

檢查是否生成了數據庫文件:
```bash
ls -lh data/teaching_compass.db
```

---

## 🎬 啟動應用

### 啟動 Streamlit 應用

```bash
streamlit run app.py
```

你應該看到:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

### 訪問應用

1. 打開瀏覽器
2. 訪問 http://localhost:8501
3. 你應該看到 Teaching Compass 的主界面

---

## 🎯 功能演示

### Demo 流程（15-20 分鐘）

#### 1. 基本導覽（2 分鐘）

1. **選擇班級**
   - 在左側邊欄選擇 "3A" 班
   - 觀察統計卡片更新

2. **查看概覽**
   - 學生人數
   - 對話次數
   - 錯誤記錄
   - AI 問題數量

#### 2. UC-01: 查看學生回答（5 分鐘）

1. **選擇預設查詢 Tab**
2. **展開 "UC-01: 查看學生回答"**
3. **選擇問題**: "What did you do last weekend?"
4. **點擊 "查看回答"**

**展示重點**:
- 所有學生的回答一目了然
- AI 自動評分（OK / Almost / Needs follow-up）
- 具體的評語和建議

#### 3. UC-03: 常見錯誤分析（5 分鐘）

1. **展開 "UC-03: 常見錯誤分析"**
2. **點擊 "分析常見錯誤"**

**展示重點**:
- 錯誤類型統計（時態錯誤、主謂一致等）
- 具體錯誤範例
- 正確的改寫
- AI 生成的教學建議

#### 4. UC-05: 個別學生分析（5 分鐘）

1. **展開 "UC-05: 個別學生分析"**
2. **選擇學生**: "田中太郎"
3. **點擊 "分析學生表現"**

**展示重點**:
- 學生的整體表現
- 優勢和需要改進的地方
- 個性化的學習建議
- 常見錯誤模式

#### 5. 自然語言查詢（3 分鐘）

1. **切換到 "自然語言查詢" Tab**
2. **輸入問題**，例如:
   - "顯示所有學生對 'What is your favorite food?' 的回答"
   - "找出使用過去式的句子"
   - "分析佐藤花子的表現"

**展示重點**:
- 用自然語言提問
- AI 自動理解意圖
- 生成對應的分析

---

## 💡 Demo 腳本建議

### 開場白（1 分鐘）

> "各位好，今天要展示的是 Teaching Compass，一個讓老師能用自然語言分析學生英語對話數據的工具。傳統上，老師需要花大量時間手動檢查每個學生的表現，但現在我們可以讓 AI 幫忙。"

### UC-01 演示（3 分鐘）

> "假設我剛上完課，想快速了解學生對某個問題的理解程度。我選擇班級 3A，然後選擇 AI 問過的問題 'What did you do last weekend?'，點擊查看回答。"

> "你們看，系統立即顯示了全班所有學生的回答，並且 AI 已經自動評分。綠色標籤表示回答很好，橙色表示有小問題，紅色表示需要特別關注。每個回答下面還有具體的評語。"

### UC-03 演示（3 分鐘）

> "接下來，如果我想了解全班最常犯的錯誤是什麼，我可以點擊'分析常見錯誤'。系統會分析所有對話，找出錯誤模式。"

> "你們看，最常見的是時態錯誤，有 X 次。系統還提供了具體範例，顯示學生的錯誤用法和正確的改法。最重要的是，AI 還給出了教學建議，告訴我下次應該重點講解什麼。"

### UC-05 演示（3 分鐘）

> "如果我想個別輔導某個學生，比如田中太郎，我可以選擇他的名字並分析。系統會生成一份完整的學習檔案。"

> "包括他的整體表現、優勢、需要改進的地方，以及個性化的學習建議。這樣我就能在很短的時間內，給每個學生精準的反饋。"

### 自然語言查詢演示（2 分鐘）

> "最後，如果預設查詢不能滿足需求，我可以用自然語言直接提問。比如'找出使用了過去式的句子'，系統會自動理解並執行。"

### 結尾（1 分鐘）

> "這就是 Teaching Compass。它讓老師不需要懂 SQL，不需要手動分析，就能用數據驅動教學決策。我們相信這能大幅提升教學效率和學生學習成果。謝謝！"

---

## 🐛 常見問題

### Q1: 啟動時出現 "No module named 'streamlit'"

**解決方法**:
```bash
# 確認虛擬環境已啟動
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# 重新安裝依賴
pip install -r requirements.txt
```

### Q2: 數據庫初始化失敗

**解決方法**:
```bash
# 刪除舊數據庫
rm data/teaching_compass.db

# 重新初始化
python scripts/init_data.py
```

### Q3: API Key 錯誤

**症狀**: "Invalid API Key" 或 "Authentication failed"

**解決方法**:
1. 檢查 `.env` 文件中的 API key 是否正確
2. 確認沒有多餘的空格或換行
3. 重新從 Anthropic Console 複製 API key

### Q4: LLM 分析失敗

**症狀**: 分析結果顯示 "Unknown" 評分

**原因**: 可能是 API 請求失敗或 token 超限

**解決方法**:
- 檢查網路連接
- 查看終端機的錯誤訊息
- 如果是 token 超限，減少查詢的數據量

### Q5: 無法訪問 localhost:8501

**解決方法**:
```bash
# 檢查端口是否被占用
# macOS/Linux:
lsof -i :8501

# Windows:
netstat -ano | findstr :8501

# 使用其他端口
streamlit run app.py --server.port 8502
```

---

## 📊 性能優化建議

### 1. 限制查詢範圍

如果數據量很大，可以:
- 限制日期範圍
- 限制學生數量
- 使用更具體的查詢條件

### 2. 調整 LLM 參數

在 `.env` 中:
```env
LLM_MAX_TOKENS=2048  # 降低 token 數量可加快速度
```

### 3. 緩存策略

Streamlit 自帶緩存，重複查詢會更快。

---

## 🔒 安全注意事項

1. **不要提交敏感資訊到 Git**
   - `.env` 文件
   - 數據庫文件（`.db`）
   - API keys

2. **API Key 管理**
   - 定期更換 API key
   - 監控 API 使用量
   - 設定使用限制

3. **數據隱私**
   - 模擬數據可以安全分享
   - 真實學生數據需要脫敏處理

---

## 📞 支援

如遇到問題:
1. 檢查本文檔的「常見問題」章節
2. 查看終端機的錯誤訊息
3. 聯絡開發團隊

---

## 🎉 恭喜！

你已經成功部署了 Teaching Compass PoC！

現在你可以:
- ✅ 演示給團隊看
- ✅ 展示給客戶或教育委員會
- ✅ 收集反饋並規劃下一步
- ✅ 開始思考正式版的功能

祝展示順利！ 🚀
