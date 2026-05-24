
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # TODO: Implement your interval sorting and merging logic here
        
        intervals.sort(key = lambda x: x[0])
        
        merge_list = [intervals[0]]
        
        for current in intervals[1:]:
            merged = merge_list[-1]
            last_merged_end = merged[-1]
            if current[0] <= last_merged_end:
                merged[1] = max(last_merged_end, current[1])
            else:
               merge_list.append(current)
        print(merge_list)
            
        return merge_list 

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard overlapping blocks
    assert sol.merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]], "Failed Test 1"
    
    # Test 2: Touching boundaries
    assert sol.merge([[1,4],[4,5]]) == [[1,5]], "Failed Test 2"
    
    # Test 3: Fully engulfed interval
    assert sol.merge([[1,5],[2,4]]) == [[1,5]], "Failed Test 3"
    
    # Test 4: Single interval
    assert sol.merge([[1,3]]) == [[1,3]], "Failed Test 4"
    
    print("✨ Fantastic! Your interval merging engine safely cleared the Turing suite.")
