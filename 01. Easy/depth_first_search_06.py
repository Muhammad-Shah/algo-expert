# Question: Depth First Search in a Graph
# You are given an undirected graph represented as an adjacency list and a starting node. Implement a function depth_first_search(graph, start) that performs a Depth First Search (DFS) traversal of the graph starting from the given node. The function should return a list of nodes in the order they are visited.

# Input:
# graph: A dictionary where keys are nodes and values are lists of neighboring nodes.
# start: The starting node for the DFS traversal.
# Output:
# A list of nodes in the order they are visited during the DFS traversal.

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start = 'A'

# Expected Output: ['A', 'B', 'D', 'E', 'F', 'C'] (or any valid DFS order)

def depth_first_search(graph, start):
    visited = set()  # To keep track of visited nodes
    result = []      # To store the order of visited nodes

    def dfs(node):
        if node not in visited:
            visited.add(node)  # Mark the node as visited
            result.append(node)  # Add the node to the result list
            for neighbor in graph[node]:  # Visit all neighbors
                dfs(neighbor)

    dfs(start)  # Start DFS from the given starting node
    return result


def depth_first_search(graph, start):
    visited = set()
    result = []

    def dfs(node):
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                dfs(node=neighbor)

    dfs(start)
    return result

# Example usage
output = depth_first_search(graph, start)
print(output)  # Output: ['A', 'B', 'D', 'E', 'F', 'C'] (or any valid DFS order)
# Note: The order of nodes in the output may vary depending on the order of neighbors in

# Graph representation:
#
#     A
#    / \
#   B   C
#  / \    \
# D   E -- F
#
# The graph is undirected and contains cycles.