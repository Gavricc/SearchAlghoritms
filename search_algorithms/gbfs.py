from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import GBFSNode

class GBFS(Search):
    """Rešavanje problema pretrage GBFS algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisan."                 
        self.problem = problem

    def search(self) -> List[Action]:
        
        node =GBFSNode(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return self.solution(node)
        red=[]
        heapq.heappush(red, node)
        visited=set()
        while red:
            node=heapq.heappop(red)
            
            if self.problem.goal_test.is_goal_state(node.state):
                return self.solution(node)
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state):
                nextState=self.problem.result_function.result(node.state,action)
                heuristic=self.problem.heuristic_function.h(nextState)
                nextNode=GBFSNode(nextState,node,action,heuristic)
                if nextState not in visited:
                    heapq.heappush(red, nextNode)
            
        
        # Kada je ciljno stanje nemoguće dostići
        return None