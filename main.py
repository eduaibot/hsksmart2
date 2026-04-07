n = int(input())
mod = int(1e9 + 7)
sum = ((n % mod) * (n % mod + 1) // 2) % mod
ans = (sum + n - (n - 1) // 2) % mod
print(ans)