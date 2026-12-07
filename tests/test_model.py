"""单元测试：验证数据加载与模型训练/推理链路。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ml.data import load_dataset, split_dataset
from app.ml.train import build_pipeline


def test_data_shape():
    import numpy as np
    X, y = load_dataset()
    assert X.shape[1] == 30, X.shape
    assert set(np.unique(y)) <= {0, 1}


def test_pipeline_fit_predict():
    X, y = load_dataset()
    X_train, X_test, y_train, y_test = split_dataset(X, y)
    model = build_pipeline()
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    assert len(preds) == len(y_test)


if __name__ == "__main__":
    test_data_shape()
    test_pipeline_fit_predict()
    print("所有测试通过 ✔")
