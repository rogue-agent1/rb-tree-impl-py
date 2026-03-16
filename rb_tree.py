"""Red-Black Tree — self-balancing BST with O(log n) operations."""
RED, BLACK = True, False

class Node:
    def __init__(self, key, color=RED):
        self.key = key; self.color = color
        self.left = self.right = self.parent = None

class RBTree:
    def __init__(self):
        self.NIL = Node(0, BLACK)
        self.root = self.NIL

    def _rotate_left(self, x):
        y = x.right; x.right = y.left
        if y.left != self.NIL: y.left.parent = x
        y.parent = x.parent
        if x.parent is None: self.root = y
        elif x == x.parent.left: x.parent.left = y
        else: x.parent.right = y
        y.left = x; x.parent = y

    def _rotate_right(self, x):
        y = x.left; x.left = y.right
        if y.right != self.NIL: y.right.parent = x
        y.parent = x.parent
        if x.parent is None: self.root = y
        elif x == x.parent.right: x.parent.right = y
        else: x.parent.left = y
        y.right = x; x.parent = y

    def insert(self, key):
        node = Node(key); node.left = node.right = self.NIL
        y = None; x = self.root
        while x != self.NIL:
            y = x; x = x.left if key < x.key else x.right
        node.parent = y
        if y is None: self.root = node
        elif key < y.key: y.left = node
        else: y.right = node
        self._fix_insert(node)

    def _fix_insert(self, k):
        while k.parent and k.parent.color == RED:
            if k.parent == k.parent.parent.right:
                u = k.parent.parent.left
                if u.color == RED:
                    u.color = k.parent.color = BLACK
                    k.parent.parent.color = RED; k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent; self._rotate_right(k)
                    k.parent.color = BLACK; k.parent.parent.color = RED
                    self._rotate_left(k.parent.parent)
            else:
                u = k.parent.parent.right
                if u.color == RED:
                    u.color = k.parent.color = BLACK
                    k.parent.parent.color = RED; k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent; self._rotate_left(k)
                    k.parent.color = BLACK; k.parent.parent.color = RED
                    self._rotate_right(k.parent.parent)
            if k == self.root: break
        self.root.color = BLACK

    def inorder(self, node=None):
        if node is None: node = self.root
        if node == self.NIL: return []
        return self.inorder(node.left) + [node.key] + self.inorder(node.right)

if __name__ == "__main__":
    tree = RBTree()
    for x in [7, 3, 18, 10, 22, 8, 11, 26, 2, 6]:
        tree.insert(x)
    result = tree.inorder()
    print(f"RB-Tree inorder: {result}")
    assert result == sorted(result)
    assert tree.root.color == BLACK
    print("All tests passed!")
