import math
def minEatingSpeed(piles: list[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r
        while l <= r:
            k = (l + r) // 2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(float(p) / k)
            if totalTime <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res
# Explanation: With an eating rate of 2, you can eat the bananas in 6 hours. 
# With an eating rate of 1, you would need 10 hours to eat all the bananas 
# (which exceeds h=9), thus the minimum eating rate is 2.

# complexity-O(nlogm)

print(minEatingSpeed(piles = [1,4,3,2], h = 9))