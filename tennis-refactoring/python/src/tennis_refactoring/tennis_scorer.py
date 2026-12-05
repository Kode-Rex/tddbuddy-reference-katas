def get_score(p1Score, p2Score, p1Name, p2Name):
    result = ""
    if p1Score == p2Score:
        if p1Score == 0:
            result = "Love-All"
        elif p1Score == 1:
            result = "Fifteen-All"
        elif p1Score == 2:
            result = "Thirty-All"
        elif p1Score >= 3:
            result = "Deuce"
    elif p1Score >= 4 or p2Score >= 4:
        diff = p1Score - p2Score
        if diff == 1:
            result = "Advantage " + p1Name
        elif diff == -1:
            result = "Advantage " + p2Name
        elif diff >= 2:
            result = "Win for " + p1Name
        elif diff <= -2:
            result = "Win for " + p2Name
    else:
        scores = ["Love", "Fifteen", "Thirty", "Forty"]
        result = scores[p1Score] + "-" + scores[p2Score]
    return result
