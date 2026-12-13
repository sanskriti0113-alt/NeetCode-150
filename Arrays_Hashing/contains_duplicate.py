def hasDuplicate(nums: list[int]) -> bool:
        seen=set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
#Time complexity-O(n)
#Space complexity-O(n)
nums=[1,2,3,4,5]
dupNums=[1,1,2,3,4,4]
print(hasDuplicate(nums))
print(hasDuplicate(dupNums))

# alternative way
# def hasDuplicate(nums: list[int])->bool:
#      return len(set(nums))<len(nums)
