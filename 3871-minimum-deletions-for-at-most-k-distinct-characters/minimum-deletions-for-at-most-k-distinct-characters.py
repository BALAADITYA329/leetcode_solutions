class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dic={}
        for i in s:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        if len(dic)<k:
            return 0
        counts=sorted(dic.values())
        to_remove=len(dic)-k
        ans=0
        for i in range(to_remove):
            ans+=counts[i]
        return ans