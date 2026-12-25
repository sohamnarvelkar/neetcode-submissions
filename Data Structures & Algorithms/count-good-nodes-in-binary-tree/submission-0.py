# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            if not node:
                return 0
            r = 1 if node.val >= maxVal else 0
            maxVal = max(maxVal, node.val)
            r += dfs(node.right, maxVal)
            r += dfs(node.left, maxVal)
            return r
        return dfs(root, root.val)