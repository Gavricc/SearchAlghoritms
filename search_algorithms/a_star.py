from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import AStarNode

class AStar(Search):
    """Rešavanje problema pretrage A* algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisan"                 
        self.problem = problem

    def search(self) -> List[Action]:
        
        
        node=AStarNode(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return self.solution(node)
        queue=[]
        heapq.heappush(queue, node)
        visited=set()
        while queue:
            node=heapq.heappop(queue)
            visited.add(node.state)
            if self.problem.goal_test.is_goal_state(node.state):
                return self.solution(node)
            for action in self.problem.actions_function.actions(node.state):
                nextState=self.problem.result_function.result(node.state,action)
                stepCost=self.problem.step_cost_function.cost(node.state,action,nextState)
                heuristic=self.problem.heuristic_function.h(nextState)
                nextNode=AStarNode(nextState,node,action,stepCost,heuristic)
                if nextState not in visited:
                    heapq.heappush(queue, nextNode)
                

        # Kada je ciljno stanje nemoguće dostići
        return None