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

# problem 1: Inorder without recursion

def inorder(root):
    stack = []
    node = root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        print(node.value)
        node = node.right # node right ilk seferde none olur. Bu yüzden
                          # üstteki while node döngüsü çalışmaz, node stack.popdan
                          # üstteki değeri alır.SOnra right olur

inorder(root)