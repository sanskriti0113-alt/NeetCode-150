def threeSum(nums: list[int]) -> list[list[int]]:
        arr=[]
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j,k=i+1,len(nums)-1
            target = -nums[i]
            while j<k:
                s=nums[j]+nums[k]
                if(s==target) :
                    arr.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
                elif s<target:
                    j+=1
                else:
                    k-=1
        return arr
print(threeSum([-1,0,1,2,-1,-4]))