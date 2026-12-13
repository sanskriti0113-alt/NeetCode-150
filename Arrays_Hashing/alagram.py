def isAnagram(s: str, t: str) -> bool:
        arr=sorted(s)
        arr1=sorted(t)
        return arr==arr1



def isAnagram2(s: str, t: str) -> bool:
    if len(s)!=len(t):
        return False
    for i in s:
        if i not in t:
            return False
        t = t.replace(i, "", 1)
    return True
s="a"
t="ab"
print(isAnagram2(s,t))