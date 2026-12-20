from collections import deque

def gale_shapley(women_rank, men_rank):  # name -> list, best first
    rank = {m: {w: k for k, w in enumerate(L)}
            for m, L in men_rank.items()}   # rank[m][w]: O(1) lookup
    nxt = {w: 0 for w in women_rank}        # next man on w's list
    fiance = {}                             # man -> woman
    free = deque(women_rank)                # line 1
    while free:                             # line 2
        w = free.popleft()
        m = women_rank[w][nxt[w]]           # line 3
        nxt[w] += 1
        if m not in fiance:                 # lines 4-5
            fiance[m] = w
        elif rank[m][w] < rank[m][fiance[m]]:   # lines 6-8
            free.append(fiance[m]); fiance[m] = w
        else:                               # line 9
            free.append(w)
    return fiance                           # line 10

women = {"Wanda": ["Brent", "Hank", "Oscar", "Davis"],
         "Emma":  ["Davis", "Hank", "Oscar", "Brent"],
         "Lacey": ["Brent", "Davis", "Hank", "Oscar"],
         "Karen": ["Brent", "Hank", "Davis", "Oscar"]}
men = {"Oscar": ["Wanda", "Karen", "Lacey", "Emma"],
       "Davis": ["Wanda", "Lacey", "Karen", "Emma"],
       "Brent": ["Lacey", "Karen", "Wanda", "Emma"],
       "Hank":  ["Lacey", "Wanda", "Emma", "Karen"]}

def blocking_pairs(match, W, M):          # match: man -> woman
    partner = {**match, **{w: m for m, w in match.items()}}
    prefers = lambda R, x, a, b: R[x].index(a) < R[x].index(b)
    return [(w, m) for w in W for m in M if partner[w] != m
            and prefers(W, w, m, partner[w])
            and prefers(M, m, w, partner[m])]

match = gale_shapley(women, men)
print(", ".join(sorted(f"{w}-{m}" for m, w in match.items())))
print("blocking pairs:", blocking_pairs(match, women, men))

women3 = {"Monica": ["Chandler", "Joey", "Ross"],
          "Phoebe": ["Joey", "Ross", "Chandler"],
          "Rachel": ["Ross", "Chandler", "Joey"]}
men3 = {"Chandler": ["Phoebe", "Rachel", "Monica"],
        "Joey":     ["Rachel", "Monica", "Phoebe"],
        "Ross":     ["Monica", "Phoebe", "Rachel"]}

by_women = gale_shapley(women3, men3)    # man -> woman
by_men = gale_shapley(men3, women3)      # roles swapped: woman -> man
pairs = lambda d: ", ".join(sorted(f"{w}-{m}" for w, m in d.items()))
print("women propose:", pairs({w: m for m, w in by_women.items()}))
print("men propose:  ", pairs(by_men))
