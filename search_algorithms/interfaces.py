from abc import ABC, abstractmethod
from typing import List

"""
Ovaj modul sadrži interfejse za algoritme pretrage.

Klase:
    State: Apstraktna klasa koja definiše interfejs za stanje.
    Action: Apstraktna klasa koja definiše interfejs za akciju.
    ActionsFunction: Apstraktna klasa koja definiše interfejs za funkciju akcija.
    ResultFunction: Apstraktna klasa koja definiše interfejs za funkciju rezultata.
    GoalTestFunction: Apstraktna klasa koja definiše interfejs za testiranje cilja.
    StepCostFunction: Apstraktna klasa koja definiše interfejs za funkciju troška/cene koraka.
"""


class State(ABC):
    """Apstraktna klasa koja definiše interfejs Stanje."""

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        """ Proverava da li je neki drugi objekat jednak sa trenutnim objektom

        Params:
            other (object): drugi objekat.
        Povratna vrednost:
            bool: True ako je drugi objekat jednak trenutnom, u suprotnom False
        """
        pass

    @abstractmethod
    def __hash__(self) -> int:
        """Vraća heš vrednost trenutnog objekta
        Povratna vrednost:
            int: heš vrednost objekta.
        """
        pass

class Action(ABC):
    """Apstraktna klasa koja definiše interfejs Akcija"""

    @abstractmethod
    def __str__(self) -> str:
        """Vraća stringovsku reprezentaciju akcije.
        Povratna vrednost:
            str: String reprezentacija akcije
        """
        pass

class ActionsFunction(ABC):
    """Apstraktna klasa koja definiše interfejs Funkcije Akcije."""

    @abstractmethod
    def actions(self, state: State) -> List[Action]:
        """ Vraća akcije koje mogu biti izvršene iz trenutnog stanja.
        Params:
            state (State): trenutno stanje.
        Povratna vrednost:
            List[Action]: akcije koje mogu biti izvršene iz trenutnog stanja.
        """
        pass

class ResultFunction(ABC):
    """Apstraktna klasa koja definiše interfejs Funkcije Rezultata."""

    @abstractmethod
    def result(self, state: State, action: Action) -> State:
        """Vraća stanje koje je rezultat izvršavanja date akcije u datom stanju.
        Params:
            state (State): trenutno stanje.
            action (Action): izvršena akcija.
        Povratna vrednost:
            State: Stanje koje je rezultat izvršenja date akcije u datom stanju.
        """
        pass

class GoalTestFunction(ABC):
    """Apstraktna klasa koja definiše interfejs Funkcije testiranja cilja."""

    @abstractmethod
    def is_goal_state(self, state: State) -> bool:
        """Vraća True ako je stanje ciljno.
        Params:
            state (State): trenutno stanje.
        Povratna vrednost:
            bool: True ako je stanje ciljno.
        """
        pass

class StepCostFunction(ABC):
    """Apstraktna klasa koja definiše interfejs Funkcije troška/cene koraka."""

    @abstractmethod
    def cost(self, state: State, action: Action, state1: State) -> float:
        """ Vraća 'cenu' preduzimanja akcije u stanju state da bi se postiglo stanje state1.
        Params:
            state (State): trenutno stanje.
            action (Action): akcija za izvršavanje.
            state1 (State): sledeće stanje.
        Povratna vrednost:
            float: Cena preduzimanja akcije u stanju state da bi se postiglo stanje state1.
        """
        pass

class HeuristicFunction(ABC):
    """Apstraktna klasa koja definise Heuristicku funkciju."""

    @abstractmethod
    def h(self, state: State) -> float:
        """Vraca estimaciju cene da bi se stiglo do ciljnog stanja iz trenutnog stanja
        Params:
            state (State): Trenutno stanje.
        Povratna vrednost:
            float: Heuristicka estimacija cene da bi se stiglo do ciljnog stanja iz trenutnog
        """
        pass
