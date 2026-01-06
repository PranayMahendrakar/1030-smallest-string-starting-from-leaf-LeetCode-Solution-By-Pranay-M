class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        self.result = None
        
        def dfs(node, path):
            if not node:
                return
            path = chr(ord('a') + node.val) + path
            if not node.left and not node.right:
                if self.result is None or path < self.result:
                    self.result = path
                return
            dfs(node.left, path)
            dfs(node.right, path)
        
        dfs(root, "")
        return self.result