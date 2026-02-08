def combination(n, r):
    if r == 0 or r == n:
        return 1
    return combination(n - 1, r - 1) + combination(n - 1, r)

n = int(input())
r = int(input())
print(combination(n, r))
