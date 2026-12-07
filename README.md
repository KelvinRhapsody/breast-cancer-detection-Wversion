<div align="center">

# 🩺 Breast Cancer Detection

**基于随机森林的乳腺肿瘤良恶性智能判别系统 · Flask 全栈 ML 工程**

使用威斯康星乳腺癌诊断数据集，通过 **随机森林 + 标准化管道** 对肿瘤的 30 维病理特征建模，
判别其为 **恶性 (Malignant)** 或 **良性 (Benign)**，并以 Flask Web 应用提供交互式预测界面。

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?logo=scikitlearn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

## 📖 目录

- [项目简介](#-项目简介)
- [核心特性](#-核心特性)
- [项目结构](#-项目结构)
- [快速开始](#-快速开始)
- [模型说明](#-模型说明)
- [数据集](#-数据集)
- [Web 界面](#-web-界面)
- [工程化设计](#-工程化设计)
- [文档导航](#-文档导航)
- [License](#-license)

---

## 🎯 项目简介

乳腺癌是女性最常见的恶性肿瘤之一，**早期发现可显著提升治愈率**。传统筛查易出现假阳性，导致不必要的侵入性活检。
本项目利用机器学习对细胞核的形态学特征进行建模，辅助医生快速判断肿瘤性质，减少不必要的创伤性检查。

> **输入** 30 维细胞核特征（半径/纹理/周长/面积/平滑度/凹度等）→ **输出** 恶性 / 良性 及置信度

---

## ✨ 核心特性

| 能力 | 说明 |
| --- | --- |
| 🌲 **随机森林建模** | 100 棵决策树集成，抗过拟合、鲁棒性强，测试集准确率约 **95%+** |
| 🔧 **标准化管道** | `StandardScaler + RandomForest` 组合为 sklearn `Pipeline`，避免数据泄漏 |
| 🧱 **应用工厂模式** | `create_app()` 工厂 + Blueprint 路由，结构清晰、便于测试与扩展 |
| 💾 **模型持久化** | 训练产物 `joblib` 落盘，推理时懒加载，缺失时自动训练兜底 |
| 🌐 **交互式 Web** | Bootstrap 表单 + 结果页展示预测类别、置信度与耗时 |
| 🧪 **单元测试** | 数据形状与训练/推理链路测试 |

---

## 🗂 项目结构

```text
breast-cancer-detection/
├── app/                        # 应用源码
│   ├── __init__.py             # 应用工厂 create_app()
│   ├── routes.py               # Flask 路由（Web 层）
│   └── ml/                     # 机器学习子包
│       ├── config.py           # 全局配置与常量
│       ├── data.py             # 数据加载与划分
│       ├── train.py            # 训练管道
│       └── predict.py          # 推理封装
├── data/
│   └── Breast Cancer Data.csv  # 威斯康星乳腺癌数据集
├── models/                     # 模型产物（joblib，gitignore）
├── templates/                  # Jinja2 页面模板
├── static/                     # 静态资源（css / js / images）
├── scripts/
│   └── train.py                # 独立训练脚本
├── tests/
│   └── test_model.py           # 单元测试
├── docs/                       # 详细文档
├── run.py                      # 🚀 应用入口
├── requirements.txt
└── README.md
```

---

## 🚀 快速开始

### 1. 环境准备

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 训练模型（可选，首次运行会自动训练）

```bash
python scripts/train.py
```

### 3. 启动 Web 服务

```bash
python run.py
```

浏览器访问 `http://127.0.0.1:5000`，填写 30 项特征即可获得预测结果。

### 4. 运行测试

```bash
python tests/test_model.py
```

---

## 🧠 模型说明

- **算法**：随机森林分类器（`n_estimators=100`）
- **预处理**：`StandardScaler` 标准化（封装在 Pipeline 内，训练/推理一致）
- **划分**：分层抽样，`test_size=0.2`，`random_state=42`
- **标签**：`M → Malignant (1)`，`B → Benign (0)`
- **评估**：测试集准确率约 **95%+**（见训练日志）

详见 [`docs/MODEL.md`](docs/MODEL.md)。

---

## 📊 数据集

- **名称**：Wisconsin Breast Cancer Diagnostic Dataset
- **规模**：569 条样本（357 良性 / 212 恶性），30 个数值特征
- **特征**：细胞核的半径、纹理、周长、面积、平滑度、紧致度、凹度、对称性等（均值 / 标准误 / 最差值）
- **标签**：`diagnosis` 列，`M` = 恶性，`B` = 良性

详见 [`docs/DATA.md`](docs/DATA.md)。

---

## 🌐 Web 界面

| 首页（特征录入） | 预测结果 |
| :---: | :---: |
| ![home](static/images/homepage1.png) | ![predict](static/images/predict.png) |

---

## 🏗 工程化设计

- **分层架构**：Web 层（`routes`）↔ 业务/ML 层（`app.ml`）解耦。
- **配置集中**：路径、列索引、超参、标签映射统一在 `config.py`。
- **可复现**：固定随机种子、分层划分、管道式预处理。
- **可部署**：`run.py` 入口，生产可用 `gunicorn "run:app"`。

---

## 📚 文档导航

| 文档 | 内容 |
| --- | --- |
| [`docs/DATA.md`](docs/DATA.md) | 数据集字段与来源说明 |
| [`docs/MODEL.md`](docs/MODEL.md) | 模型选型、训练与评估细节 |
| [`docs/API.md`](docs/API.md) | Web 路由与表单字段说明 |

---

## 📄 License

本项目基于 [MIT License](LICENSE) 开源。原始版本由开源社区贡献，本项目在其基础上完成工程化重构。

<div align="center">

**⭐ 如果这个项目对你有帮助，欢迎 Star！**

</div>
