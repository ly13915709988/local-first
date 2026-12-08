[English](README.md) | [中文](README.zh.md)

# localfirst-privacy

> **用云端模型，但原文永不出本机。**
> localfirst-privacy 是本地特征提取 + 云端推理 + 本地还原：敏感数据不出本机，云端只收到数学特征。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/ly13915709988/localfirst-privacy/actions/workflows/ci.yml/badge.svg)](https://github.com/ly13915709988/localfirst-privacy/actions)

---

## 为什么需要它

你要用 GPT-4o / Claude 做化学工程分析、代码审查、商业决策，但数据包含物质名、工艺参数、内部 API，不能直接发给云端。

现有脱敏工具（PasteGuard / Maskit）只做 PII 正则，且假装脱敏无副作用。privy 分片+加噪仍让部分原文出本机。

**localfirst-privacy 不同：特征本地提取，云端只收特征，原文不出本机。**

---

## 三者分工（judgeguard / privy / localfirst-privacy）

| 项目 | 定位 | 一句话 |
|---|---|---|
| **judgeguard** | LLM-as-a-Judge 监理 | 给 judge 做可信度体检 |
| **privy** | 单云端隐私分片代理 | 分片+加噪+诱饵，提高拼凑成本 |
| **localfirst-privacy** | 本地特征提取 | 云端根本拿不到原文 |

可组合使用；localfirst-privacy 保证最强（云端拿不到原文），privy 保证弱一些（提高拼凑成本）。

---

## 安装与测试

```bash
git clone https://github.com/ly13915709988/localfirst-privacy.git
cd localfirst-privacy
pip install localfirst-privacy
python -m pip install -e .
python -m unittest discover -s tests
```

## 它怎么处理

```
原始数据（本地）: 物质=丙烯酸甲酯, 温度=180, 压力=2.5
   ↓ local_extractor 本地特征提取
特征: numeric_℃=200, numeric_MPa=2.5, entity_category=acid/ester/aromatic
   ↓ feature_proxy 只发特征给云端
云端: 基于特征进行分析
   ↓ result_aggregator 本地还原
最终结果: 分析结论（原文未出本机）
```

**为什么彻底**：云端永远拿不到原文，只拿数学特征。原文在本地内存中，进程结束即销毁。

---

## 30 秒上手

```python
from localfirst import LocalExtractor, FeatureProxy, ResultAggregator

raw = "物质=丙烯酸甲酯, 温度=180, 压力=2.5"

# 1. 本地提取特征（原文不出本机）
extractor = LocalExtractor()
local = extractor.extract(raw)

# 2. 只发特征给云端
proxy = FeatureProxy()
cloud = proxy.send(local)

# 3. 本地还原
agg = ResultAggregator()
result = agg.aggregate(cloud, local)
print(result)
```

---

## 与 privy / judgeguard 的关系

- **judgeguard**：给 LLM-as-a-Judge 打分的评委监理
- **privy**：单云端隐私分片代理（提高拼凑成本）
- **localfirst-privacy**：本地特征提取 + 云端推理（云端根本拿不到原文）

三个项目同一个团队，可组合使用。

---

## 诚实声明

- **非密码学保证**：本地小模型提取特征，存在信息损失
- **精度 trade-off**：本地提取越粗，云端推理越不准
- **关键决策请用原始数据复核**

---

## CI

```bash
python -m unittest discover -s tests
```

---

## 企业版

需要私有化部署、自定义特征模板、审计日志、SSO？
📧 enterprise@localfirst-privacy.dev

---

## 赞助

如果 localfirst-privacy 帮你保护了数据隐私，请考虑赞助：

| 档位 | 价格 | 回报 |
|---|---|---|
| ☕ 咖啡 | $5/月 | 你的名字进 README 致谢 |
| 🚀 支持者 | $20/月 | 优先 issue 响应 + logo 上 README |
| 🏢 企业赞助 | $100/月 | 私有化部署咨询 1 小时 + 企业版折扣 |

👉 [GitHub Sponsors](https://github.com/sponsors/ly13915709988)

---

## License

MIT
