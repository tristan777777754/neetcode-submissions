# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # step 1 - seperate half - fast and slow 
    
        slow = head 
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next 
            fast = fast.next.next 
        
        second = slow.next # bottom half 
        slow.next = None # seperate 

        # step 2 - reverse second
        curr = second 
        prev = None 

        while curr:
            next_node = curr.next 
            curr.next = prev 
            prev = curr 
            curr = next_node 

        # step 3 - merge 

        list1 = head 
        list2 = prev

        while list2:
            tmp1 = list1.next
            tmp2 = list2.next 
            list1.next = list2
            list2.next = tmp1
            list1 = tmp1
            list2 = tmp2




