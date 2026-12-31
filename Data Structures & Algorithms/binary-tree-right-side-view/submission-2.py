# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        q = deque()
        q.append(root)
        ans = []
        while q:
            for _ in range(len(q)-1):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            rightmost = q.popleft()
            ans.append(rightmost.val)
            if rightmost.left:
                q.append(rightmost.left)
            if rightmost.right:
                q.append(rightmost.right)
                #get rid of the other elements
            #process node
            #append children
            #go to the next node in the queue
        return ans
