"""
5. Longest Palindromic Substring

Given a string s, return the longest palindromic substring in s.

 

Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"
 

Constraints:

1 <= s.length <= 1000
s consist of only digits and English letters.
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        result, len_result = "", 0

        for idx in range(len(s)):
            # odd length
            l, r = idx, idx

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if len_result < (r - l + 1):
                    len_result = r - l + 1
                    result = s[l:r + 1]
                l -= 1
                r += 1

            # even length
            l, r = idx, idx + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if len_result < (r - l + 1):
                    len_result = r - l + 1
                    result = s[l:r + 1]
                l -= 1
                r += 1
            print(result, len_result)
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.longestPalindrome("babad"))
    print(solution.longestPalindrome("cbbd"))