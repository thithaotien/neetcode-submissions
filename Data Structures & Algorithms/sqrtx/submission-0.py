class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        while l <= r:
            mid = (l + r) // 2
            if mid*mid > x:
                r = mid - 1
            elif mid*mid < x:
                if (mid + 1)*(mid + 1) > x:
                    return mid
                else: 
                    l = mid + 1 
            elif mid*mid == x:
                return mid
                
            
        