class TreeNode:
    def __init__(self,val):
        self.val=val 
        self.left=None 
        self.right=None 


class Solution:
    def preorderTraversal(root):
        if root is None:
            return []
        
        left= self.preorderTraversal(root.left)
        right= self.preorderTraversal(root.right)

        return [root.val]+left+right
    
