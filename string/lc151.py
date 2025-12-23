class Solution:
    def reverseWords(self, s: str) -> str:
        """"https://leetcode.com/problems/reverse-words-in-a-string"""
        return ' '.join(s.split()[::-1])
        
    def reverseBruteForce(self, s:str)-> str:
        word  = ''
        words = []
        for char in s:
            if char != ' ':
                word+=char
            else:
                if word:
                    words.append(word)
                    word =''
        if word:
            words.append(word)
        
        return ' '.join(words[::-1])


if __name__ == "__main__":
    sol = Solution()
    str1 = "    Ashwani Singh is working for bajaj finserv.  "
    print(sol.reverseBruteForce(str1))