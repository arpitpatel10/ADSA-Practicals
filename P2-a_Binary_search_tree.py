
# Practical 2(a): Binary Search Tree (BST)

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert operation
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # Search operation
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Find minimum value
    def minimum(self, root):
        current = root

        while current.left is not None:
            current = current.left

        return current

    # Delete operation
    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Node has no child
            if root.left is None and root.right is None:
                return None

            # Node has only right child
            elif root.left is None:
                return root.right

            # Node has only left child
            elif root.right is None:
                return root.left

            # Node has two children
            temp = self.minimum(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # Inorder Traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")

    # Preorder Traversal
    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Postorder Traversal
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # Count total nodes
    def count_nodes(self, root):
        if root is None:
            return 0

        return (1 + self.count_nodes(root.left)
                + self.count_nodes(root.right))


# Main Program

print("====================================")
print("Name: ARPIT VINODCHANDRA PATEL")
print("Enrollment: 26PG030204")
print("Practical 2(a): Binary Search Tree")
print("====================================")

bst = BST()

# Values to insert
values = [50, 30, 70, 20, 40, 60, 80]

# Insert all values
for value in values:
    bst.root = bst.insert(bst.root, value)

# Verify insertion
print("\nTotal Nodes Inserted:", bst.count_nodes(bst.root))

# Inorder Traversal
print("\nInorder Traversal:")
bst.inorder(bst.root)

# Preorder Traversal
print("\n\nPreorder Traversal:")
bst.preorder(bst.root)

# Postorder Traversal
print("\n\nPostorder Traversal:")
bst.postorder(bst.root)

# Search operation
key = 40

print("\n\nSearching for:", key)

if bst.search(bst.root, key):
    print("Element found")
else:
    print("Element not found")

# Delete operation
delete_value = 30

print("\n\nBefore deletion:")
bst.inorder(bst.root)

bst.root = bst.delete(bst.root, delete_value)

print("\n\nAfter deleting", delete_value, ":")
bst.inorder(bst.root)

print("\n\nTotal Nodes After Deletion:",
      bst.count_nodes(bst.root))

print("\n====================================")
print("Program Executed Successfully!")
print("====================================")
