"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        cloned = {}
        q = [node]

        cloned[node] = Node(node.val)

        while len(q) > 0:
            n = q.pop(0)

            for temp_node in n.neighbors:
                if temp_node not in cloned:
                    cloned[temp_node] = Node(temp_node.val)
                    q.append(temp_node)
                
                cloned[n].neighbors.append(cloned[temp_node])
        
        return cloned[node]
                    
        