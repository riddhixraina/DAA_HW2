"""
Problem 4: BST with Floor and Ceiling
Binary Search Tree with floor and ceil operations in O(h) time.
"""


class Node:
    """BST node with key, left, right, and parent pointers."""

    def __init__(self, key, parent=None):
        self.key = key
        self.left = None
        self.right = None
        self.parent = parent


class BinarySearchTree:
    """
    BST supporting insert, delete, query, floor, and ceil.
    Duplicate keys are allowed (inserted in right subtree).
    """

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Insert key into BST. Returns the new Node. O(h) time."""
        if self.root is None:
            self.root = Node(key)
            return self.root

        node = self.root
        parent = None
        while node is not None:
            parent = node
            if key < node.key:
                node = node.left
            else:
                # Duplicates go to the right
                node = node.right

        new_node = Node(key, parent)
        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        return new_node

    def query(self, key):
        """Return Node with given key. Raises ValueError if not found. O(h) time."""
        node = self._find_node(key)
        if node is None:
            raise ValueError(f"Key {key} not found")
        return node

    def _find_node(self, key):
        """Return Node with key or None."""
        node = self.root
        while node is not None and node.key != key:
            if key < node.key:
                node = node.left
            else:
                node = node.right
        return node

    def delete(self, node):
        """Remove the given Node from the BST. O(h) time."""
        if node.left is None and node.right is None:
            self._replace_node(node, None)
        elif node.left is None:
            self._replace_node(node, node.right)
        elif node.right is None:
            self._replace_node(node, node.left)
        else:
            # Two children: replace with successor (min of right subtree)
            succ = self._min_node(node.right)
            node.key = succ.key
            self.delete(succ)

    def _replace_node(self, node, replacement):
        """Replace node with replacement in the tree."""
        if node.parent is None:
            self.root = replacement
        elif node == node.parent.left:
            node.parent.left = replacement
        else:
            node.parent.right = replacement
        if replacement is not None:
            replacement.parent = node.parent

    def _min_node(self, node):
        """Return the node with minimum key in subtree rooted at node."""
        while node.left is not None:
            node = node.left
        return node

    def _max_node(self, node):
        """Return the node with maximum key in subtree rooted at node."""
        while node.right is not None:
            node = node.right
        return node

    def floor(self, key):
        """
        Return Node with largest key <= key.
        Raises ValueError if no such key exists (all keys > key).
        O(h) time.
        """
        node = self.root
        best = None  # Best candidate so far (largest key <= key)
        while node is not None:
            if node.key == key:
                return node
            if node.key < key:
                best = node
                node = node.right
            else:
                node = node.left
        if best is None:
            raise ValueError(f"No floor for key {key}")
        return best

    def ceil(self, key):
        """
        Return Node with smallest key >= key.
        Raises ValueError if no such key exists (all keys < key).
        O(h) time.
        """
        node = self.root
        best = None  # Best candidate so far (smallest key >= key)
        while node is not None:
            if node.key == key:
                return node
            if node.key > key:
                best = node
                node = node.left
            else:
                node = node.right
        if best is None:
            raise ValueError(f"No ceil for key {key}")
        return best
