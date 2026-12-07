from abc import ABC, abstractmethod

from .player import Player

POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4


class ScoringRule(ABC):
    @abstractmethod
    def applies_to(self, first: Player, second: Player) -> bool:
        """Return True if this rule handles the current score."""

    @abstractmethod
    def describe(self, first: Player, second: Player) -> str:
        """Return the score text."""


class EqualScoreRule(ScoringRule):
    def applies_to(self, first, second):
        return first.points == second.points

    def describe(self, first, second):
        if first.points >= DEUCE_THRESHOLD:
            return "Deuce"
        if first.points < 0:
            return ""
        return POINT_NAMES[first.points] + "-All"


class EndgameRule(ScoringRule):
    def applies_to(self, first, second):
        return max(first.points, second.points) >= ENDGAME_THRESHOLD

    def describe(self, first, second):
        leader = first if first.points > second.points else second
        if abs(first.points - second.points) == 1:
            return "Advantage " + leader.name
        return "Win for " + leader.name


class InPlayRule(ScoringRule):
    def applies_to(self, first, second):
        return True

    def describe(self, first, second):
        return POINT_NAMES[first.points] + "-" + POINT_NAMES[second.points]
