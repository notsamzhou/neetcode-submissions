class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adj = {i: [] for i in range(n)}

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visiting = set()
        finished = set()

        def dfs(curr, prev):
            
            if curr in finished:
                return True

            visiting.add(curr)
            for nei in adj[curr]:

                if nei == prev:
                    continue

                if nei in visiting:
                    return False

                if not dfs(nei, curr):
                    return False

            visiting.remove(curr)
            finished.add(curr)
            return True

        if not dfs(0, None):
            return False

        return len(finished) == n