class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        enemies = [set() for _ in range(n)]
        
        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        for x, y in restrictions:
            enemies[x].add(y)
            enemies[y].add(x)
            
        result = []
        
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
                
            if root_v in enemies[root_u]:
                result.append(False)
                continue
          
            if len(enemies[root_u]) < len(enemies[root_v]):
                root_u, root_v = root_v, root_u
                
            parent[root_v] = root_u
            
            for enemy in enemies[root_v]:
                root_enemy = find(enemy)
                if root_enemy != root_u:
                    enemies[root_u].add(root_enemy)
                    enemies[root_enemy].add(root_u)
                    
            enemies[root_v].clear()
            result.append(True)
            
        return result