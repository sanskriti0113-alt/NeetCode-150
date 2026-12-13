# def twoSum(nums: list[int], target: int) -> list[int]:
#     for i in range(len(nums)):
#         for j in range(i+1,len(nums)):
#             if nums[i]+nums[j]==target and i!=j:
#                 return[i,j]
                
# Time complexity: O(n^2)
# Space complexity: O(1)

def twoSum(nums: list[int], target: int) -> list[int]:
        seen={}
        for i in range(len(nums)):
            diff=target-nums[i]

            if diff in seen:
                return[seen[diff],i]
            seen[nums[i]]=i
        return[]
# Time complexity: O(n)
# Space complexity: O(n)
nums = [4,5,6] 
target = 10
print(twoSum(nums,target))