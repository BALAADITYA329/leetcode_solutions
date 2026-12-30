class Solution:
    def myPow(self, x: float, n: int) -> float:
        def power(x,n):
            if n==0:
                return 1.0
            half=power(x,n//2)
            if n % 2==0:
                return half*half
            return half*half*x
        if n<0:
            result=power(x,-n)
            if result!=0:
                return 1/result
            else:
                return float('inf')
        return power(x,n)