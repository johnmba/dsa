
# =====================================================================
# EXAMPLE TRACE MOCK: 
# arr = ["4", "1", "3", "2"], x = 5
# Swapping "1" and "3" results in ["4", "3", "1", "2"]
# Sum of first two elements: 4 + 3 = 7 (No match)
# Swapping "4" and "3" results in ["3", "1", "4", "2"]
# Sum of first two elements: 3 + 1 = 4 (No match)
# Swapping "1" and "2" results in ["4", "2", "3", "1"]
# Sum of first two elements: 4 + 2 = 6 (No match)
# Swapping "3" and "1" results in ["4", "1", "3", "2"] -> Wait, look at "3" and "2"!
# Swapping "4" and "3" results in ["3", "1", "4", "2"] -> What if we swap "4" and "2"? -> ["2", "1", "3", "4"] -> 2 + 1 = 3
# Let's think: Can we swap "3" and "4"? ["3", "1", "4", "2"] -> 3 + 1 = 4
# Can we swap "1" and "2"? ["4", "2", "3", "1"] -> 4 + 2 = 6
# Can we find any swap for 5? If we swap "3" and "1": ["4", "3", "1", "2"] -> 4 + 3 = 7.
# What if we swap "4" and "1"? ["1", "4", "3", "2"] -> 1 + 4 = 5. MATCH FOUND! Return True.
# =====================================================================

class Solution:
    def canSwapToTarget(self, arr: list[str], x: int) -> bool:
        # TODO: Implement your double-pointer tracking logic here
        
        if len(arr) < 2:
            return False

        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                
                arr[i], arr[j] = arr[j], arr[i]
            # if arr[0] + arr[1] == x:
            # needs to convert string to int for mathematical operation
            
                if int(arr[0]) + int(arr[1]) == x:
                    return True
                arr[i], arr[j] = arr[j], arr[i]
                
        return False
                

# 🧪 AUTOMATED PLATFORM TEST ENVIRONMENT
if __name__ == "__main__":
    sol = Solution()
    
    # Test case 1: Successful swap match ("4" and "1")
    assert sol.canSwapToTarget(["4", "1", "3", "2"], 5) is True, "Failed Test 1"
    
    # Test case 2: Impossible configuration
    assert sol.canSwapToTarget(["1", "1", "1"], 10) is False, "Failed Test 2"
    
    print("✨ Outstanding! Your Turing-style loop structure ran perfectly.")
