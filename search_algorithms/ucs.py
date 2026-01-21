from typing import List

from .search import Search
from .interfaces import Action
from .node import UCSNode
import heapq


class UCS(Search):
    """Rešavanje problema pretrage UCS algoritmom."""

    def __init__(self, problem):
        self.problem = problem

    def search(self) -> List[Action]:
        node=UCSNode(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return self.solution(node)
        red=[]
        heapq.heappush(red, node)
        visited=set()
        self.num_visited=0
        
        while red:
            node=heapq.heappop(red)
            if self.problem.goal_test.is_goal_state(node.state):
                self.num_visited = len(visited) + 1
                return self.solution(node)
            visited.add(node)
            for action in self.problem.actions_function.actions(node.state):
                nextState=self.problem.result_function.result(node.state, action)
                stepCost=self.problem.step_cost_function.cost(node.state,action,nextState)
                nextNode=UCSNode(nextState,node,action,stepCost)
                if nextState not in visited:
                    heapq.heappush(red, nextNode)
        return []