class Solution:
    def deleteDuplicates(self, h: Optional[ListNode]) -> Optional[ListNode]:
        p=h
        while p and p.next:
            if p.val==p.next.val:
                p.next=p.next.next
            else:
                p=p.next
        return h