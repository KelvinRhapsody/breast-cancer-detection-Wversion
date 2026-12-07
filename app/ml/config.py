"""全局配置与常量。"""
from __future__ import annotations

import os

# ---- 路径 ----
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(BASE_DIR, "data", "Breast Cancer Data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.joblib")

# ---- 数据列 ----
LABEL_COL = "diagnosis"          # M = 恶性, B = 良性
FEATURE_START_COL = 2            # 第 0 列 id，第 1 列 diagnosis
FEATURE_END_COL = 32             # 第 2~31 列为 30 个数值特征

# ---- 训练超参数 ----
N_ESTIMATORS = 100
TEST_SIZE = 0.2
RANDOM_STATE = 42

# ---- 标签映射 ----
LABEL_MAP = {"M": "Malignant", "B": "Benign"}
