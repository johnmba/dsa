
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # TODO: Implement your dictionary-grouping solution here
        
        word_hash = {}
        
        for s in strs:
            sort_s = sorted(s)
            key = tuple(sort_s)
            if key not in word_hash:
                word_hash[key] = []
            word_hash[key].append(s)
        return list(word_hash.values())   
            

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Helper function to sort inner elements for reliable testing
    def normalize(result):
        return sorted([sorted(group) for group in result])
    
    # Test 1: Standard mix
    input1 = ["eat","tea","tan","ate","nat","bat"]
    expected1 = [["bat"], ["nat","tan"], ["ate","eat","tea"]]
    assert normalize(sol.groupAnagrams(input1)) == normalize(expected1), "Failed Test 1"
    
    # Test 2: Single Empty String
    assert sol.groupAnagrams([""]) == [[""]], "Failed Test 2"
    
    # Test 3: Single Character
    assert sol.groupAnagrams(["a"]) == [["a"]], "Failed Test 3"
    
    print("✨ Spectacular! Your anagram grouping logic cleanly passed the Turing suite.")
