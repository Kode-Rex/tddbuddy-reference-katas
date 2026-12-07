from .player import Player


POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4


def get_score(p1_score, p2_score, p1_name, p2_name):
    first = Player(p1_name, p1_score)
    second = Player(p2_name, p2_score)
    if first.points == second.points:
        return _equal_score(first.points)
    if max(first.points, second.points) >= ENDGAME_THRESHOLD:
        return _endgame_score(first, second)
    return _in_play_score(first, second)


def _equal_score(score):
    if score >= DEUCE_THRESHOLD:
        return "Deuce"
    if score < 0:
        return ""
    return POINT_NAMES[score] + "-All"


def _endgame_score(first, second):
    leader = first if first.points > second.points else second
    if abs(first.points - second.points) == 1:
        return "Advantage " + leader.name
    return "Win for " + leader.name


def _in_play_score(first, second):
    return POINT_NAMES[first.points] + "-" + POINT_NAMES[second.points]
