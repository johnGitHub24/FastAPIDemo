@echo off
echo ====================================
echo FastAPI Demo - 執行測試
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
echo 執行單元測試...
echo ====================================
echo.

pytest -v

pause





















