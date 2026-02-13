# Teaching Compass PoC - 快速啟動指南 🚀

## 5 分鐘快速啟動

### Step 1: 環境準備（1 分鐘）
```bash
# 創建虛擬環境
python3 -m venv venv

# 啟動虛擬環境
source venv/bin/activate  # macOS/Linux
# 或 venv\Scripts\activate  # Windows
```

### Step 2: 安裝依賴（2 分鐘）
```bash
pip install -r requirements.txt
```

### Step 3: 配置 API Key（1 分鐘）
```bash
# 創建 .env 文件
cp .env.example .env

# 編輯 .env 並填入你的 Anthropic API Key
# ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
```

### Step 4: 初始化數據（30 秒）
```bash
python scripts/init_data.py
```

### Step 5: 啟動應用（30 秒）
```bash
streamlit run app.py
```

瀏覽器會自動打開 http://localhost:8501 🎉

---

## Demo 快速流程（10 分鐘）

### 1. 選擇班級（30 秒）
- 左側邊欄選擇 "3A"

### 2. UC-01: 查看回答（3 分鐘）
- 點擊「預設查詢」Tab
- 展開「UC-01: 查看學生回答」
- 選擇 "What did you do last weekend?"
- 點擊「查看回答」
- **展示**: AI 自動評分和評語

### 3. UC-03: 錯誤分析（3 分鐘）
- 展開「UC-03: 常見錯誤分析」
- 點擊「分析常見錯誤」
- **展示**: 錯誤統計和教學建議

### 4. UC-05: 個別學生（3 分鐘）
- 展開「UC-05: 個別學生分析」
- 選擇「田中太郎」
- 點擊「分析學生表現」
- **展示**: 個性化學習檔案

### 5. 自然語言查詢（1 分鐘）
- 切換到「自然語言查詢」Tab
- 輸入: "找出全班最常犯的錯誤"
- **展示**: AI 理解自然語言

---

## 常見問題快速解決

### ❌ ModuleNotFoundError
```bash
# 確認虛擬環境已啟動
source venv/bin/activate
pip install -r requirements.txt
```

### ❌ API Key Error
```bash
# 檢查 .env 文件
cat .env
# 確認 ANTHROPIC_API_KEY 正確無誤
```

### ❌ Database Not Found
```bash
# 重新初始化
python scripts/init_data.py
```

### ❌ Port 8501 Already in Use
```bash
# 使用其他端口
streamlit run app.py --server.port 8502
```

---

## 專案結構概覽

```
teaching-compass-poc/
├── app.py                      # ⭐ 主應用入口
├── requirements.txt            # Python 依賴
├── .env                        # 🔒 API Key 配置
├── README.md                   # 專案說明
├── DEPLOYMENT.md               # 完整部署指南
│
├── data/
│   ├── mock_data.py           # 模擬數據生成器
│   └── teaching_compass.db    # DuckDB 數據庫
│
├── src/
│   ├── db_manager.py          # 數據庫管理
│   ├── session_manager.py     # Session 和查詢邏輯
│   ├── plan_generator.py      # 分析計劃生成
│   └── llm_engine.py          # Claude API 集成
│
├── ui/
│   ├── components.py          # UI 組件
│   └── styles.py              # 樣式定義
│
└── scripts/
    └── init_data.py           # 數據初始化腳本
```

---

## 核心功能清單

✅ **UC-01**: 查看學生回答列表 + AI 評分  
✅ **UC-02**: 好的表達範例提取  
✅ **UC-03**: 常見文法錯誤分析  
✅ **UC-04**: 教學內容使用確認  
✅ **UC-05**: 個別學生學習檔案  
✅ **UC-06**: 班級整體統計概覽  
✅ **自然語言查詢**: 用對話方式提問  
✅ **LLM 增強**: Claude 3.5 Sonnet 智能分析  

---

## 技術棧

| 層級 | 技術 |
|------|------|
| 前端 | Streamlit |
| AI | Claude 3.5 Sonnet |
| 數據庫 | DuckDB |
| 語言 | Python 3.11+ |

---

## Demo 演講稿（1 分鐘版）

> "各位好，這是 Teaching Compass，一個讓老師用自然語言分析學生英語對話的工具。"

> "過去老師需要手動檢查每個學生的表現，現在只要選擇班級，點擊查詢，AI 就會自動分析全班回答、找出常見錯誤、並生成個性化建議。"

> "比如這裡，AI 已經把全班對同一個問題的回答都評分好了。綠色是優秀，橙色需要改進，紅色需要特別關注。"

> "我們還能分析個別學生，系統會生成完整的學習檔案，包括優勢、弱點和具體建議。"

> "最重要的是，老師不需要懂 SQL，直接用自然語言提問就行。這讓教學決策真正做到數據驅動。謝謝！"

---

## 下一步行動

### 立即行動
1. ⭐ 運行一次完整 demo
2. 📝 記錄遇到的問題
3. 💡 收集團隊反饋

### 短期規劃
- 測試更多查詢場景
- 優化 UI/UX
- 準備客戶演示

### 長期規劃
- 連接真實 BigQuery 數據
- 實現更多 UC 場景
- 部署到雲端（Cloud Run）

---

## 需要幫助？

📖 查看 [DEPLOYMENT.md](DEPLOYMENT.md) 獲取完整文檔  
📧 聯絡開發團隊  
💬 提交 Issue

---

**祝你 Demo 成功！** 🎉
