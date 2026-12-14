class Solution:
    def constructMaximumBinaryTree(self, nums: List[int]) -> Optional[TreeNode]:

        def build(left, right):

            if left > right:
                return None

            # Find index of maximum value
            max_index = left

            for i in range(left + 1, right + 1):
                if nums[i] > nums[max_index]:
                    max_index = i

            # Create root
            root = TreeNode(nums[max_index])

            # Build left subtree
            root.left = build(left, max_index - 1)

            # Build right subtree
            root.right = build(max_index + 1, right)

            return root

        return build(0, len(nums) - 1)
