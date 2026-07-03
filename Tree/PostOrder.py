def Post_Order_dfs(root):
    if root is None:
        return 
    
    dfs(root.left)
    dfs(root.right)
    print(root.val)