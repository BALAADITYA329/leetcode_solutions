class Solution:
    def numberOfSteps(self, num: int) -> int:
        def steps(num):
            if num==0:
                return 0
            if num%2==0:
                return 1+steps(num//2)
            else:
                return 1+steps(num-1)
        return steps(num)