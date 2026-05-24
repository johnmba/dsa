
class Solution:
    """
        You are given a string s and an integer k. You can choose any character of the string and change 
        it to any other uppercase English character. You can perform this operation at most k times.Return 
        the length of the longest substring containing the same letter you can get after performing the above 
        operations.
        Example 1 Input: s = "ABAB", k = 2 Output: 4 Explanation: Replace the two 'A's with 'B's 
        (or vice versa) to get "BBBB".
        Example 2 Input: s = "AABABBA", k = 1 Output: 4 Explanation: Replace 
        the middle 'A' with 'B' to form "AABBBBA". The substring "BBBB" has a length of 4
    """
    
    def characterReplacement(self, s: str, k: int) -> int:
        # TODO: Implement your O(N) sliding window frequency tracking solution here
        
        char_count = {}
        max_len = max_freq= left = 0
        
        for right in range(len(s)):
            char_count[s[right]] = char_count.get(s[right], 0) + 1
            max_freq = max(max_freq, char_count[s[right]])
            cur_len = right - left + 1
            
            if cur_len - max_freq > k:
                left_char = s[left]
                char_count[left_char]-=1
                left+=1
            
            max_len = max(max_len, right - left + 1)
        return max_len
            
        

# 🧪 LOCAL INTERVIEW SIMULATION TESTING
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard alternate block
    assert sol.characterReplacement("ABAB", 2) == 4, "Failed Test 1"
    
    # Test 2: Longer sequence with limited k
    assert sol.characterReplacement("AABABBA", 1) == 4, "Failed Test 2"
    
    # Test 3: Edge Case - Single character string
    assert sol.characterReplacement("A", 0) == 1, "Failed Test 3"
    
    # Test 4: Edge Case - k is larger than the string length
    assert sol.characterReplacement("ABC", 5) == 3, "Failed Test 4"
    
    print("✨ Spectacular! Your optimization solution passed all local tests.")
