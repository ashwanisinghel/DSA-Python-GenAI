class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        """"https://leetcode.com/problems/longest-common-prefix/description/"""

        strs = sorted(strs)

        firstWord = strs[0]
        lastWord = strs[-1]
        substr = ""
        while firstWord[0] == lastWord[0]:
            substr+=firstWord[0]
            firstWord = firstWord[1:]
            lastWord = lastWord[1:]
            if len(firstWord) ==0 or len(lastWord) ==0:
                break
        return substr


if __name__ == "__main__":
    sol = Solution()
    strs = ["dog","dogesh","do"]
    print(sol.longestCommonPrefix(strs))