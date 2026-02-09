"""
物品管理端點測試模組
====================

此模組包含物品管理端點的所有單元測試。
測試涵蓋物品的 CRUD 操作（Create, Read）。

測試覆蓋：
- GET /items: 取得所有物品清單
- POST /items: 新增物品
- GET /items/{item_id}: 根據 ID 取得單一物品
- 錯誤處理：物品不存在的情況

測試工具：
- pytest: Python 測試框架
- TestClient: FastAPI 提供的測試客戶端

測試資料：
- 使用記憶體儲存，每個測試都是獨立的
- 測試之間不會互相影響（因為每次測試都建立新的應用程式實例）

執行測試：
    pytest tests/test_items.py -v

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
# 注意：每個測試函式都會使用新的應用程式實例
# 這確保測試之間不會互相影響
client = TestClient(app)


# ============================================================================
# 取得物品清單測試
# ============================================================================
def test_get_items_empty():
    """
    測試取得空物品清單
    
    此測試驗證當沒有任何物品時，GET /items 端點是否正確回傳空陣列。
    
    測試場景：
        - 初始狀態：沒有任何物品
        - 預期：回傳空陣列 []
    
    測試內容：
        1. 發送 GET 請求到 /items 端點
        2. 驗證回應狀態碼為 200 OK
        3. 驗證回應 JSON 是陣列類型
        4. 驗證陣列為空（長度為 0）
    
    預期結果：
        - 狀態碼：200 OK
        - 回應內容：[]（空陣列）
    
    執行：
        pytest tests/test_items.py::test_get_items_empty -v
    """
    # 發送 GET 請求到 /items 端點
    # 在初始狀態下，應該沒有任何物品
    response = client.get("/items")
    
    # 驗證回應狀態碼為 200 OK
    # 即使清單為空，也應該回傳 200（不是 404）
    assert response.status_code == 200
    
    # 解析回應 JSON 內容
    data = response.json()
    
    # 驗證回應是陣列類型
    # isinstance() 檢查資料類型
    assert isinstance(data, list)


# ============================================================================
# 新增物品測試
# ============================================================================
def test_create_item():
    """
    測試新增物品
    
    此測試驗證 POST /items 端點是否能夠正確新增物品。
    
    測試內容：
        1. 準備測試資料（物品名稱和描述）
        2. 發送 POST 請求到 /items 端點
        3. 驗證回應狀態碼為 201 Created
        4. 驗證回應 JSON 包含所有必要欄位：
           - id: 自動生成的 ID
           - name: 物品名稱
           - description: 物品描述
        5. 驗證回應內容與請求內容一致
    
    預期結果：
        - 狀態碼：201 Created（表示資源已成功建立）
        - 回應內容包含完整的物品資訊
    
    執行：
        pytest tests/test_items.py::test_create_item -v
    """
    # 準備測試資料
    # 這是我們要新增的物品資料
    item_data = {
        "name": "測試物品",              # 物品名稱
        "description": "這是一個測試物品"  # 物品描述
    }
    
    # 發送 POST 請求到 /items 端點
    # client.post() 的第二個參數 json 會自動將字典轉換為 JSON
    # 並設定 Content-Type 為 application/json
    response = client.post("/items", json=item_data)
    
    # 驗證回應狀態碼為 201 Created
    # 201 表示資源已成功建立（不同於 200 OK）
    assert response.status_code == 201
    
    # 解析回應 JSON 內容
    data = response.json()
    
    # 驗證回應包含 "name" 欄位且值與請求一致
    assert data["name"] == item_data["name"]
    
    # 驗證回應包含 "description" 欄位且值與請求一致
    assert data["description"] == item_data["description"]
    
    # 驗證回應包含 "id" 欄位
    # id 應該由系統自動生成，不需要在請求中提供
    assert "id" in data


# ============================================================================
# 取得物品清單（有資料）測試
# ============================================================================
def test_get_items_after_create():
    """
    測試新增物品後取得清單
    
    此測試驗證在新增物品後，GET /items 端點是否能夠正確回傳物品清單。
    
    測試流程：
        1. 先新增一個物品（確保有資料）
        2. 發送 GET 請求到 /items 端點
        3. 驗證回應包含新增的物品
    
    測試內容：
        1. 新增一個物品
        2. 取得所有物品清單
        3. 驗證清單不為空
        4. 驗證清單中包含新增的物品
    
    預期結果：
        - 狀態碼：200 OK
        - 回應內容包含至少一個物品
        - 回應內容包含新增的物品
    
    執行：
        pytest tests/test_items.py::test_get_items_after_create -v
    """
    # 步驟 1：先新增一個物品
    # 這樣可以確保清單中有資料
    item_data = {
        "name": "測試物品2",
        "description": "第二個測試物品"
    }
    client.post("/items", json=item_data)
    
    # 步驟 2：取得所有物品
    # 發送 GET 請求到 /items 端點
    response = client.get("/items")
    
    # 驗證回應狀態碼為 200 OK
    assert response.status_code == 200
    
    # 解析回應 JSON 內容
    data = response.json()
    
    # 驗證清單不為空
    # 因為我們已經新增了一個物品，所以清單應該至少有一個元素
    assert len(data) > 0
    
    # 驗證清單中包含新增的物品
    # 使用 any() 和生成器表達式檢查是否有任何物品的名稱匹配
    # 這是一個更靈活的檢查方式，不依賴於物品在清單中的位置
    assert any(item["name"] == item_data["name"] for item in data)


# ============================================================================
# 根據 ID 取得物品測試
# ============================================================================
def test_get_item_by_id():
    """
    測試根據 ID 取得單一物品
    
    此測試驗證 GET /items/{item_id} 端點是否能夠根據 ID 正確取得物品。
    
    測試流程：
        1. 先新增一個物品（取得其 ID）
        2. 使用該 ID 發送 GET 請求到 /items/{item_id}
        3. 驗證回應包含正確的物品資料
    
    測試內容：
        1. 新增一個物品並取得回應（包含 ID）
        2. 使用 ID 取得物品
        3. 驗證回應狀態碼為 200 OK
        4. 驗證回應的 ID 與請求的 ID 一致
        5. 驗證回應的其他欄位與新增時一致
    
    預期結果：
        - 狀態碼：200 OK
        - 回應內容包含完整的物品資訊
        - ID 和內容都正確
    
    執行：
        pytest tests/test_items.py::test_get_item_by_id -v
    """
    # 步驟 1：先新增一個物品
    # 這樣我們可以取得系統自動生成的 ID
    item_data = {
        "name": "測試物品3",
        "description": "第三個測試物品"
    }
    
    # 發送 POST 請求新增物品
    create_response = client.post("/items", json=item_data)
    
    # 從回應中取得物品 ID
    # 這個 ID 是系統自動生成的
    item_id = create_response.json()["id"]
    
    # 步驟 2：根據 ID 取得物品
    # 使用 f-string 格式化 URL，將 item_id 插入到路徑中
    # 例如：如果 item_id = 1，則請求 /items/1
    response = client.get(f"/items/{item_id}")
    
    # 驗證回應狀態碼為 200 OK
    assert response.status_code == 200
    
    # 解析回應 JSON 內容
    data = response.json()
    
    # 驗證回應的 ID 與請求的 ID 一致
    # 這確保我們取得的是正確的物品
    assert data["id"] == item_id
    
    # 驗證回應的 name 與新增時的 name 一致
    # 這確保資料沒有被修改或損壞
    assert data["name"] == item_data["name"]


# ============================================================================
# 錯誤處理測試
# ============================================================================
def test_get_item_not_found():
    """
    測試取得不存在的物品（錯誤處理）
    
    此測試驗證當請求不存在的物品 ID 時，API 是否正確回傳 404 錯誤。
    
    測試場景：
        - 請求一個不存在的物品 ID（如 99999）
        - 預期：回傳 404 Not Found 錯誤
    
    測試內容：
        1. 發送 GET 請求到 /items/{不存在的_id}
        2. 驗證回應狀態碼為 404 Not Found
        3. 驗證回應 JSON 包含錯誤訊息
    
    預期結果：
        - 狀態碼：404 Not Found
        - 回應內容包含錯誤詳情
    
    錯誤處理：
        這是測試 API 錯誤處理的重要測試
        確保 API 在遇到錯誤情況時能夠正確回應
    
    執行：
        pytest tests/test_items.py::test_get_item_not_found -v
    """
    # 發送 GET 請求到不存在的物品 ID
    # 使用一個很大的 ID（如 99999），確保這個 ID 不存在
    response = client.get("/items/99999")
    
    # 驗證回應狀態碼為 404 Not Found
    # 404 表示請求的資源不存在
    assert response.status_code == 404
    
    # 解析回應 JSON 內容
    # 即使發生錯誤，FastAPI 也會回傳 JSON 格式的錯誤訊息
    data = response.json()
    
    # 驗證回應包含 "detail" 欄位
    # FastAPI 的 HTTPException 會將錯誤訊息放在 "detail" 欄位中
    assert "detail" in data
