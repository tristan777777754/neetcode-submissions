# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head 
        prev = None 

        while curr is not None:
            # reverse the link 
            # None <- 0 - 1 (next_node) - 2
            next_node = curr.next 
            curr.next = prev #　stored 1 in previoust step, now we can update new direction 
            prev = curr 
            curr = next_node #　address node 1 in next step 
        return prev
     

            




        