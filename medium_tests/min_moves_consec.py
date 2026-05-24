
class Solution:
    def minMovesConsecutive(self, arr: list[int]) -> int:
        # TODO: Follow Turing rules. Write your trace mock and comments first!
        pass

if __name__ == "__main__":
    sol = Solution()
    # Test 1: Already consecutive [4, 5, 6] -> Cost 0
    assert sol.minMovesConsecutive([5, 6, 4]) == 0, "Failed Test 1"
    # Test 2: Needs alignment. [1, 4, 10] -> consecutive slots could be [3, 4, 5] -> Cost: |1-3| + |4-4| + |10-5| = 2 + 0 + 5 = 7
    assert sol.minMovesConsecutive([1, 4, 10]) == 7, "Failed Test 2"
    print("✨ Pattern 1 Passed!")
