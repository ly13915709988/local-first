"""local-first 演示：本地提取特征 → 云端分析 → 本地还原。"""

from localfirst import LocalExtractor, FeatureProxy, ResultAggregator


def main():
    raw = "丙烯酸甲酯 200℃, 2.5MPa, 对甲苯磺酸催化"
    print("原始数据（不出本机）:", raw)

    # 1. 本地提取特征
    extractor = LocalExtractor()
    local = extractor.extract(raw)
    print(f"\n提取特征: {[(f.name, f.value) for f in local.features]}")

    # 2. 只发特征给云端
    proxy = FeatureProxy()
    cloud = proxy.send(local)
    print(f"\n云端收到: 只有特征，无原文")
    print(f"云端返回: {cloud.content}")

    # 3. 本地还原
    agg = ResultAggregator()
    final = agg.aggregate(cloud, local)
    print(f"\n最终结果:\n{final}")


if __name__ == "__main__":
    main()