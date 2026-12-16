def maxArea(heights: list[int]) -> int:
        l,r=0,len(heights)-1
        area=0
        while l<r:
            h=min(heights[l],heights[r])
            w=(r-l)
            curr=h*w
            area=max(area,curr)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return area

print(maxArea([1,7,2,5,4,7,3,6]))