from collections import Counter
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        factor_count = Counter(f for f, _ in items)
        min_price = min(p for _, p in items)
        multiples_map = {}
        for f in factor_count:
            total = 0
            for mult in range(f, n + 1, f):
                total += factor_count[mult]
            multiples_map[f] = total - 1

        offers = [(p, multiples_map[f]) for f, p in items]
        offers.sort(key=lambda x: x[0])

        total_copies = 0
        for price, gain in offers:
            if gain > 0 and price < 2 * min_price:
                boosted = min(gain, budget // price)
                total_copies += boosted * 2
                budget -= boosted * price

        total_copies += budget // min_price
        return total_copies