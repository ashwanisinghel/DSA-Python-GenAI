


class Solution:
    def removeOuterParenthesis(self, s:str):
        """ https://leetcode.com/problems/remove-outermost-parentheses/submissions/1862480370/ """
        depth = 0
        lst = []
        for char in s:
            if char == '(':
                if depth >0:
                    lst.append(char)
                depth+=1
            else:
                depth-=1
                if depth >0:
                    lst.append(char)

        return ''.join(lst)
    

if __name__ == "__main__":
    sol = Solution()
    s1 = "(()())(())"
    s2 = "(()())(())(()(()))"
    print(sol.removeOuterParenthesis(s1))
    print(sol.removeOuterParenthesis(s2))

