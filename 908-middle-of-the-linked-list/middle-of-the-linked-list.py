# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        cur=head
        count=1
        while cur and cur.next:
            count+=1
            cur=cur.next
        cur=head
        for i in range(count//2):
            cur=cur.next
        return cur