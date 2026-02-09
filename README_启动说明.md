# FastAPI Demo - 启动说明

## 问题解决

如果遇到 `'uvicorn.exe' 程式無法執行: 存取被拒` 的错误，请使用以下方式启动：

### 方法 1：使用 Python 模块方式（推荐）

```bash
python -m uvicorn app.main:app --reload
```

### 方法 2：使用简化的启动脚本

直接运行 `start_simple.bat`，它会使用 `python -m uvicorn` 方式启动。

### 方法 3：手动启动

1. 确保已安装所有依赖：
   ```bash
   python -m pip install -r requirements.txt
   ```

2. 使用 Python 模块方式启动：
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## 验证安装

运行以下命令检查依赖是否已正确安装：

```bash
python -c "import fastapi, uvicorn, apscheduler, pydantic; print('所有依赖已安装！')"
```

## 访问服务

启动成功后，可以访问：

- **Swagger API 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc
- **健康检查**: http://localhost:8000/health
- **API 根路径**: http://localhost:8000/

## 执行测试

```bash
python -m pytest -v
```

或使用 `run_tests.bat`（Windows）





















