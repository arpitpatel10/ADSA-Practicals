
# B+ TREE IMPLEMENTATION

class BPlusTreeNode:
    def __init__(self, leaf=False):
        self.leaf = leaf

        # Keys stored in node
        self.keys = []

        # Children for internal nodes
        self.children = []

        # Pointer to next leaf
        self.next = None


class BPlusTree:
    def __init__(self, order):
        self.root = BPlusTreeNode(True)
        self.order = order

    # SEARCH
    def search(self, key):
        node = self.root

        # Move down until leaf
        while not node.leaf:
            i = 0

            while i < len(node.keys) and key >= node.keys[i]:
                i += 1

            node = node.children[i]

        # Search in leaf
        if key in node.keys:
            return True

        return False

    # SPLIT CHILD
    def split_child(self, parent, index):
        child = parent.children[index]
        new_child = BPlusTreeNode(child.leaf)

        # LEAF NODE SPLIT
        if child.leaf:
            mid = len(child.keys) // 2

            # Move second half to new leaf
            new_child.keys = child.keys[mid:]

            # Keep first half
            child.keys = child.keys[:mid]

            # Link leaf nodes
            new_child.next = child.next
            child.next = new_child

            # First key of new leaf goes to parent
            parent.keys.insert(index, new_child.keys[0])

            # Add new child
            parent.children.insert(index + 1, new_child)

        # INTERNAL NODE SPLIT
        else:
            mid = len(child.keys) // 2
            middle_key = child.keys[mid]

            # Keys for new child
            new_child.keys = child.keys[mid + 1:]

            # Keep first keys
            child.keys = child.keys[:mid]

            # Children
            new_child.children = child.children[mid + 1:]
            child.children = child.children[:mid + 1]

            # Move middle key to parent
            parent.keys.insert(index, middle_key)
            parent.children.insert(index + 1, new_child)

    # INSERT
    def insert(self, key):
        root = self.root

        # Root is full
        if len(root.keys) == self.order - 1:
            new_root = BPlusTreeNode(False)

            self.root = new_root
            new_root.children.append(root)

            self.split_child(new_root, 0)
            self.insert_non_full(new_root, key)

        else:
            self.insert_non_full(root, key)

    # INSERT INTO NON-FULL NODE
    def insert_non_full(self, node, key):

        # LEAF
        if node.leaf:
            node.keys.append(key)
            node.keys.sort()

        # INTERNAL NODE
        else:
            i = len(node.keys) - 1

            while i >= 0 and key < node.keys[i]:
                i -= 1

            i += 1

            # Child is full
            if len(node.children[i].keys) == self.order - 1:
                self.split_child(node, i)

                if key >= node.keys[i]:
                    i += 1

            self.insert_non_full(node.children[i], key)

    # DISPLAY TREE STRUCTURE
    def display_tree(self, node=None, level=0):
        if node is None:
            node = self.root

        # Show internal/leaf node
        if node.leaf:
            print(" " * level + "Leaf " + str(node.keys))

        else:
            print(" " * level + "Internal " + str(node.keys))

            for child in node.children:
                self.display_tree(child, level + 1)

    # LEAF TRAVERSAL
    def leaf_traversal(self):
        node = self.root

        # Go to first leaf
        while not node.leaf:
            node = node.children[0]

        print("Leaf Traversal:")

        while node:
            print(node.keys, end=" -> ")
            node = node.next

        print("None")


# PROGRAM

print("=" * 50)
print("          B+ TREE")
print("=" * 50)

print("Name:ARPIT VINODCHANDRA PATEL")
print("Roll No.: 26PG030204")

# Order of B+ Tree
bplus = BPlusTree(4)

# Values to insert
values = [10, 20, 5, 6, 12, 30, 7, 17, 25, 40]

print("\nValues inserted:")
print(values)

# Insert
for value in values:
    bplus.insert(value)

# TREE STRUCTURE
print("\nB+ Tree Structure:")
bplus.display_tree()

# LEAF TRAVERSAL
print("\nB+ Tree Leaf Traversal:")
bplus.leaf_traversal()

# SEARCH
key = 25

print("\nSearching for:", key)

if bplus.search(key):
    print(key, "found in B+ Tree")

else:
    print(key, "not found in B+ Tree")
