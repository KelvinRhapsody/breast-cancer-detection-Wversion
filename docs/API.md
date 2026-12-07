# Web 接口说明

## 页面路由

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/` | 首页，渲染特征录入表单 `home.html` |
| POST | `/predict` | 接收 30 项特征，渲染结果页 `result.html` |

## `/predict` 表单字段

表单字段名为 `value1` ~ `value30`，依次对应 30 个细胞核特征：

| 序号 | 字段 | 含义 |
| --- | --- | --- |
| value1 | radius_mean | 半径均值 |
| value2 | texture_mean | 纹理均值 |
| value3 | perimeter_mean | 周长均值 |
| value4 | area_mean | 面积均值 |
| value5 | smoothness_mean | 平滑度均值 |
| value6 | compactness_mean | 紧致度均值 |
| value7 | concavity_mean | 凹度均值 |
| value8 | concave points_mean | 凹点均值 |
| value9 | symmetry_mean | 对称性均值 |
| value10 | fractal_dimension_mean | 分形维数均值 |
| value11~20 | *_se | 对应量的标准误 |
| value21~30 | *_worst | 对应量的最差值 |

## 返回结果

结果页展示：
- `output`：预测类别（Malignant / Benign）
- `accuracy`：该预测的置信度（0~1）
- `time`：推理耗时（秒）

## 错误处理
- 表单缺字段或非法数值 → 返回 400，重新渲染首页。
