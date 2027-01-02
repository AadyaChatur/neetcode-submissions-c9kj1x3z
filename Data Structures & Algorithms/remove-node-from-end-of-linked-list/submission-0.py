class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        if n == length:
            return head.next

        m = length - n - 1

        curr = head
        count = 0

        while curr:
            if count == m:
                curr.next = curr.next.next
                return head

            curr = curr.next
            count += 1

        return head