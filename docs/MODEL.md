# 模型说明

## 1. 选型
- **随机森林（Random Forest）**：集成 100 棵决策树。对高维、特征相关的表格数据鲁棒，
  能自动处理特征交互、对异常值不敏感，且不易过拟合，非常适合本数据集（569×30）。

## 2. 预处理
- 使用 `StandardScaler` 做特征标准化（零均值、单位方差）。
- 关键：将 `StandardScaler` 与分类器封装进 sklearn `Pipeline`，
  保证 **训练与推理使用完全一致的缩放参数**，避免数据泄漏与线上/线下不一致。

## 3. 训练流程

```text
load_dataset()
  → split_dataset(stratify=y, test_size=0.2, random_state=42)
  → Pipeline(StandardScaler → RandomForest(n_estimators=100))
  → fit()
  → joblib.dump(model, models/random_forest.joblib)
```

## 4. 评估
- 指标：测试集 **准确率 (Accuracy)**
- 参考结果：约 **95%+**
- 采用分层划分，保证训练/测试集良恶性比例一致

## 5. 推理
- `Predictor` 懒加载模型；若模型文件缺失则自动触发训练并保存。
- 输出：预测类别（Malignant / Benign）、置信度（`predict_proba` 对应概率）、推理耗时（ms）。

## 6. 可复现性
- 固定 `random_state=42`，`train_test_split` 分层抽样
- 超参与列索引集中于 `app/ml/config.py`

## 7. 后续优化方向
- 交叉验证 + 网格搜索调优超参（`n_estimators`、`max_depth`、`min_samples_leaf`）
- 特征重要性分析与特征筛选
- 引入逻辑回归 / SVM / XGBoost 做模型对比
- 增加 ROC-AUC、混淆矩阵、召回率（医疗场景更关注恶性召回）
