class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:

        if not inorder:
            return None

        root = TreeNode(postorder[-1])

        middle = inorder.index(postorder[-1])

        root.left = self.buildTree(
            inorder[:middle],
            postorder[:middle]
        )

        root.right = self.buildTree(
            inorder[middle + 1:],
            postorder[middle:-1]
        )

        return root
