"""训练层：训练随机森林并持久化（含标准化）。"""
from __future__ import annotations

import os

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .config import MODEL_PATH, N_ESTIMATORS, RANDOM_STATE
from .data import load_dataset, split_dataset


def build_pipeline() -> Pipeline:
    """构建 标准化 + 随机森林 的完整管道。"""
    return Pipeline([
        ("scaler", StandardScaler()),
        ("clf", RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=RANDOM_STATE)),
    ])


def train(save: bool = True):
    """训练模型，返回 (pipeline, 测试集准确率)。"""
    X, y = load_dataset()
    X_train, X_test, y_train, y_test = split_dataset(X, y)

    model = build_pipeline()
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"[训练] 测试集准确率: {acc:.4f}")

    if save:
        os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
        joblib.dump(model, MODEL_PATH)
        print(f"[训练] 模型已保存至: {MODEL_PATH}")
    return model, acc


if __name__ == "__main__":
    train()
