
class Solution:
    def minElementsForBudget(self, products: list[int], budget: int) -> int:
        # TODO: Follow Turing rules. Write your trace mock and comments first!
        pass

if __name__ == "__main__":
    sol = Solution()
    # Test 1: Pick 10 and 5 to hit 12 -> 2 elements
    assert sol.minElementsForBudget([1, 5, 2, 10], 12) == 2, "Failed Test 1"
    # Test 2: Sum of all is 6, budget is 10 -> Impossible (-1)
    assert sol.minElementsForBudget([1, 2, 3], 10) == -1, "Failed Test 2"
    print("✨ Pattern 3 Passed!")
