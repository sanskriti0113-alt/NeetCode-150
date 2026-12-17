def trap(height: list[int]) -> int:
        l,r=0,len(height)-1
        leftmax,rightmax=height[l],height[r]
        area=0
        while l<r:
            if leftmax<rightmax:
                l+=1
                leftmax=max(leftmax,height[l])
                area+=leftmax-height[l]
            else:
                r-=1
                rightmax=max(rightmax,height[r])
                area+=rightmax-height[r]
        
        return area
#time complexity-O(n)

print(trap([0,2,0,3,1,0,1,3,2,1]))