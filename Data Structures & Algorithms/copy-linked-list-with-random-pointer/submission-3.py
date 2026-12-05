"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return None

        copy_head = Node(head.val)
        copy_dict = {None: None}
        copy_dict[head] = copy_head

        curr = head
        copy_curr = copy_head


        while curr:
            if curr.next not in copy_dict:
                copy_dict[curr.next] = Node(curr.next.val)

            if curr.random not in copy_dict:
                copy_dict[curr.random] = Node(curr.random.val)

            copy_curr.next = copy_dict[curr.next]
            copy_curr.random = copy_dict[curr.random]

            curr = curr.next
            copy_curr = copy_curr.next

        return copy_head



            
        
        return copy_head.next