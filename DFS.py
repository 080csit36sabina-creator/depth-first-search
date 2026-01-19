 #Write a python program to implement Depth First Search (DFS) for the given graph
def calcpathcost(path):
    pathcost = 0
    for i in range(1, len(path)):
        edge = path[i - 1] + path[i]
        stepcost = cost.get(edge, 0)
        pathcost += stepcost
    return pathcost

def DFS():
    expanded = []
    stack = [[start]]  # stack holds paths

    while stack:
        path = stack.pop()           # LIFO: last in, first out
        node = path[-1]

        if node == goal:
            print("Goal found!")
            print("Solution path:", path)
            pathcost = calcpathcost(path)
            print("Path cost:", pathcost)
            return

        if node not in expanded:
            neighbours = graph.get(node, [])
            for n in reversed(neighbours):  # Reverse to maintain left-to-right DFS order
                new_path = list(path)
                new_path.append(n)
                stack.append(new_path)
            expanded.append(node)

# Graph and cost definition
graph = {
    'a': ['b', 'c'],
    'b': ['c', 'd', 'e'],
    'c': ['d', 'e'],
    'd': ['g'],
    'e': ['g', 'd']
}

cost = {
    'ab': 5, 'ac': 2, 'bc': 6, 'bd': 2, 'be': 8,
    'cd': 7, 'ce': 6, 'dg': 6, 'ed': 5, 'eg': 4
}

start = 'a'
goal = 'g'

DFS()