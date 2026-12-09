class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        a = b = c = float('-inf')
        x = y = float('inf')
        for n in nums:
            if n >= a:
                c, b, a = b, a, n
            elif n >= b:
                c, b = b, n
            elif n > c:
                c = n
            if n <= x:
                y, x = x, n
            elif n < y:
                y = n
        return max(a * b * c, x * y * a)