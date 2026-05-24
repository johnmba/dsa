
from collections import Counter


class Solution:
    
    """
        Given two strings s and t of lengths m and n respectively, return the minimum window 
        substring of s such that every character in t (including duplicates) is included in 
        the window. If there is no such substring, return the empty string ""
    """
    
    def minWindow(self, s: str, t: str) -> str:
        # TODO: Implement your O(N) sliding window frequency-map solution here
        
        if len(s) < len(t):
            return ""
        
        window = {}
        count_t = Counter(t)
        need = len(count_t)
        have = left = 0
        
        res = [float("inf"), 0, 0]
        
        for right in range(len(s)):
            
            char = s[right]
            
            window[char] = window.get(char, 0) + 1
            
            if char in count_t and window[char] == count_t[char]:
                have+=1
                
            while have == need:    
                
                cur_len = right - left + 1
                if cur_len < res[0]:
                    res = [cur_len, left, right]
                
                last_added_char = s[left]      
                window[last_added_char]-=1
                
                if last_added_char in count_t and window[last_added_char] < count_t[last_added_char]:
                    have-=1
                left+=1
        return s[res[1]:res[2] + 1] if res[0] != float("inf") else ""            

# 🧪 LOCAL INTERVIEW SIMULATION TESTING
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard match
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC", "Failed Test 1"
    
    # Test 2: Identical single characters
    assert sol.minWindow("a", "a") == "a", "Failed Test 2"
    
    # Test 3: Impossible constraint (Not enough characters)
    assert sol.minWindow("a", "aa") == "", "Failed Test 3"
    
    # Test 4: Target contains internal duplicates
    assert sol.minWindow("AAAFBANC", "AA") == "AA", "Failed Test 4"
    
    print("✨ Incredible! Your frequency-map solution passed all local tests.")
