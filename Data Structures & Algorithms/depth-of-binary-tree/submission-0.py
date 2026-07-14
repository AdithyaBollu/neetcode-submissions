# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def depth(root, count=0):

            if root == None:
                return count
            return max(depth(root.right, count+1), depth(root.left, count+1))
        
        return depth(root)
