POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4


def get_score(p1_score, p2_score, p1_name, p2_name):
    if p1_score == p2_score:
        if p1_score >= DEUCE_THRESHOLD:
            return "Deuce"
        if p1_score >= 0:
            return POINT_NAMES[p1_score] + "-All"
        return ""
    if p1_score >= ENDGAME_THRESHOLD or p2_score >= ENDGAME_THRESHOLD:
        point_difference = p1_score - p2_score
        if point_difference == 1:
            return "Advantage " + p1_name
        if point_difference == -1:
            return "Advantage " + p2_name
        if point_difference >= 2:
            return "Win for " + p1_name
        return "Win for " + p2_name
    return POINT_NAMES[p1_score] + "-" + POINT_NAMES[p2_score]
