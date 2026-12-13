class Solution:
    def replaceDigits(self, s: str) -> str:
        char=list(s)
        for i  in range(1,len(char),2):
            base_code=ord(char[i-1])
            shift=int(char[i])
            char[i]=chr(base_code+shift)
        return "".join(char)