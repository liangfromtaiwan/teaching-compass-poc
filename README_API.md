# Teaching Compass API 使用說明

## 啟動 API 服務器

### 方法 1: 使用 Python 直接運行
```bash
python api.py
```

### 方法 2: 使用 Uvicorn
```bash
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

API 服務器將在 `http://localhost:8000` 啟動。

## 配置 Streamlit 應用使用 API

### 方法 1: 通過環境變數
創建或修改 `.env` 文件：
```env
USE_API=true
API_URL=http://localhost:8000
```

### 方法 2: 在代碼中啟用
在 `app.py` 中設置：
```python
st.session_state.use_api = True
st.session_state.api_url = "http://localhost:8000"
```

## API 端點

### 1. 健康檢查
```
GET /health
```

### 2. 分析請求
```
POST /api/analyze
Content-Type: application/json

{
    "question": "顯示所有學生回答",
    "context": {
        "class_id": "class_001",
        "user_id": null,
        "agent_question": null
    }
}
```

### 3. 聊天請求
```
POST /api/chat
Content-Type: application/json

{
    "message": "顯示所有學生回答",
    "context": {
        "class_id": "class_001",
        "user_id": null,
        "agent_question": null
    },
    "chat_history": []
}
```

## 響應格式

### 成功響應
```json
{
    "success": true,
    "result": {
        "analysis_type": "utterance_list",
        "answers": [...],
        ...
    },
    "plan": {
        "analysis_type": "utterance_list",
        "question": "顯示所有學生回答"
    },
    "summary": "✅ 找到了 10 個學生回答"
}
```

### 錯誤響應
```json
{
    "success": false,
    "message": "處理失敗: 錯誤詳情",
    "error": "錯誤詳情"
}
```

## 測試 API

使用 curl 測試：
```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "顯示所有學生回答",
    "context": {
      "class_id": "class_001"
    }
  }'
```

## 注意事項

1. 確保 API 服務器在 Streamlit 應用啟動前運行
2. 如果 API 服務器無法連接，應用會自動回退到本地模式
3. 生產環境中應該設置具體的 CORS 域名，而不是允許所有來源
