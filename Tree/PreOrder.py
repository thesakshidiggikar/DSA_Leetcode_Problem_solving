def Preorder_dfs(root):
    if root in None:
        return 
    
    print(root.val)
    dfs(root.left)
    dfs(root.right)