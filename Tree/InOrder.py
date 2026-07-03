def InOrder_dfs(root):
    if root is None:
        return  
    
    dfs(root.left)
    print(root.val)
    dfs(root.right)