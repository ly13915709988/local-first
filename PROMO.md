# local-first 推广文案

## 1. Hacker News

**Title:** Show HN: local-first – Use cloud LLMs without sending raw data

**Body:**
```
I built local-first because I needed to analyze chemical engineering data with GPT-4o, but couldn't send substance names and process parameters to the cloud.

Existing redaction tools only strip PII (emails, phones). They can't handle domain entities like substance names or internal APIs, and they pretend redaction has no side effects.

local-first takes a different approach: extract mathematical features locally, send only features to the cloud, restore locally. The provider never sees raw data.

- Local feature extraction (numeric + entity category)
- Cloud receives only features, not text
- Local result aggregation
- Zero dependencies, consumer hardware friendly

Honest: not cryptographic. Feature extraction loses some info. Outputs confidence level.

Repo: https://github.com/ly13915709988/local-first
```

## 2. Reddit r/LocalLLaMA

**Title:** local-first: open-source tool to use cloud LLMs without sending raw data

**Body:**
```
TL;DR: local-first extracts mathematical features locally, sends only features to cloud LLM, restores locally. The provider never sees raw data.

I needed to analyze chemical/process data with GPT-4o but couldn't leak substance names. Existing redaction (PasteGuard etc) only strips PII.

- Local feature extraction (numeric + entity category)
- Cloud receives only features
- Local result aggregation
- Zero deps, consumer hardware

Honest: not crypto. Feature extraction loses info. Confidence intervals.

Repo: https://github.com/ly13915709988/local-first
```

## 3. 掘金（中文）

**标题：** 用云端模型但不想泄露机密？local-first 原文永不出本机

**正文：**
```
你要用 GPT-4o 做化学工程分析，但不想让云端看到物质名和工艺参数。
现有脱敏工具只做 PII 正则，对领域实体无能为力。

local-first 不同：本地提取特征，云端只收特征，原文不出本机。

```python
from localfirst import LocalExtractor, FeatureProxy, ResultAggregator

raw = "物质=丙烯酸甲酯, 温度=180, 压力=2.5"
local = LocalExtractor().extract(raw)
cloud = FeatureProxy().send(local)
result = ResultAggregator().aggregate(cloud, local)
```

消费级硬件可用，诚实标注精度 trade-off。

https://github.com/ly13915709988/local-first
```

## 4. V2EX

**标题：** local-first — 用云端模型，原文永不出本机

**正文：**
```
本地特征提取+云端推理+本地还原，消费级硬件可用。
https://github.com/ly13915709988/local-first
```

## 5. Twitter/X

```
1/ You want cloud LLMs but don't want them to see your secrets.

local-first extracts features locally, sends only features to cloud, restores locally.

The provider never sees raw data.

2/ Honest: not crypto. Feature extraction loses info. Confidence intervals.

3/ Open source, MIT, consumer hardware.

https://github.com/ly13915709988/local-first
```