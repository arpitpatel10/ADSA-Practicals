
# Practical 2(b): Threaded Binary Search Tree

class ThreadedNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

        # True -> Right pointer is a thread
        # False -> Right pointer is a child
        self.rightThread = False


class ThreadedBST:
    def __init__(self):
        self.root = None

    # Insertion
    def insert(self, data):
        new_node = ThreadedNode(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:

            if data < current.data:

                if current.left is None:
                    new_node.right = current
                    new_node.rightThread = True

                    current.left = new_node
                    return

                else:
                    current = current.left

            elif data > current.data:

                if current.right is None or current.rightThread:

                    new_node.right = current.right
                    new_node.rightThread = current.rightThread

                    current.right = new_node
                    current.rightThread = False

                    return

                else:
                    current = current.right

            else:
                print("Duplicate value not allowed")
                return

    # Find Leftmost Node
    def leftmost(self, node):

        if node is None:
            return None

        while node.left is not None:
            node = node.left

        return node

    # Threaded Inorder Traversal
    def inorder(self):

        current = self.leftmost(self.root)

        while current is not None:

            print(current.data, end=" ")

            if current.rightThread:
                current = current.right

            else:
                current = self.leftmost(current.right)


# Main Program

print("Name: ARPIT VINODCHANDRA PATEL")
print("Enrollment: 26PG030204")

tree = ThreadedBST()

values = [50, 30, 70, 20, 40, 60, 80]

# Insert values
for value in values:
    tree.insert(value)

# Inorder Traversal
print("\nRight Threaded BST Inorder Traversal:")

tree.inorder()

print("\n")
