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
            if node.val < threshold:
                #failed so we keep searching children and keep the threshold we failed to beat 
                dfs(node.left,threshold)
                dfs(node.right,threshold)
            else:
                #we've raised the bar so now we need to updatthe threshold
                ans+=1
                dfs(node.left,node.val)
                dfs(node.right,node.val)
        dfs(root,root.val)
        return ans