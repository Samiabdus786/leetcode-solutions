
class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            res = ""
            for i in range(0, len(s), k):
                sm = sum(int(x) for x in s[i:i+k])
                res += str(sm)
            s = res
        return s
