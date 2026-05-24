
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # TODO: Implement single-pass fixed-gap pointer tracking here
        
        dummy = ListNode(0, head)
        right = dummy
        left = dummy
        
        for _ in range(n):
            right = right.next
        
        while right.next:
            right = right.next
            left = left.next
            
        left.next = left.next.next
           
        return dummy.next
        
        
        
# 🧪 LOCAL TURING TEST RUNNER
def list_to_array(head):
    arr = []
    while head:
        arr.append(head.val)
        head = head.next
    return arr

if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Standard removal from middle/end
    node5 = ListNode(5)
    node4 = ListNode(4, node5)
    node3 = ListNode(3, node4)
    node2 = ListNode(2, node3)
    node1 = ListNode(1, node2)
    res1 = sol.removeNthFromEnd(node1, 2)
    assert list_to_array(res1) == [1, 2, 3, 5], "Failed Test 1"
    
    # Test 2: Single node removal
    nodeX = ListNode(1)
    res2 = sol.removeNthFromEnd(nodeX, 1)
    assert list_to_array(res2) == [], "Failed Test 2"
    
    # Test 3: Removing the first node (Head removal edge case)
    nodeB = ListNode(2)
    nodeA = ListNode(1, nodeB)
    res3 = sol.removeNthFromEnd(nodeA, 2)
    assert list_to_array(res3) == [2], "Failed Test 3"
    
    print("✨ Sensational! Your single-pass reference deletion script cleared the Turing suite.")
