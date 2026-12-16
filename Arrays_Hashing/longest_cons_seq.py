def longestConsecutive(nums: list[int]) -> int:
        num_set=set(nums)
        longest=0
        for num in nums:
            if num-1 not in num_set:
                length=0
                while num+length in num_set:
                    length+=1
                longest=max(longest,length)
        return longest
print(longestConsecutive([2,20,4,10,3,4,5]))