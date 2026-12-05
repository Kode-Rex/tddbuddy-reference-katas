def get_score(p1_score, p2_score, p1_name, p2_name):
    result = ""
    if p1_score == p2_score:
        if p1_score == 0:
            result = "Love-All"
        elif p1_score == 1:
            result = "Fifteen-All"
        elif p1_score == 2:
            result = "Thirty-All"
        elif p1_score >= 3:
            result = "Deuce"
    elif p1_score >= 4 or p2_score >= 4:
        point_difference = p1_score - p2_score
        if point_difference == 1:
            result = "Advantage " + p1_name
        elif point_difference == -1:
            result = "Advantage " + p2_name
        elif point_difference >= 2:
            result = "Win for " + p1_name
        elif point_difference <= -2:
            result = "Win for " + p2_name
    else:
        scores = ["Love", "Fifteen", "Thirty", "Forty"]
        result = scores[p1_score] + "-" + scores[p2_score]
    return result
