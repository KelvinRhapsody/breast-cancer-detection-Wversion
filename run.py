"""应用入口：启动 Flask Web 服务。

用法:
    python run.py
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    # 生产部署请使用 gunicorn: gunicorn "run:app"
    app.run(host="0.0.0.0", port=5000, debug=True)
