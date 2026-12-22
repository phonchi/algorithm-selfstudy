def best_price(prices, n):
    cache = {0: 0}
    calls = 0

    def solve(k):
        nonlocal calls
        calls += 1
        if k not in cache:
            cache[k] = max(prices[i-1] + solve(k-i)
                           for i in range(1, k+1))
        return cache[k]

    answer = solve(n)
    return answer, calls, sorted(cache.items())

print(best_price([1, 5, 8, 9], 4))
