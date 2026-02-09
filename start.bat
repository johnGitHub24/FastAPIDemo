@echo off
echo ====================================
echo FastAPI Demo - 快速啟動
echo ====================================
echo.

REM 檢查是否已安裝依賴
if not exist "venv\" (
    echo 正在建立虛擬環境...
    python -m venv venv
    echo.
)

echo 啟動虛擬環境...
call venv\Scripts\activate.bat

echo 安裝依賴套件...
pip install -r requirements.txt

echo.
echo ====================================
echo 啟動 FastAPI 服務...
echo ====================================
echo.
echo API 文檔: http://localhost:8000/docs
echo ReDoc 文檔: http://localhost:8000/redoc
echo.
echo 按 Ctrl+C 停止服務
echo.

python -m uvicorn app.main:app --reload

