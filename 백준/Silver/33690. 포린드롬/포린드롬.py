n = int(input())
cnt = 1

for i in range(1, 10):
    for j in range(1, len(str(n)) + 1):
        num = int(str(i) * j)

        if num <= n:
            cnt += 1
print(cnt)