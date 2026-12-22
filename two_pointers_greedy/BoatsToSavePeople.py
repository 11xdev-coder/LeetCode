def numRescueBoats(people: list[int], limit: int) -> int:
    people.sort()
    ans = 0
    l, r = 0, len(people) - 1
    while l <= r:
        if people[l] + people[r] <= limit:
            l += 1

        r -= 1
        ans += 1

    return ans

people = list(map(int, input().split()))
limit = int(input())
print(numRescueBoats(people, limit))
