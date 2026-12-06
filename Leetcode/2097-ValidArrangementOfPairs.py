from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build graph and calculate degrees
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting node
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's Algorithm
        path = []

        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)

            path.append(node)

        dfs(start)

        # Reverse path to get correct order
        path.reverse()

        # Convert nodes into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
