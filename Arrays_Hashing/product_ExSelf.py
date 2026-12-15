def productExceptSelf(nums: list[int]) -> list[int]:
    # arr=[]
    # for i in range(len(nums)):
    #     a = 1
    #     for j in range(len(nums)):
    #         if i != j:
    #             a = a * nums[j]
        
    #     arr.append(a)
    # return arr
    #Time limit exceeded 
    res=[1]*len(nums)
    prefix=1
    for i in range(len(nums)):
        res[i]=prefix
        prefix=prefix*nums[i]
    suffix=1
    for i in range(len(nums)-1,-1,-1):
        res[i] = res[i] * suffix
        suffix = suffix * nums[i]
    return res
#time complexity -O(n)
print(productExceptSelf([1,2,4,6]))
print(productExceptSelf([-1,0,1,2,3]))
print(productExceptSelf([0,0]))