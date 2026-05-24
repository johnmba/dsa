
# Definition for a singly-linked list node.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        # TODO: Implement O(N) time and O(1) space pointer tracking here
        if not head:
            return False
        
        slow = head
        fast = head
        
        while fast and fast.next:
            
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True
        return False  

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Setup Test 1: List with a cycle (3 -> 2 -> 0 -> -4 -> loops back to 2)
    node1 = ListNode(3)
    node2 = ListNode(2)
    node3 = ListNode(0)
    node4 = ListNode(-4)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node2  # Creates the loop
    assert sol.hasCycle(node1) is True, "Failed Test 1"
    
    # Setup Test 2: Normal list without a cycle (1 -> 2 -> None)
    nodeA = ListNode(1)
    nodeB = ListNode(2)
    nodeA.next = nodeB
    assert sol.hasCycle(nodeA) is False, "Failed Test 2"
    
    # Setup Test 3: Edge Case - Single Node with no cycle
    nodeX = ListNode(1)
    assert sol.hasCycle(nodeX) is False, "Failed Test 3"
    
    print("✨ Sensational! Your fast and slow tracking pointers passed the Turing suite.")
