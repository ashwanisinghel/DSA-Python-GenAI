class Solution:
    def largestOddNumber(self, num: str) -> str:
        """https://leetcode.com/problems/largest-odd-number-in-string/"""
        for i in range(len(num)-1,-1,-1):
            
            number = int(num[i])
            if number%2 == 1:
                return num[:i+1]
            
        return ""
            

if __name__ == "__main__":
    sol = Solution()
    x = "2000"
    print(sol.largestOddNumber(x))