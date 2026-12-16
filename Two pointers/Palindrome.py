def isPalindrome(s: str) -> bool:
    new_s=""
    for i in s.lower():
        if  i.isalnum():
            new_s+=i
    if new_s==new_s[::-1]:
        return True
    else:
        return False
    #time complexity - O(n)
    
# def isPalindrome(self, s: str) -> bool:
#         l, r = 0, len(s) - 1

#         while l < r:
#             while l < r and not self.alphaNum(s[l]):
#                 l += 1
#             while r > l and not self.alphaNum(s[r]):
#                 r -= 1
#             if s[l].lower() != s[r].lower():
#                 return False
#             l, r = l + 1, r - 1
#         return True

#     def alphaNum(self, c):
#         return (ord('A') <= ord(c) <= ord('Z') or
#                 ord('a') <= ord(c) <= ord('z') or
#                 ord('0') <= ord(c) <= ord('9'))
print(isPalindrome("0P"))