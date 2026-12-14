class Solution:
    def constructFromPrePost(
        self,
        preorder: List[int],
        postorder: List[int]
    ) -> Optional[TreeNode]:

        post_index = {value: i for i, value in enumerate(postorder)}

        def build(pre_left, pre_right, post_left, post_right):

            if pre_left > pre_right:
                return None

            # First element of preorder is the root
            root = TreeNode(preorder[pre_left])

            if pre_left == pre_right:
                return root

            # Next preorder element is the left subtree root
            left_root = preorder[pre_left + 1]

            # Find left root in postorder
            index = post_index[left_root]

            # Number of nodes in left subtree
            left_size = index - post_left + 1

            # Build left subtree
            root.left = build(
                pre_left + 1,
                pre_left + left_size,
                post_left,
                index
            )

            # Build right subtree
            root.right = build(
                pre_left + left_size + 1,
                pre_right,
                index + 1,
                post_right - 1
            )

            return root

        return build(
            0,
            len(preorder) - 1,
            0,
            len(postorder) - 1
        )
