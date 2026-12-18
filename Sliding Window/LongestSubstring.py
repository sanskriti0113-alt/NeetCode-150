def lengthOfLongestSubstring(s: str) -> int:
        seen=set()
        l=0
        longest=0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            longest=max(longest,r-l+1)
        return longest
#time complexity-O(n)
#space complexity-O(m)
print(lengthOfLongestSubstring("zxyzxyz"))