class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        
class BinarySearchTree:
    def __init__(self):
        self.root = None
        
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursively(self.root, key)
            
    def _insert_recursively(self, current_node, key):
        if key < current_node.val:
            if current_node.left is None:
                current_node.left = Node(key)
            else:
                self._insert_recursively(current_node.left, key)
        else:
            if current_node.right is None:
                current_node.right = Node(key)
            else:
                self._insert_recursively(current_node.right, key)
                
    def search(self, key):
        return self._search_recursively(self.root, key)
    
    def _search_recursively(self, current_node, key):
        if current_node is None:
            return False
        if current_node.val == key:
            return True
        elif key < current_node.val:
            return self._search_recursively(current_node.left, key)
        else:
            return self._search_recursively(current_node.right, key)
        
    def inorder_traversal(self):
        result = []
        self._inorder_recursively(self.root, result)
        return result
    
    def _inorder_recursively(self, current_node, result):
        if current_node is not None:
            self._inorder_recursively(current_node.left, result)
            result.append(current_node.val)
            self._inorder_recursively(current_node.right, result)
            
if __name__ == "__main__":
    bst = BinarySearchTree()
    values_to_insert = [55, 30, 70, 20, 45, 60, 80]
    for val in values_to_insert:
        bst.insert(val)
        
        print(f"Search 45: {'Found' if bst.search(45) else 'Not Found'}")
        print(f"Search 90: {'Found' if bst.search(90) else 'Not Found'}")
        print(f"Inorder Traversal: {bst.inorder_traversal()}")