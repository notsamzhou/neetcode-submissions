class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n - 1:
            return False

        adj = {i: [] for i in range(n)}
        indegree = [0] * n

        for u, v in edges:
            adj[u].append(v)
            indegree[v] += 1
            adj[v].append(u)
            indegree[u] += 1

        queue = deque()

        for i in range(n):
            if indegree[i] == 1:
                queue.append(i)

        while queue:
            u = queue.popleft()

            for nei in adj[u]:
                indegree[nei] -= 1

                if indegree[nei] == 1:
                    queue.append(nei)

        for i in range(n):
            if indegree[i] >= 2:
                return False

        return True