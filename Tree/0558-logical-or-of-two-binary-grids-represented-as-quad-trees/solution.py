class Solution:
    def intersect(self, quadTree1: 'Node', quadTree2: 'Node') -> 'Node':

        # If either node is a leaf with value True,
        # the result is definitely True.
        if quadTree1.isLeaf and quadTree1.val:
            return Node(True, True)

        if quadTree2.isLeaf and quadTree2.val:
            return Node(True, True)

        # If quadTree1 is a leaf with value False,
        # the result is just quadTree2.
        if quadTree1.isLeaf:
            return quadTree2

        # If quadTree2 is a leaf with value False,
        # the result is just quadTree1.
        if quadTree2.isLeaf:
            return quadTree1

        # Both nodes are non-leaf nodes.
        topLeft = self.intersect(
            quadTree1.topLeft,
            quadTree2.topLeft
        )

        topRight = self.intersect(
            quadTree1.topRight,
            quadTree2.topRight
        )

        bottomLeft = self.intersect(
            quadTree1.bottomLeft,
            quadTree2.bottomLeft
        )

        bottomRight = self.intersect(
            quadTree1.bottomRight,
            quadTree2.bottomRight
        )

        # If all four children are leaves with the same value,
        # merge them into one leaf.
        if (
            topLeft.isLeaf and
            topRight.isLeaf and
            bottomLeft.isLeaf and
            bottomRight.isLeaf and
            topLeft.val == topRight.val == bottomLeft.val == bottomRight.val
        ):
            return Node(topLeft.val, True)

        # Otherwise, keep this as an internal node.
        return Node(
            True,
            False,
            topLeft,
            topRight,
            bottomLeft,
            bottomRight
        )
