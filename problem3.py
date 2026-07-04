s = input()

seen = {}
left = 0
answer = 0

for right in range(len(s)):
    if s[right] in seen and seen[s[right]] >= left:
        left = seen[s[right]] + 1

    seen[s[right]] = right
    answer = max(answer, right - left + 1)

print(answer)