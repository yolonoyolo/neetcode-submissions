# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 0
        #contract: return the number of good nodes beneath me
        def dfs(node,threshold):
            nonlocal ans
            if not node:
                return
            if node.val >= threshold:
                ans+=1
            
            #we've raised the bar so now we need to updatthe threshold
            threshold = max(threshold,node.val)
            dfs(node.left,threshold)
            dfs(node.right,threshold)
        dfs(root,root.val)
        return ans