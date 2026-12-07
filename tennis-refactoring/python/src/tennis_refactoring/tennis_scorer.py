from .player import Player
from .scoring_rules import EndgameRule, EqualScoreRule, InPlayRule

# Order matters: the first rule that applies wins.
RULES = (EqualScoreRule(), EndgameRule(), InPlayRule())


def get_score(p1_score, p2_score, p1_name, p2_name):
    first = Player(p1_name, p1_score)
    second = Player(p2_name, p2_score)
    rule = next(r for r in RULES if r.applies_to(first, second))
    return rule.describe(first, second)
