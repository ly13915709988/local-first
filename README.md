[English](README.md) | [中文](README.zh.md)

# localfirst-privacy

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
[![CI](https://github.com/ly13915709988/localfirst-privacy/actions/workflows/ci.yml/badge.svg)](https://github.com/ly13915709988/localfirst-privacy/actions)

> **Use cloud models, but the raw text never leaves your machine.**
> localfirst-privacy is local feature extraction + cloud inference + local restore: sensitive data stays on-device; the cloud only receives mathematical features.

---

## Why you need it

You want to use GPT-4o / Claude for chemical-engineering analysis, code review, or business decisions — but the data contains substance names, process parameters, internal APIs that cannot be sent to the cloud.

Existing redaction tools (PasteGuard / Maskit) only strip PII with regex and pretend redaction has no side effects. privy's sharding+noise still lets some raw text leave the machine.

**localfirst-privacy is different: features are extracted locally; the cloud only receives features; raw data never leaves the machine.**

---

## Three-way division of labor (judgeguard / privy / localfirst-privacy)

| Project | Position | One-liner |
|---|---|---|
| **judgeguard** | LLM-as-a-Judge supervisor | Audit judge trustworthiness |
| **privy** | Single-cloud privacy sharding proxy | Split + noise + decoy, raise reassembly cost |
| **localfirst-privacy** | Local feature extraction | Cloud never gets raw data at all |

Can be combined; localfirst-privacy provides the strongest guarantee (cloud gets no raw data), privy a weaker one (raises reassembly cost).

---

## How it works

```
Raw data (local): substance=methyl acrylate, temp=180, pressure=2.5
   ↓ local_extractor: local feature extraction
Features: numeric_℃=200, numeric_MPa=2.5, entity_category=acid/ester/aromatic
   ↓ feature_proxy: send only features to cloud
Cloud: analyze based on features
   ↓ result_aggregator: local restore
Final result: analysis conclusion (raw data never left the machine)
```

**Why it's thorough**: the cloud never gets raw data, only mathematical features. Raw data lives in local memory and is destroyed when the process ends.

---

## 30-second quickstart

```python
from localfirst import LocalExtractor, FeatureProxy, ResultAggregator

raw = "substance=methyl acrylate, temp=180, pressure=2.5"

# 1. Extract features locally (raw data stays on-device)
extractor = LocalExtractor()
local = extractor.extract(raw)

# 2. Send only features to the cloud
proxy = FeatureProxy()
cloud = proxy.send(local)

# 3. Restore locally
agg = ResultAggregator()
result = agg.aggregate(cloud, local)
print(result)
```

---

## Install & test

```bash
git clone https://github.com/ly13915709988/localfirst-privacy.git
cd localfirst-privacy
pip install localfirst-privacy
python -m pip install -e .
python -m unittest discover -s tests
```

---

## Relationship with privy / judgeguard

- **judgeguard**: supervisor for LLM-as-a-Judge
- **privy**: single-cloud privacy sharding proxy (raises reassembly cost)
- **localfirst-privacy**: local feature extraction + cloud inference (cloud never gets raw data)

Three projects by the same team, composable.

---

## Honest disclaimer

- **Not a cryptographic guarantee**: feature extraction by a local small model, with information loss
- **Precision trade-off**: coarser local extraction → less accurate cloud inference
- **Critical decisions should be re-verified on raw data**

---

## CI

```bash
python -m unittest discover -s tests
```

---

## Enterprise

Private deploy, custom feature templates, audit logs, SSO?
📧 enterprise@localfirst-privacy.dev

---

## Sponsorship

If localfirst-privacy helped protect your data privacy, consider sponsoring:

| Tier | Price | Perks |
|---|---|---|
| ☕ Coffee | $5/mo | Your name in README acknowledgements |
| 🚀 Supporter | $20/mo | Priority issue response + your logo on README |
| 🏢 Enterprise sponsor | $100/mo | 1 hour private-deploy consult + enterprise discount |

👉 [GitHub Sponsors](https://github.com/sponsors/ly13915709988)

---

## License

MIT
