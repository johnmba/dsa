
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        # TODO: Implement dynamic boundary adjustments here
        pass

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard square matrix
    m1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    assert sol.spiralOrder(m1) == [1, 2, 3, 6, 9, 8, 7, 4, 5], "Failed Test 1"
    
    # Test 2: Rectangular matrix (More columns than rows)
    m2 = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9,10,11,12]
    ]
    assert sol.spiralOrder(m2) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7], "Failed Test 2"
    
    # Test 3: Single row matrix edge case
    m3 = [[1, 2, 3, 4]]
    assert sol.spiralOrder(m3) == [1, 2, 3, 4], "Failed Test 3"
    
    print("✨ Spectacular! Your spiral matrix navigation engine successfully passed the Turing suite.")
