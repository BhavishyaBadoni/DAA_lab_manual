# red_black_tree_insertion.py
# Simple Red Black Tree insertion demonstration

class Node:
    def __init__(self, value):
        self.value = value
        self.color = 'red'
        self.left = None
        self.right = None
        self.parent = None

# Left rotate the tree around node x
def left_rotate(root, x):
    y = x.right
    x.right = y.left
    if y.left is not None:
        y.left.parent = x
    y.parent = x.parent
    if x.parent is None:
        root = y
    elif x == x.parent.left:
        x.parent.left = y
    else:
        x.parent.right = y
    y.left = x
    x.parent = y
    return root

# Right rotate the tree around node x
def right_rotate(root, x):
    y = x.left
    x.left = y.right
    if y.right is not None:
        y.right.parent = x
    y.parent = x.parent
    if x.parent is None:
        root = y
    elif x == x.parent.right:
        x.parent.right = y
    else:
        x.parent.left = y
    y.right = x
    x.parent = y
    return root

# Fix the red-black tree after insertion
def insert_fixup(root, z):
    while z.parent is not None and z.parent.color == 'red':
        if z.parent == z.parent.parent.left:
            y = z.parent.parent.right
            if y is not None and y.color == 'red':
                z.parent.color = 'black'
                y.color = 'black'
                z.parent.parent.color = 'red'
                z = z.parent.parent
            else:
                if z == z.parent.right:
                    z = z.parent
                    root = left_rotate(root, z)
                z.parent.color = 'black'
                z.parent.parent.color = 'red'
                root = right_rotate(root, z.parent.parent)
        else:
            y = z.parent.parent.left
            if y is not None and y.color == 'red':
                z.parent.color = 'black'
                y.color = 'black'
                z.parent.parent.color = 'red'
                z = z.parent.parent
            else:
                if z == z.parent.left:
                    z = z.parent
                    root = right_rotate(root, z)
                z.parent.color = 'black'
                z.parent.parent.color = 'red'
                root = left_rotate(root, z.parent.parent)
    root.color = 'black'
    return root

# Insert a new value into the red-black tree
def rb_insert(root, value):
    z = Node(value)
    y = None
    x = root

    while x is not None:
        y = x
        if z.value < x.value:
            x = x.left
        else:
            x = x.right

    z.parent = y
    if y is None:
        root = z
    elif z.value < y.value:
        y.left = z
    else:
        y.right = z

    return insert_fixup(root, z)

# Inorder traversal to display values with colors
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.value, "(", root.color, ")")
        inorder(root.right)

values = [10, 20, 30, 15, 25, 5]
root = None
for value in values:
    root = rb_insert(root, value)

print("Inserted values:", values)
print("Inorder traversal of Red Black Tree:")
inorder(root)
