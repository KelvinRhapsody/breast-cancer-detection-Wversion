"""数据层：读取与划分威斯康星乳腺癌数据集。"""
from __future__ import annotations

import pandas as pd
from sklearn.model_selection import train_test_split

from .config import (
    DATA_PATH, FEATURE_END_COL, FEATURE_START_COL, LABEL_COL, RANDOM_STATE, TEST_SIZE,
)


def load_dataset(path: str = DATA_PATH):
    """读取 CSV，返回特征矩阵 X 与标签 y（0=Benign, 1=Malignant）。"""
    df = pd.read_csv(path)
    X = df.iloc[:, FEATURE_START_COL:FEATURE_END_COL].values
    y_raw = df[LABEL_COL].values
    # M -> 1 (恶性), B -> 0 (良性)
    y = (y_raw == "M").astype(int)
    return X, y


def split_dataset(X, y, test_size: float = TEST_SIZE, seed: int = RANDOM_STATE):
    """划分训练集 / 测试集。"""
    return train_test_split(X, y, test_size=test_size, random_state=seed, stratify=y)
