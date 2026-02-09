@echo off
echo ====================================
echo FastAPI Demo - 快速啟動（簡易版）
echo ====================================
echo.

echo 啟動 FastAPI 服務...
echo.
echo API 文檔: http://localhost:8000/docs
echo ReDoc 文檔: http://localhost:8000/redoc
echo.
echo 按 Ctrl+C 停止服務
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000





















