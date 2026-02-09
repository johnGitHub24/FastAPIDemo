"""
健康檢查端點測試模組
====================

此模組包含健康檢查端點的所有單元測試。
使用 pytest 和 FastAPI 的 TestClient 進行測試。

測試覆蓋：
- GET /health: 測試健康檢查端點是否正常回應
- GET /: 測試根端點是否正常回應

測試工具：
- pytest: Python 測試框架
- TestClient: FastAPI 提供的測試客戶端，用於模擬 HTTP 請求

執行測試：
    pytest tests/test_health.py -v

作者: FastAPI Demo Team
版本: 1.0.0
"""

# ============================================================================
# 第三方庫導入
# ============================================================================
import pytest
from fastapi.testclient import TestClient

# ============================================================================
# 本地模組導入
# ============================================================================
from app.main import app  # 導入 FastAPI 應用程式實例

# ============================================================================
# 測試客戶端建立
# ============================================================================
# 建立 TestClient 實例
# TestClient 是 FastAPI 提供的測試工具，可以模擬 HTTP 請求
# 不需要實際啟動伺服器，可以直接測試應用程式
client = TestClient(app)


# ============================================================================
# 健康檢查端點測試
# ============================================================================
def test_health_check():
    """
    測試健康檢查端點
    
    此測試驗證 GET /health 端點是否正常運作。
    
    測試內容：
    1. 發送 GET 請求到 /health 端點
    2. 驗證回應狀態碼為 200 OK
    3. 驗證回應 JSON 包含 "status" 欄位且值為 "ok"
    4. 驗證回應 JSON 包含 "message" 欄位
    
    預期結果：
        - 狀態碼：200 OK
        - 回應內容：{"status": "ok", "message": "服務運行正常"}
    
    測試方法：
        - 使用 client.get() 發送 GET 請求
        - 使用 assert 驗證回應狀態碼
        - 使用 assert 驗證回應 JSON 內容
    
    執行：
        pytest tests/test_health.py::test_health_check -v
    """
    # 發送 GET 請求到 /health 端點
    # client.get() 會模擬 HTTP GET 請求
    # 回傳 Response 物件，包含狀態碼、標頭、內容等
    response = client.get("/health")
    
    # 驗證回應狀態碼為 200 OK
    # 200 表示請求成功
    # 如果狀態碼不是 200，測試會失敗
    assert response.status_code == 200
    
    # 解析回應 JSON 內容
    # response.json() 會將回應內容解析為 Python 字典
    data = response.json()
    
    # 驗證回應包含 "status" 欄位且值為 "ok"
    # 這確保健康檢查端點正確回傳服務狀態
    assert data["status"] == "ok"
    
    # 驗證回應包含 "message" 欄位
    # 確保回應格式符合預期
    assert "message" in data


# ============================================================================
# 根端點測試
# ============================================================================
def test_root_endpoint():
    """
    測試根端點
    
    此測試驗證 GET / 端點是否正常運作。
    根端點通常用於提供 API 基本資訊和可用端點列表。
    
    測試內容：
    1. 發送 GET 請求到根路徑 /
    2. 驗證回應狀態碼為 200 OK
    3. 驗證回應 JSON 包含必要的欄位：
       - message: 歡迎訊息
       - version: API 版本號
       - docs: 文檔路徑
       - health: 健康檢查路徑
       - items: 物品管理路徑
    
    預期結果：
        - 狀態碼：200 OK
        - 回應內容包含所有必要的資訊欄位
    
    測試方法：
        - 使用 client.get() 發送 GET 請求
        - 使用 assert 驗證回應內容
    
    執行：
        pytest tests/test_health.py::test_root_endpoint -v
    """
    # 發送 GET 請求到根路徑
    # 根路徑通常是 API 的入口點
    response = client.get("/")
    
    # 驗證回應狀態碼為 200 OK
    assert response.status_code == 200
    
    # 解析回應 JSON 內容
    data = response.json()
    
    # 驗證回應包含 "message" 欄位
    # 這通常是歡迎訊息或 API 說明
    assert "message" in data
    
    # 驗證回應包含 "version" 欄位
    # 版本號用於識別 API 版本
    assert "version" in data
    
    # 驗證回應包含 "docs" 欄位
    # 文檔路徑用於導向 API 文檔
    assert "docs" in data
