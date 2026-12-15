def topKFrequent(nums: list[int], k: int) -> list[int]:
        # dict={}
        # for i in nums:
        #     if i not in dict:
        #         dict[i]=1
        #     else:
        #         dict[i]+=1
        # arr=sorted(dict, key=dict.get,reverse=True)   
        # return arr[:k]
        # O(n+mlogm)


    count={}
    freq=[[] for i in range(len(nums)+1)]
    for n in nums:
        count[n]=1+count.get(n,0)
    for n,c in count.items():
        freq[c].append(n)
    
    res=[]
    for i in range (len(freq)-1,0,-1):
        for n in freq[i]:
            res.append(n)
            if len(res)==k:
                return res
    # time complexity O(n)

print(topKFrequent([1,2,2,3,3,3],2))