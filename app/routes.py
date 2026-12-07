"""Flask 路由层。"""
from __future__ import annotations

from flask import Blueprint, current_app, render_template, request

bp = Blueprint("main", __name__)

# 30 个特征字段名，与 home.html 表单 value1..value30 对应
FEATURES = [
    "radius_mean", "texture_mean", "perimeter_mean", "area_mean", "smoothness_mean",
    "compactness_mean", "concavity_mean", "concave points_mean", "symmetry_mean",
    "fractal_dimension_mean", "radius_se", "texture_se", "perimeter_se", "area_se",
    "smoothness_se", "compactness_se", "concavity_se", "concave points_se",
    "symmetry_se", "fractal_dimension_se", "radius_worst", "texture_worst",
    "perimeter_worst", "area_worst", "smoothness_worst", "compactness_worst",
    "concavity_worst", "concave points_worst", "symmetry_worst", "fractal_dimension_worst",
]


@bp.route("/")
def index():
    return render_template("home.html")


@bp.route("/predict", methods=["POST"])
def predict():
    """接收 30 维肿瘤特征，返回良/恶性预测结果。"""
    predictor = current_app.extensions["predictor"]
    try:
        data = [float(request.form[f"value{i}"]) for i in range(1, 31)]
    except (KeyError, ValueError):
        return render_template("home.html"), 400

    result = predictor.predict(data)
    return render_template(
        "result.html",
        output=result["label"],
        accuracy=result["confidence"],
        time=round(result["elapsed_ms"], 4),
    )
