class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        dic={}
        for i in deck:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        li=[]
        for i in dic:
            li.append(dic[i])
        min_count = li[0]
        for count in li:
            if count < min_count:
                min_count = count
        for x in range(2, min_count + 1):
            all_divisible = True
            for count in li:
                if count % x != 0:
                    all_divisible = False
                    break
            if all_divisible:
                return True
        
        return False   