class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        p = dummy
        while p.next and p.next.next:
            if p.next.val == p.next.next.val:
                x = p.next.val
                while p.next and p.next.val == x:
                    p.next = p.next.next
            else:
                p = p.next
        return dummy.next