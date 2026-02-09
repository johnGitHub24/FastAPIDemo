"""
物品儲存模組
============

此模組提供物品的儲存和管理功能。
目前使用記憶體（字典）儲存，服務重啟後資料會消失。

類別說明：
- ItemStore: 物品儲存類別，提供 CRUD 操作

儲存機制：
- 使用 Python 字典（Dict）在記憶體中儲存物品
- 使用自動遞增的整數作為物品 ID
- 不支援持久化，服務重啟後資料會消失

未來擴展：
- 可以替換為資料庫儲存（如 SQLite、PostgreSQL）
- 可以添加檔案儲存功能
- 可以添加 Redis 快取

作者: FastAPI Demo Team
版本: 1.0.0
"""

# ============================================================================
# 標準庫導入
# ============================================================================
from typing import List, Optional, Dict  # 型別提示工具

# ============================================================================
# 本地模組導入
# ============================================================================
from app.models.item import Item  # 物品資料模型


# ============================================================================
# 物品儲存類別
# ============================================================================
class ItemStore:
    """
    物品儲存類別
    
    此類別負責管理物品的儲存和操作。
    使用記憶體字典儲存物品資料，提供基本的 CRUD 操作。
    
    儲存結構：
        使用字典儲存，鍵為物品 ID（int），值為 Item 物件
        例如：{1: Item(id=1, name="..."), 2: Item(id=2, name="...")}
    
    ID 生成機制：
        - 使用 _next_id 變數追蹤下一個可用的 ID
        - 每次新增物品時，使用當前 _next_id 作為 ID，然後遞增
        - 確保每個物品都有唯一的 ID
    
    執行緒安全：
        注意：此實作不支援多執行緒安全
        如果多個執行緒同時操作，可能會導致資料不一致
        在生產環境中應使用執行緒安全的儲存機制
    
    範例使用：
        # 建立儲存實例
        store = ItemStore()
        
        # 新增物品
        item = store.add("筆記型電腦", "MacBook Pro")
        # item.id 會自動設定為 1
        
        # 取得物品
        item = store.get(1)
        
        # 取得所有物品
        items = store.get_all()
        
        # 刪除物品
        success = store.delete(1)
    """
    
    def __init__(self):
        """
        初始化物品儲存空間
        
        建立空的字典用於儲存物品，並初始化 ID 計數器。
        每次建立新的 ItemStore 實例時，都會從 ID 1 開始。
        """
        # 使用字典儲存物品，鍵為 ID（int），值為 Item 物件
        # 型別提示：Dict[int, Item] 表示鍵為整數，值為 Item 物件
        self._items: Dict[int, Item] = {}
        
        # 下一個可用的物品 ID
        # 從 1 開始，每次新增物品後會自動遞增
        self._next_id = 1
    
    def add(self, name: str, description: str = "") -> Item:
        """
        新增物品
        
        建立一個新的物品並儲存到記憶體中。
        系統會自動為新物品分配一個唯一的 ID。
        
        執行流程：
        1. 使用當前 _next_id 作為新物品的 ID
        2. 建立 Item 物件
        3. 將物品儲存到字典中
        4. 遞增 _next_id 為下一個物品準備
        5. 回傳新建立的物品物件
        
        Args:
            name (str): 物品名稱，必填
                不能為空字串（雖然此處沒有強制檢查，但建議在業務邏輯層檢查）
            
            description (str): 物品描述，選填
                預設值為空字串 ""
                可以包含任意文字描述
        
        Returns:
            Item: 新建立的物品物件，包含自動分配的 ID
        
        範例：
            store = ItemStore()
            item = store.add("筆記型電腦", "MacBook Pro 16 吋")
            # item.id = 1
            # item.name = "筆記型電腦"
            # item.description = "MacBook Pro 16 吋"
        
        注意：
            - ID 是自動生成的，不需要手動指定
            - 每次新增物品，ID 都會自動遞增
            - 即使刪除物品，ID 也不會重複使用（避免 ID 衝突）
        """
        # 建立新的 Item 物件
        # 使用當前 _next_id 作為 ID
        item = Item(
            id=self._next_id,      # 使用當前可用的 ID
            name=name,             # 物品名稱
            description=description # 物品描述
        )
        
        # 將物品儲存到字典中
        # 使用 ID 作為鍵，Item 物件作為值
        self._items[self._next_id] = item
        
        # 遞增 ID 計數器，為下一個物品準備
        # 這樣可以確保每個物品都有唯一的 ID
        self._next_id += 1
        
        # 回傳新建立的物品物件
        return item
    
    def get(self, item_id: int) -> Optional[Item]:
        """
        根據 ID 取得物品
        
        從儲存中查找指定 ID 的物品。
        如果物品不存在，回傳 None。
        
        Args:
            item_id (int): 要查找的物品 ID
                必須為整數
                如果物品不存在，會回傳 None
        
        Returns:
            Optional[Item]: 
                - 如果物品存在，回傳 Item 物件
                - 如果物品不存在，回傳 None
        
        範例：
            store = ItemStore()
            store.add("筆記型電腦", "MacBook Pro")
            
            # 取得存在的物品
            item = store.get(1)
            # item 是 Item 物件
            
            # 取得不存在的物品
            item = store.get(999)
            # item 是 None
        
        注意：
            - 使用字典的 get 方法，如果鍵不存在會回傳 None（不會拋出異常）
            - 呼叫端需要檢查回傳值是否為 None
        """
        # 使用字典的 get 方法查找物品
        # 如果 item_id 不存在，會回傳 None（不會拋出 KeyError）
        return self._items.get(item_id)
    
    def get_all(self) -> List[Item]:
        """
        取得所有物品
        
        回傳目前儲存的所有物品的清單。
        如果沒有任何物品，會回傳空清單 []。
        
        Returns:
            List[Item]: 所有物品的清單
                每個元素都是 Item 物件
                如果沒有物品，回傳空清單 []
        
        範例：
            store = ItemStore()
            store.add("物品1", "描述1")
            store.add("物品2", "描述2")
            
            items = store.get_all()
            # items = [Item(id=1, ...), Item(id=2, ...)]
        
        注意：
            - 回傳的是物品的列表，不是字典
            - 順序可能與新增順序不同（因為字典在 Python 3.7+ 保持插入順序，但不保證）
            - 如果需要特定順序，可以對列表進行排序
        """
        # 使用 list() 將字典的所有值轉換為列表
        # dict.values() 回傳字典中所有值的視圖
        # list() 將其轉換為列表
        return list(self._items.values())
    
    def delete(self, item_id: int) -> bool:
        """
        刪除物品
        
        從儲存中刪除指定 ID 的物品。
        如果物品不存在，不會拋出異常，而是回傳 False。
        
        Args:
            item_id (int): 要刪除的物品 ID
                必須為整數
        
        Returns:
            bool: 刪除結果
                - True: 成功刪除物品
                - False: 物品不存在，無法刪除
        
        範例：
            store = ItemStore()
            store.add("物品1", "描述1")
            
            # 刪除存在的物品
            success = store.delete(1)
            # success = True
            
            # 刪除不存在的物品
            success = store.delete(999)
            # success = False
        
        注意：
            - 刪除後，物品的 ID 不會被重複使用
            - 這可以避免 ID 衝突，但會導致 ID 不連續
            - 如果需要在刪除後重用 ID，需要實作更複雜的邏輯
        """
        # 檢查物品是否存在
        if item_id in self._items:
            # 如果存在，使用 del 關鍵字刪除
            # del 會從字典中移除指定的鍵值對
            del self._items[item_id]
            return True  # 刪除成功
        
        # 如果不存在，回傳 False
        return False
