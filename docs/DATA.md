# 数据集说明

## 来源
Wisconsin Breast Cancer Diagnostic Dataset（威斯康星乳腺癌诊断数据集），
机器学习领域经典的二分类基准数据集。

## 规模
- 样本数：569
- 良性 (Benign, B)：357
- 恶性 (Malignant, M)：212
- 特征数：30（均为连续数值）

## 字段结构

| 列 | 含义 |
| --- | --- |
| `id` | 样本编号（不参与建模） |
| `diagnosis` | 标签：`M` = 恶性，`B` = 良性 |
| 其余 30 列 | 细胞核特征，分为三组 × 10 项 |

30 个特征由以下 10 个基础量的 **均值(mean) / 标准误(se) / 最差值(worst)** 组成：

`radius`（半径）、`texture`（纹理）、`perimeter`（周长）、`area`（面积）、
`smoothness`（平滑度）、`compactness`（紧致度）、`concavity`（凹度）、
`concave points`（凹点）、`symmetry`（对称性）、`fractal_dimension`（分形维数）

## 读取方式

```python
from app.ml.data import load_dataset
X, y = load_dataset()      # X: (569, 30)，y: 0/1
```

- 特征取第 2~31 列（`FEATURE_START_COL=2`, `FEATURE_END_COL=32`）
- 标签 `M→1`（恶性）、`B→0`（良性）

## 版权
原始数据来源于 UCI Machine Learning Repository，公开学术数据集，仅用于学习研究。
