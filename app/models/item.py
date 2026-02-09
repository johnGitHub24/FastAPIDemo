"""
物品資料模型
============

此模組定義物品（Item）的資料模型。
使用 Pydantic 進行資料驗證和序列化。

模型說明：
- Item: 完整的物品資料模型，包含 id、name 和 description

Pydantic 功能：
1. 自動資料驗證：確保資料類型正確
2. 自動序列化：將 Python 物件轉換為 JSON
3. 自動文檔生成：為 Swagger 文檔提供範例

作者: FastAPI Demo Team
版本: 1.0.0
"""

# ============================================================================
# 第三方庫導入
# ============================================================================
from pydantic import BaseModel


# ============================================================================
# 物品資料模型
# ============================================================================
class Item(BaseModel):
    """
    物品資料模型
    
    此模型定義物品的完整資料結構，包含所有必要的欄位。
    使用 Pydantic BaseModel 可以自動進行資料驗證和序列化。
    
    屬性說明：
        id (int): 物品的唯一識別碼
            - 由系統自動生成
            - 必須為整數
            - 不可為負數
        
        name (str): 物品名稱
            - 必填欄位
            - 必須為字串類型
            - 不能為空字串（除非特別允許）
        
        description (str): 物品描述
            - 選填欄位
            - 預設值為空字串 ""
            - 必須為字串類型
    
    資料驗證：
        Pydantic 會自動驗證：
        - 資料類型是否正確
        - 必填欄位是否存在
        - 資料是否符合模型定義
    
    序列化：
        Pydantic 會自動將此模型轉換為 JSON：
        - Python 物件 → JSON 字串（用於 API 回應）
        - JSON 字串 → Python 物件（用於 API 請求）
    
    範例：
        # 建立物品物件
        item = Item(
            id=1,
            name="筆記型電腦",
            description="MacBook Pro 16 吋"
        )
        
        # 轉換為字典（用於 JSON 序列化）
        item_dict = item.model_dump()
        # 結果: {"id": 1, "name": "筆記型電腦", "description": "MacBook Pro 16 吋"}
        
        # 從字典建立物件
        item = Item.model_validate({"id": 1, "name": "筆記型電腦", "description": "MacBook Pro"})
    """
    id: int                    # 物品唯一識別碼（必填，整數）
    name: str                   # 物品名稱（必填，字串）
    description: str = ""       # 物品描述（選填，字串，預設為空字串）
    
    class Config:
        """
        Pydantic 設定類別
        
        此類別用於設定 Pydantic 的行為。
        可以設定驗證規則、序列化選項、文檔範例等。
        """
        # json_schema_extra: 為 JSON Schema 添加額外資訊
        # 這些資訊會顯示在 Swagger 文檔中作為範例
        json_schema_extra = {
            "example": {
                "id": 1,                        # 範例 ID
                "name": "範例物品",              # 範例名稱
                "description": "這是一個範例物品"  # 範例描述
            }
        }
