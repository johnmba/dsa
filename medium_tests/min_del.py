
from collections import Counter

class Solution:
    def minDeletionsToEqual(self, s: str) -> int:
        # TODO: Follow Turing rules. Write your trace mock and comments first!
        pass

if __name__ == "__main__":
    sol = Solution()
    # Test 1: "aabb" -> 'a':2, 'b':2. Already equal -> 0 deletions
    assert sol.minDeletionsToEqual("aabb") == 0, "Failed Test 1"
    # Test 2: "aaabb" -> 'a':3, 'b':2. Delete one 'a' to make both counts 2 -> 1 deletion
    assert sol.minDeletionsToEqual("aaabb") == 1, "Failed Test 2"
    print("✨ Pattern 4 Passed!")
