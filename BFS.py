state_space = {"A": ["B"],"B": ["C"],"C": ["D", "G"],"D": ["E"],"E": ["F"],"F": [],"G": ["H"],"H": ["K", "I"],"K": ["L"],"L": ["M"],"M": ["N"],"N": [],"I": ["J"],"J": [],}
start_state = "A"goal_state = "C"
solution, costs = bfs(state_space, start_state, goal_state)
def bfs(graph, start_node, end_node):
    solution = []
    costs = 0
    queue = [] 
    visited = []
    queue.append(start_node)
    visited.append(start_node)    
while queue:
        selected_node = queue.pop(0)   # dequeue
        if selected_node == end_node:
            solution.append(selected_node)
            break   
        solution.append(selected_node)
        for neighbour in graph[selected_node]:
            if neighbour not in visited:
                queue.append(neighbour)  # enqueue
                visited.append(neighbour)
        costs += 1
    return solution, costs

solution, costs = bfs(state_space, start_state, goal_state)

print(f"Solution: {solution}")
print(f"Costs: {costs}")
clearly 