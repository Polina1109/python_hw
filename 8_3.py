m = int(input())
n = int(input())
a = []

for i in range(n):
    a.append(int(input()))

a.sort()

left = 0
right = n - 1
c = 0

while left <= right:
    if a[left] + a[right] <= m:
        left += 1

    right -= 1
    c += 1

print(c)