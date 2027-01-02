# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head or not head.next: # Checks for empty or single node linked list 
            return

        #count the length of the list and the mid point of the list 
        curr = head              
        length = 0
        while curr:
            length += 1
            curr = curr.next

        mid = (length+1) //2

        # creating first half and second half of the list pushing the second half onto a stack and the first half is getting disconnected
        stack =[]
        curr = head 

        for _ in range(mid-1):
            curr = curr.next
        second = curr.next
        curr.next = None

        while second:
            stack.append(second)
            second = second.next 

        # The rearranging of the list 
        curr = head
        while stack:
            temp = curr.next
            curr.next = stack.pop()
            curr.next.next = temp
            curr = curr.next.next 

        
