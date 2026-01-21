from abc import ABC, abstractmethod
from typing import List

from .problem import Problem
from .interfaces import Action
from .node import Node

class Search(ABC):
    """Klasa definiše algoritme neinformisane pretrage"""

    def __init__(self, problem: Problem):
        """Inicijalizacija algoritma neinformisane pretrage
        Params:
            problem (Problem): Problem.
        """
        assert isinstance(problem, Problem), "TProblem mora biti instanca klase problem"
        self.problem = problem

    @abstractmethod
    def search(self) -> List[Action]:
        """Traži rešenje problema.
        Povratna vrednost:
            List[Action]: Lista akcija potrebnih da bi se došlo do cilja.
        """
        pass

    def solution(self, goal_node: Node) -> List[Action]:
        """Vraća sve akcije koje agent treba da izvede da bi došao do cilja.
        Params:
            goal_node (Node): Ciljni čvor iz pretrage grafa.
        Povratna vrednost:
            List[Action]: Lista akcija potrebnih da bi se došlo do cilja.
        """
        actions = []
        node = goal_node
        while node.parent_node is not None:
            actions.append(node.action)
            node = node.parent_node
        actions.reverse()
        return actions
      