
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # TODO: Implement your O(N) sliding window solution here
        items_str_set: set = set()
        str_len = 0
        left = 0
        
        for right in range(len(s)):
            while s[right] in items_str_set:
                items_str_set.remove(s[left])
                left+=1
            items_str_set.add(s[right])
            cur_len = right - left + 1
            if cur_len > str_len:
                str_len = cur_len
        print(str_len)
        return str_len
    
# 🧪 LOCAL INTERVIEW SIMULATION TESTING
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard mix
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3, "Failed Test 1"
    
    # Test 2: All identical characters
    assert sol.lengthOfLongestSubstring("bbbbb") == 1, "Failed Test 2"
    
    # Test 3: Substring vs Subsequence trick
    assert sol.lengthOfLongestSubstring("pwwkew") == 3, "Failed Test 3"
    
    # Test 4: Edge Case - Empty String
    assert sol.lengthOfLongestSubstring("") == 0, "Failed Test 4"
    
    # Test 5: Edge Case - White Spaces and Symbols
    assert sol.lengthOfLongestSubstring("a b c a!") == 4, "Failed Test 5"
    
    print("✨ Outstanding! Your solution passed all local tests cleanly.")

