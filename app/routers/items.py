"""
物品管理路由模組
================

此模組提供物品（Item）的 CRUD（Create, Read, Update, Delete）操作 API 端點。
目前使用記憶體儲存，重啟服務後資料會消失。

端點說明：
- GET /items: 取得所有物品清單
- POST /items: 新增一筆物品
- GET /items/{item_id}: 根據 ID 取得單一物品

資料模型：
- ItemCreate: 用於建立物品的請求模型（不包含 id）
- ItemResponse: 用於回應的物品模型（包含 id）

作者: FastAPI Demo Team
版本: 1.0.0
"""

# ============================================================================
# 標準庫導入
# ============================================================================
from typing import List  # 用於型別提示，表示列表類型

# ============================================================================
# 第三方庫導入
# ============================================================================
from fastapi import APIRouter, HTTPException  # FastAPI 路由器和異常類別
from pydantic import BaseModel                 # Pydantic 基礎模型類別

# ============================================================================
# 本地模組導入
# ============================================================================
from app.models.item_store import ItemStore  # 物品儲存模組
from app.models.item import Item as ItemModel  # 物品資料模型（避免命名衝突）

# ============================================================================
# 路由器實例建立
# ============================================================================
# 建立物品管理的 API 路由器
router = APIRouter()

# ============================================================================
# 資料儲存實例
# ============================================================================
# 建立一個全域的物品儲存實例
# 注意：這是記憶體儲存，服務重啟後資料會消失
# 在生產環境中，應該使用資料庫或其他持久化儲存
item_store = ItemStore()


# ============================================================================
# Pydantic 資料模型定義
# ============================================================================

class ItemCreate(BaseModel):
    """
    物品建立請求模型
    
    用於接收客戶端建立物品的請求資料。
    此模型不包含 id，因為 id 由系統自動生成。
    
    屬性：
        name (str): 物品名稱，必填欄位
        description (str): 物品描述，選填欄位，預設為空字串
    
    範例：
        {
            "name": "筆記型電腦",
            "description": "MacBook Pro 16 吋"
        }
    """
    name: str                    # 物品名稱（必填）
    description: str = ""        # 物品描述（選填，預設為空字串）
    
    class Config:
        """Pydantic 設定類別"""
        json_schema_extra = {
            "example": {
                "name": "範例物品",
                "description": "這是一個範例物品描述"
            }
        }


class ItemResponse(BaseModel):
    """
    物品回應模型
    
    用於回傳給客戶端的物品資料。
    此模型包含完整的物品資訊，包括系統自動生成的 id。
    
    屬性：
        id (int): 物品唯一識別碼，由系統自動生成
        name (str): 物品名稱
        description (str): 物品描述
    
    範例：
        {
            "id": 1,
            "name": "筆記型電腦",
            "description": "MacBook Pro 16 吋"
        }
    """
    id: int                       # 物品唯一識別碼
    name: str                     # 物品名稱
    description: str              # 物品描述


# ============================================================================
# API 端點定義
# ============================================================================

@router.get("", response_model=List[ItemResponse])
async def get_items():
    """
    取得所有物品清單
    
    此端點回傳目前儲存的所有物品。
    如果沒有任何物品，會回傳空陣列 []。
    
    路由：
        GET /items
    
    回應格式：
        回傳物品陣列，每個物品包含 id、name 和 description
    
    Returns:
        List[ItemResponse]: 物品清單，每個元素都是 ItemResponse 物件
    
    範例回應：
        [
            {
                "id": 1,
                "name": "筆記型電腦",
                "description": "MacBook Pro 16 吋"
            },
            {
                "id": 2,
                "name": "滑鼠",
                "description": "無線滑鼠"
            }
        ]
    
    狀態碼：
        200 OK: 成功取得物品清單（即使清單為空）
    
    注意：
        - 此端點不需要任何參數
        - 回傳的資料順序可能與新增順序不同（因為使用字典儲存）
    """
    # 從儲存模組取得所有物品
    # get_all() 方法會回傳所有物品的列表
    return item_store.get_all()


@router.post("", response_model=ItemResponse, status_code=201)
async def create_item(item: ItemCreate):
    """
    新增一筆物品到記憶體中
    
    此端點接收物品資料，建立新的物品並回傳。
    系統會自動為新物品分配一個唯一的 id。
    
    路由：
        POST /items
    
    請求體：
        必須是 JSON 格式，包含以下欄位：
        - name (str): 物品名稱，必填
        - description (str): 物品描述，選填，預設為空字串
    
    請求範例：
        {
            "name": "筆記型電腦",
            "description": "MacBook Pro 16 吋"
        }
    
    Args:
        item (ItemCreate): 物品建立請求資料，由 FastAPI 自動從請求體解析
    
    Returns:
        ItemResponse: 新增的物品資料，包含系統自動生成的 id
    
    範例回應：
        {
            "id": 1,
            "name": "筆記型電腦",
            "description": "MacBook Pro 16 吋"
        }
    
    狀態碼：
        201 Created: 成功建立物品
    
    驗證：
        - name 欄位為必填，不能為空
        - description 欄位為選填，預設為空字串
        - FastAPI 會自動驗證請求資料是否符合 ItemCreate 模型
    
    錯誤處理：
        - 如果請求資料不符合模型要求，FastAPI 會自動回傳 422 Unprocessable Entity
    """
    # 呼叫儲存模組的 add 方法新增物品
    # add 方法會自動分配 id 並回傳完整的 Item 物件
    new_item = item_store.add(item.name, item.description)
    
    # 回傳新增的物品（FastAPI 會自動將 Item 物件轉換為 JSON）
    return new_item


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    """
    根據 ID 取得單一物品
    
    此端點根據提供的物品 ID 回傳對應的物品資料。
    如果物品不存在，會回傳 404 錯誤。
    
    路由：
        GET /items/{item_id}
    
    路徑參數：
        item_id (int): 物品的唯一識別碼
    
    路由範例：
        GET /items/1  - 取得 id 為 1 的物品
        GET /items/5  - 取得 id 為 5 的物品
    
    Args:
        item_id (int): 物品的唯一識別碼，由 URL 路徑提供
    
    Returns:
        ItemResponse: 物品資料，包含 id、name 和 description
    
    範例回應：
        {
            "id": 1,
            "name": "筆記型電腦",
            "description": "MacBook Pro 16 吋"
        }
    
    狀態碼：
        200 OK: 成功取得物品
        404 Not Found: 物品不存在
    
    Raises:
        HTTPException: 當物品不存在時，會拋出 404 錯誤
    
    錯誤處理：
        - 如果 item_id 不是整數，FastAPI 會自動回傳 422 Unprocessable Entity
        - 如果物品不存在，會回傳 404 Not Found 和錯誤訊息
    """
    # 從儲存模組根據 ID 取得物品
    # get 方法如果找不到物品會回傳 None
    item = item_store.get(item_id)
    
    # 檢查物品是否存在
    if item is None:
        # 如果物品不存在，拋出 HTTP 404 錯誤
        # HTTPException 是 FastAPI 提供的異常類別，會自動轉換為 HTTP 回應
        raise HTTPException(
            status_code=404,        # HTTP 狀態碼：404 Not Found
            detail="物品不存在"     # 錯誤訊息
        )
    
    # 如果物品存在，回傳物品資料
    return item
