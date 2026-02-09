# FastAPI Demo - 快速上手與入門學習

這是一個簡單的 FastAPI 範本專案，適合快速上手與入門學習。

## 功能特色

1. **FastAPI RESTful API**
   - `/health` - 健康檢查端點
   - `/items` - 物品管理端點（GET/POST）

2. **背景任務排程**
   - 使用 APScheduler 每分鐘執行一次背景任務
   - 自動記錄當前時間到日誌

3. **清晰的專案結構**
   - 模組化設計
   - 適當的註解與文檔

4. **單元測試**
   - 完整的測試覆蓋
   - 使用 pytest 框架

## 專案結構

```
FastAPIDemo/
├── app/                    # 應用程式主目錄
│   ├── __init__.py
│   ├── main.py            # FastAPI 主應用程式
│   ├── routers/           # 路由模組
│   │   ├── __init__.py
│   │   ├── health.py      # 健康檢查路由
│   │   └── items.py       # 物品管理路由
│   ├── models/            # 資料模型
│   │   ├── __init__.py
│   │   ├── item.py        # 物品資料模型
│   │   └── item_store.py  # 物品儲存模組
│   └── scheduler/         # 排程器模組
│       ├── __init__.py
│       └── tasks.py       # 背景任務定義
├── tests/                 # 測試檔案
│   ├── __init__.py
│   ├── test_health.py
│   └── test_items.py
├── docs/                  # 文檔
│   ├── html/             # HTML 文檔
│   └── diagrams/         # Mermaid 圖表
├── requirements.txt      # 依賴套件
└── README.md             # 專案說明
```

## 安裝與啟動

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 啟動服務

**推薦方式（避免權限問題）：**
```bash
python -m uvicorn app.main:app --reload
```

**或使用啟動腳本（Windows）：**
```bash
start_simple.bat
```

**傳統方式（如果遇到權限問題請使用上面方式）：**
```bash
uvicorn app.main:app --reload
```

服務將在 `http://localhost:8000` 啟動

### 3. 查看 API 文檔

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端點

### GET /health
健康檢查端點

**回應範例：**
```json
{
  "status": "ok",
  "message": "服務運行正常"
}
```

### GET /items
取得所有物品清單

**回應範例：**
```json
[
  {
    "id": 1,
    "name": "範例物品",
    "description": "這是一個範例物品"
  }
]
```

### POST /items
新增一筆物品

**請求範例：**
```json
{
  "name": "新物品",
  "description": "物品描述"
}
```

**回應範例：**
```json
{
  "id": 1,
  "name": "新物品",
  "description": "物品描述"
}
```

## 執行測試

```bash
pytest
```

或使用詳細輸出：

```bash
pytest -v
```

## 背景任務

專案使用 APScheduler 在背景執行排程任務，每分鐘會自動執行一次 `print_current_time` 函式，並將當前時間記錄到日誌中。

## 開發說明

- 所有路由都在 `app/routers/` 目錄下
- 資料模型定義在 `app/models/` 目錄下
- 背景任務定義在 `app/scheduler/tasks.py`
- 測試檔案在 `tests/` 目錄下

## 技術棧

- **FastAPI**: 現代化的 Python Web 框架
- **APScheduler**: 背景任務排程
- **Pydantic**: 資料驗證
- **Pytest**: 測試框架

## 授權

MIT License
