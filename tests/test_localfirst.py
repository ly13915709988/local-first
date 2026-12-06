"""local-first 自测。"""

import unittest

from localfirst import LocalExtractor, FeatureProxy, ResultAggregator


class TestLocalFirst(unittest.TestCase):
    def test_extract(self):
        ex = LocalExtractor()
        local = ex.extract("丙烯酸甲酯 200℃, 2.5MPa")
        self.assertGreater(len(local.features), 0)

    def test_proxy_no_raw(self):
        ex = LocalExtractor()
        local = ex.extract("丙烯酸甲酯 200℃")
        proxy = FeatureProxy()
        cloud = proxy.send(local)
        # 云端收到的内容不应包含原文
        self.assertNotIn("丙烯酸甲酯", cloud.content)

    def test_aggregate(self):
        ex = LocalExtractor()
        local = ex.extract("丙烯酸甲酯 200℃")
        proxy = FeatureProxy()
        cloud = proxy.send(local)
        agg = ResultAggregator()
        final = agg.aggregate(cloud, local)
        self.assertIn("本地还原完成", final)


if __name__ == "__main__":
    unittest.main()