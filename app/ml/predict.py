"""推理层：加载模型、对单个样本预测并给出置信度。"""
from __future__ import annotations

import os
import time

import joblib
import numpy as np

from .config import LABEL_MAP, MODEL_PATH


class Predictor:
    """封装模型加载与预测的推理器（懒加载 + 自动训练兜底）。"""

    def __init__(self, model_path: str = MODEL_PATH):
        self.model_path = model_path
        self.model = None

    def _ensure_model(self):
        if self.model is not None:
            return
        if os.path.exists(self.model_path):
            self.model = joblib.load(self.model_path)
        else:
            # 首次运行：自动训练并保存
            from .train import train
            print("[推理] 未找到模型，自动训练中 ...")
            self.model, _ = train(save=True)

    def predict(self, features) -> dict:
        """对 30 维特征进行预测。"""
        self._ensure_model()
        x = np.asarray(features, dtype=float).reshape(1, -1)

        start = time.time()
        pred = int(self.model.predict(x)[0])
        proba = self.model.predict_proba(x)[0]
        elapsed_ms = (time.time() - start) * 1000

        label = LABEL_MAP["M" if pred == 1 else "B"]
        confidence = float(proba[pred])
        return {"label": label, "confidence": confidence, "elapsed_ms": elapsed_ms}
