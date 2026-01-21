from typing import List
from .search import Search
from .interfaces import Action
from .node import Node
from collections import deque

class BFS(Search):
    """Rešavanje problema pretrage BFS algoritmom."""

    def __init__(self, problem):
        self.problem = problem

    def search(self) -> List[Action]:
        #TODO
        node = Node(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return []
        queue = deque([node])
        visited = set()
    
        while len(queue) > 0:
            node = queue.popleft()
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state):
                next_node = Node(self.problem.result_function.result(node.state, action), node, action)
                if next_node.state not in visited and next_node.state not in map(lambda n: n.state, queue):
                    if self.problem.goal_test.is_goal_state(next_node.state):
                        return self.solution(next_node)
                    queue.append(next_node)
                   
        # Kada je ciljno stanje nemoguće dostići
        return None