
class Solution:
    def arrayPairSum(self, nums: list[int]) -> int:
        # TODO: Follow Turing rules. Write your trace mock and comments first!
        pass

if __name__ == "__main__":
    sol = Solution()
    # Test 1: Pairs (1, 2) and (3, 4) -> min(1,2) + min(3,4) = 1 + 3 = 4
    assert sol.arrayPairSum([1, 4, 3, 2]) == 4, "Failed Test 1"
    # Test 2: Pairs (1, 2), (2, 5), (6, 6) -> 1 + 2 + 6 = 9
    assert sol.arrayPairSum([6, 2, 6, 5, 1, 2]) == 9, "Failed Test 2"
    print("✨ Pattern 2 Passed!")
