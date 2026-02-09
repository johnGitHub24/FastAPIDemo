"""
FastAPI 主應用程式
================

此模組是整個 FastAPI 應用程式的入口點，負責：
1. 初始化 FastAPI 應用程式實例
2. 設定中介軟體（CORS）
3. 註冊所有路由模組
4. 管理應用程式生命週期（啟動/關閉背景排程器）

作者: FastAPI Demo Team
版本: 1.0.0
"""

# ============================================================================
# 標準庫導入
# ============================================================================
import logging
from contextlib import asynccontextmanager

# ============================================================================
# 日誌設定（必須在導入其他模組之前完成）
# ============================================================================
# 設定日誌格式和級別
# format 參數說明：
#   %(asctime)s  - 時間戳記
#   %(name)s     - 日誌記錄器名稱
#   %(levelname)s - 日誌級別（INFO, WARNING, ERROR 等）
#   %(message)s  - 日誌訊息
#   datefmt      - 時間格式
logging.basicConfig(
    level=logging.INFO,  # 設定日誌級別為 INFO（會記錄 INFO、WARNING、ERROR）
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',  # 設定時間格式
    force=True  # 強制重新配置（避免重複配置問題）
)
logger = logging.getLogger(__name__)  # 取得當前模組的日誌記錄器

# 確保 scheduler 模組的 logger 也能正確顯示
# 設定 scheduler 相關模組的日誌級別
scheduler_logger = logging.getLogger('app.scheduler')
scheduler_logger.setLevel(logging.INFO)

# ============================================================================
# 第三方庫導入
# ============================================================================
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ============================================================================
# 本地模組導入
# ============================================================================
from app.routers import health, items  # 導入路由模組
from app.scheduler import scheduler    # 導入背景排程器（此時 logger 已配置完成）


# ============================================================================
# 應用程式生命週期管理
# ============================================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    應用程式生命週期管理函式
    
    此函式使用 FastAPI 的 lifespan 功能，在應用程式啟動和關閉時執行特定操作。
    使用 @asynccontextmanager 裝飾器使其成為異步上下文管理器。
    
    執行流程：
    1. 應用程式啟動時：啟動背景排程器
    2. yield 之前：執行啟動邏輯
    3. yield 之後：執行關閉邏輯（當應用程式關閉時）
    
    Args:
        app: FastAPI 應用程式實例
    
    Yields:
        None: 在 yield 處暫停，等待應用程式關閉
    """
    # ========================================================================
    # 啟動階段：應用程式啟動時執行
    # ========================================================================
    logger.info("啟動應用程式...")
    
    # 啟動 APScheduler 背景排程器
    # 這會開始執行所有已註冊的定時任務
    scheduler.start()
    logger.info("背景排程器已啟動")
    
    # yield 關鍵字：在此處暫停，讓應用程式正常運行
    # 當應用程式關閉時，會繼續執行 yield 之後的程式碼
    yield
    
    # ========================================================================
    # 關閉階段：應用程式關閉時執行
    # ========================================================================
    logger.info("關閉應用程式...")
    
    # 優雅地關閉背景排程器
    # shutdown() 會等待當前執行的任務完成後才關閉
    scheduler.shutdown()
    logger.info("背景排程器已停止")


# ============================================================================
# FastAPI 應用程式實例建立
# ============================================================================
# 建立 FastAPI 應用程式實例
# 參數說明：
#   title: API 標題，會顯示在 Swagger 文檔中
#   description: API 描述，會顯示在 Swagger 文檔中
#   version: API 版本號
#   lifespan: 生命週期管理函式，用於處理啟動和關閉邏輯
app = FastAPI(
    title="FastAPI Demo",
    description="快速上手與入門學習專案",
    version="1.0.0",
    lifespan=lifespan  # 註冊生命週期管理函式
)

# ============================================================================
# 中介軟體設定
# ============================================================================
# 設定 CORS (Cross-Origin Resource Sharing) 中介軟體
# CORS 允許瀏覽器從不同來源（域名、端口、協議）訪問此 API
# 
# 參數說明：
#   allow_origins: 允許的來源列表，["*"] 表示允許所有來源（開發環境使用）
#   allow_credentials: 是否允許發送認證資訊（如 cookies）
#   allow_methods: 允許的 HTTP 方法，["*"] 表示允許所有方法
#   allow_headers: 允許的請求標頭，["*"] 表示允許所有標頭
#
# 注意：生產環境應設定具體的 allow_origins，而不是使用 "*"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           # 允許所有來源（開發用）
    allow_credentials=True,        # 允許認證資訊
    allow_methods=["*"],           # 允許所有 HTTP 方法（GET, POST, PUT, DELETE 等）
    allow_headers=["*"],           # 允許所有請求標頭
)

# ============================================================================
# 路由註冊
# ============================================================================
# 將路由模組註冊到主應用程式
# 
# include_router 參數說明：
#   第一個參數: 要註冊的路由器物件
#   tags: 標籤，用於在 Swagger 文檔中分組 API 端點
#   prefix: URL 前綴（可選），會自動加在所有路由前面

# 註冊健康檢查路由
# 路由會掛載在根路徑下，即 /health
app.include_router(health.router, tags=["Health"])

# 註冊物品管理路由
# 路由會掛載在 /items 路徑下，即 /items, /items/{id} 等
app.include_router(items.router, prefix="/items", tags=["Items"])


# ============================================================================
# 根路徑端點
# ============================================================================
@app.get("/")
async def root():
    """
    根路徑端點
    
    當訪問 API 根路徑時，回傳 API 的基本資訊和可用端點。
    這是一個簡單的歡迎頁面，幫助使用者了解 API 的基本資訊。
    
    Returns:
        dict: 包含以下鍵值的字典：
            - message: 歡迎訊息
            - version: API 版本號
            - docs: Swagger 文檔路徑
            - health: 健康檢查端點路徑
            - items: 物品管理端點路徑
    
    範例回應：
        {
            "message": "歡迎使用 FastAPI Demo",
            "version": "1.0.0",
            "docs": "/docs",
            "health": "/health",
            "items": "/items"
        }
    """
    return {
        "message": "歡迎使用 FastAPI Demo",
        "version": "1.0.0",
        "docs": "/docs",        # Swagger UI 文檔路徑
        "health": "/health",    # 健康檢查端點路徑
        "items": "/items"       # 物品管理端點路徑
    }
