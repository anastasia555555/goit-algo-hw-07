class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)


def find_max(node):
    if node is None:
        return None

    current = node
    while current.right:
        current = current.right
    return current.value


def find_min(node):
    if node is None:
        return None

    current = node
    while current.left:
        current = current.left
    return current.value


def sum_values(node):
    if node is None:
        return 0

    return node.value + sum_values(node.left) + sum_values(node.right)


bst = BinarySearchTree()
for value in [10, 5, 15, 3, 7, 12, 18, 22]:
    bst.insert(value)

print("Максимальне значення:", find_max(bst.root))
print("Мінімальне значення:", find_min(bst.root))
print("Сума всіх значень:", sum_values(bst.root))
