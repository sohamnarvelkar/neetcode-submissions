# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        r = []
        def walk(pointer, level):
            if not pointer: 
                return 
            if level == len(r): 
                r.append(pointer.val)
            walk(pointer.right, level + 1)
            walk(pointer.left, level + 1)
            
        walk(root, 0)
        return r