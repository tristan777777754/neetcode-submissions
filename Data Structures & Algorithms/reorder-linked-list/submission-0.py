# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head 
        fast = head 

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next 
        

        second = slow.next 
        slow.next = None

        curr = second 
        prev= None 

        while curr:
            next_node = curr.next 
            curr.next = prev 
            prev = curr 
            curr = next_node
        
        first_l = head 
        second_l = prev

        while second_l:

            t1 = first_l.next 
            t2 = second_l.next

            first_l.next = second_l
            second_l.next = t1

            first_l = t1
            second_l = t2
            
















