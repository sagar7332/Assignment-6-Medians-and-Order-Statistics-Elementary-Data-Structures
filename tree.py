class TreeNode:
    def __init__(self, value):
        self.value = value
        self.children = []

    def add_child(self, node):
        self.children.append(node)

    def display(self, level=0):
        print(" " * level * 2 + str(self.value))
        for child in self.children:
            child.display(level + 1)


if __name__ == "__main__":
    root = TreeNode("Root")
    child1 = TreeNode("Child1")
    child2 = TreeNode("Child2")
    root.add_child(child1)
    root.add_child(child2)
    child1.add_child(TreeNode("Grandchild1"))
    root.display()
