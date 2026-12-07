# local-first promotion copy

## Hacker News (English)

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

## Reddit r/LocalLLaMA (English)

**Title:** local-first: use cloud LLMs without sending raw data (feature extraction only)

**Body:**
```
TL;DR: Instead of redacting PII, local-first extracts mathematical features from your sensitive data locally, sends only those features to the cloud LLM, and restores the result locally. The cloud never sees raw text.

I needed to analyze chemical engineering data with GPT-4o but couldn't send substance names and process parameters. Existing redaction tools only strip PII and pretend redaction has no side effects.

- Local feature extraction (numeric + entity category)
- Cloud receives only features, not text
- Local result aggregation
- Zero deps, consumer hardware friendly

Honest: not cryptographic. Feature extraction loses some info. Outputs confidence level.

Repo: https://github.com/ly13915709988/local-first

Part of a suite with privy (sharding proxy) and judgeguard (judge auditor).
```

## Reddit r/privacy (English)

**Title:** local-first: cloud LLM inference where raw data never leaves your machine

**Body:**
```
local-first extracts mathematical features from sensitive data locally, sends only features to a cloud LLM, and restores the result locally. The provider never sees raw text.

Use case: chemical engineering analysis, code review, business decisions where substance names / process params / internal APIs can't leave.

Honest: not a cryptographic guarantee. Feature extraction loses info. Outputs confidence level.

Repo: https://github.com/ly13915709988/local-first
```

## V2EX (Chinese)

**标题：** local-first — 用云端模型，但原文永不出本机

**正文：**
```
现有脱敏工具只做 PII 正则，对物质名、工艺参数、内部 API 无能为力，且假装脱敏无副作用。

local-first 不同：本地提取数学特征，云端只收特征，原文不出本机。消费级硬件可用，零依赖。

https://github.com/ly13915709988/local-first
```
