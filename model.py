from random import Random

def simulate(cap=3, seed=7, years=5, exits=True):
    """One owner and incumbent per unit. Same random draws across scenarios."""
    rng = Random(seed)
    homes = [[2000, rng.uniform(2100, 3200), rng.uniform(1750, 2250)] for _ in range(100)]
    rows = []
    for year in range(1, years + 1):
        for home in homes:
            draw = rng.random()
            rent, budget, threshold = home
            if rent is None:
                continue
            rent *= 1 + min(6, cap) / 100
            budget *= 1.02
            threshold *= 1.04
            if exits and rent < threshold and draw < 0.15:
                rent, budget = None, 0
            elif rent > budget:
                budget = 0  # incumbent leaves, unit remains in rental stock
            home[:] = rent, budget, threshold
        rows.append(dict(year=year, rentals=sum(h[0] is not None for h in homes),
                         incumbents=sum(h[1] > 0 for h in homes)))
    return rows

STUDIES = [
    ("16647282", "Tucker et al. · 2006", "A nap benefited declarative memory in this study. The authors did not find the same benefit on the procedural task."),
    ("21675222", "Word pairs · 2011", "A nap benefit was reported for word pairs studied once. The result depended on prior practice.")
]
