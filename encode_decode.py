# def encode(strs: list[str]) -> str:
#     s=""
#     for n in strs:
#         s=s+";"+n
        
#     return s 
# def decode(s: str) -> list[str]:
#     decode_list=[]
#     j=0
#     for i in range(len(s)):
#         if s[i]==";":
#             decode_list.append(s[j:i])
#             j=i+1
#     decode_list.append(s[j:])
#     return decode_list
def encode(strs: list[str]) -> str:
    s = ""
    for word in strs:
        s = s + str(len(word)) + "#" + word
    return s

def decode(s:str)->list[str]:
    result=[]
    i=0
    while i < len(s):
        j=i
        while s[j]!="#":
            j+=1
        
        length=int(s[i:j])
        word = s[j + 1 : j + 1 + length]
        result.append(word)
        i=j+1+length
    return result

    

s=encode(["lint","code","love","you"])
print(s)
print(decode(s))