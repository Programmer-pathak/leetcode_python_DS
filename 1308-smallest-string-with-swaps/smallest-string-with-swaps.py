from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
            
        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_y] = root_x
                
        for a, b in pairs:
            union(a, b)
      
        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        
        for i, ch in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(ch)
            
        res = [''] * n
        for root in comp_indices:
            indices = comp_indices[root]
            chars = sorted(comp_chars[root])
            for idx, ch in zip(indices, chars):
                res[idx] = ch
                
        return "".join(res)