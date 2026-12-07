POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4


def get_score(p1_score, p2_score, p1_name, p2_name):
    if p1_score == p2_score:
        return _equal_score(p1_score)
    if p1_score >= ENDGAME_THRESHOLD or p2_score >= ENDGAME_THRESHOLD:
        return _endgame_score(p1_score, p2_score, p1_name, p2_name)
    return _in_play_score(p1_score, p2_score)


def _equal_score(score):
    if score >= DEUCE_THRESHOLD:
        return "Deuce"
    if score < 0:
        return ""
    return POINT_NAMES[score] + "-All"


def _endgame_score(p1_score, p2_score, p1_name, p2_name):
    point_difference = p1_score - p2_score
    if point_difference == 1:
        return "Advantage " + p1_name
    if point_difference == -1:
        return "Advantage " + p2_name
    if point_difference >= 2:
        return "Win for " + p1_name
    return "Win for " + p2_name


def _in_play_score(p1_score, p2_score):
    return POINT_NAMES[p1_score] + "-" + POINT_NAMES[p2_score]
