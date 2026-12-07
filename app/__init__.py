"""应用包：Flask 应用工厂。"""
from __future__ import annotations

import os

from flask import Flask

from app.ml.predict import Predictor


def create_app() -> Flask:
    """创建并配置 Flask 应用。"""
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.url_map.strict_slashes = False
    app.config["JSON_AS_ASCII"] = False

    # 全局模型推理器（懒加载，避免重复训练）
    predictor = Predictor()

    from app.routes import bp
    app.register_blueprint(bp)

    # 向模板注入共享对象
    app.extensions["predictor"] = predictor
    return app


__all__ = ["create_app"]
