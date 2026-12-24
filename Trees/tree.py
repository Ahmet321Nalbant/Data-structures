class Node:
    def __init__(self, value):
        self.value = value
        self.right = None
        self.left = None

root = Node(50)
root.right = Node(70)
root.right.right = Node(80)
root.right.left = Node(60)
root.left = Node(30)
root.left.left = Node(20)
root.left.right = Node(40)

def inorder(node):
    if node == None:
        return
    inorder(node.left)
    print(node.value)
    inorder(node.right)

inorder(root)



def height(node):
    if node == None:
        return 0
    return 1 + max(height(node.right), height(node.left))

def count(node):
    if node is None:
        return 0
    return 1 + count(node.left) + count(node.right)

def insert(node, value):
    if node == None:
        return Node(value)
    if value > node.value:
        node.right = insert(node.right, value)
    else:
        node.left = insert(node.left, value)
    return node

