"""训练脚本：单独训练并保存随机森林模型。

用法:
    python scripts/train.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ml.train import train

if __name__ == "__main__":
    train()
