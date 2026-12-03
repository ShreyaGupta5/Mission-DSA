from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 1. Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        # 2. Build dependency graphs and in-degree arrays for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr_item in range(n):
            for prev_item in beforeItems[curr_item]:
                # Add item-level dependency
                item_graph[prev_item].append(curr_item)
                item_indegree[curr_item] += 1
                
                # Add group-level dependency if items belong to different groups
                if group[prev_item] != group[curr_item]:
                    group_graph[group[prev_item]].append(group[curr_item])
                    group_indegree[group[curr_item]] += 1
                    
        # Helper function for Kahn's Topological Sort
        def topological_sort(graph, indegree, total_nodes):
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == total_nodes else []

        # 3. Sort items and groups independently
        item_order = topological_sort(item_graph, item_indegree, n)
        group_order = topological_sort(group_graph, group_indegree, group_id)
        
        # If either has a cycle, no valid ordering exists
        if not item_order or not group_order:
            return []
        
        # 4. Group the sorted items together while preserving their relative item order
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)
            
        # 5. Flatten the result according to the sorted group order
        result = []
        for grp in group_order:
            result.extend(ordered_groups[grp])
            
        return result
