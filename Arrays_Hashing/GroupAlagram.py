# def groupAnagrams(strs: list[str]) -> list[list[str]]:
#         arr=[]
#         seen=set()
#         for i in strs:
#             if i in seen:
#                 continue
#             temp=[i]
#             seen.add(i)
#             for j in strs:
#                 if j not in seen:
#                     if sorted(i)==sorted(j):
#                         temp.append(j)
#                         seen.add(j)
#             arr.append(temp)
#         return arr


# def groupAnagrams(strs: list[str]) -> list[list[str]]:
#         arr=[]
#         seen=set()
#         for i in range(len(strs)):
#             if i in seen:
#                 continue
#             temp=[strs[i]]
#             seen.add(i)
#             for j in range(i+1,len(strs)):
#                 if j not in seen:
#                     if sorted(strs[i])==sorted(strs[j]):
#                         temp.append(strs[j])
#                         seen.add(j)
#             arr.append(temp)
#         return arr.  infinte loop limit exceed 
def groupAnagrams(strs: list[str]) -> list[list[str]]:
    mp = {}
    for i in strs:
        key = tuple(sorted(i))
        if key not in mp:
            mp[key] = []
        mp[key].append(i)

    return list(mp.values())

print(groupAnagrams(["",""]))# we cannot handle with 1st one this is we do not take indices in range
print(groupAnagrams(["act","pots","tops","cat","stop","hat"]))