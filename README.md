# Teaching Compass PoC

LANGXIntelligence 的概念驗證版本 - 讓教師能用自然語言分析學生英語對話數據的工具。

## 功能特色

### 支援的教師使用場景（UC）

1. **UC-01: 查看學生回答列表** - 一次查看全班對同一問題的回答
2. **UC-02: 好的回答範例** - 提取優秀的語法和表達使用範例
3. **UC-03: 常見錯誤分析** - 識別全班常見的文法錯誤
4. **UC-04: 教學內容使用確認** - 驗證教過的內容是否被實際使用
5. **UC-05: 個別學生分析** - 了解特定學生的學習困難
6. **UC-06: 整體概覽** - 班級或年級層級的統計分析

## 技術架構

- **前端**: Streamlit
- **AI 引擎**: Claude 3.5 Sonnet (Anthropic API)
- **數據庫**: DuckDB (本地)
- **語言**: Python 3.11+

## 快速開始

### 1. 安裝依賴

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 設置環境變數

創建 `.env` 文件：
```
ANTHROPIC_API_KEY=your_api_key_here
```

### 3. 初始化數據

```bash
python scripts/init_data.py
```

### 4. 啟動應用

```bash
streamlit run app.py
```

應用會在 http://localhost:8501 啟動

## 專案結構

```
teaching-compass-poc/
├── app.py                      # Streamlit 主應用
├── requirements.txt            # Python 依賴
├── .env                        # 環境變數（不提交到 git）
├── data/
│   ├── teaching_compass.db    # DuckDB 數據庫
│   └── mock_data.py           # 模擬數據生成器
├── src/
│   ├── __init__.py
│   ├── db_manager.py          # 數據庫管理
│   ├── llm_engine.py          # LLM 分析引擎
│   ├── plan_generator.py      # 分析計劃生成器
│   └── session_manager.py     # Session 管理
├── scripts/
│   └── init_data.py           # 數據初始化腳本
└── ui/
    ├── __init__.py
    ├── components.py          # UI 組件
    └── styles.py              # 樣式定義
```

## Demo 使用流程

1. 選擇班級（例如：3A）
2. 在聊天框輸入自然語言問題，例如：
   - "顯示所有學生對 'What did you do last weekend?' 的回答"
   - "找出全班最常犯的文法錯誤"
   - "分析田中太郎的學習狀況"
3. 系統會自動生成分析計劃並執行
4. 查看結果並導出報告

## 開發注意事項

- 本 POC 使用模擬數據，不連接真實的 BigQuery
- Session 管理使用內存，重啟後會重置
- 文法分析使用預生成的數據，不執行實時批次處理

## 授權

內部使用 - LANGX Intelligence Team
