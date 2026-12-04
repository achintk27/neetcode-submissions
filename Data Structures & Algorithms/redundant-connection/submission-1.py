class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        #redundant connection : an edge that creates a cycle
        #we will use union find to keep track of what nodes are connected , we dont need to know the exact order in which the nodes are corrected. just knowing they are connected is enough. 
        #we keep each node as its own group , when 2 nodes are connected we join the groups. What we do is return the root of the group. so when we are trying to make a connection between 2 nodes if they both return the same root it means both are already connected. 

        n = len(edges)

        # parent is a list. Initially, each node is its own group's root.
        # For n = 3: parent = [0, 1, 2, 3]. Index 0 is unused.
        parent = list(range(n+1))

        #size of each group
        size = [1] * (n+1)


        #Return the root of the group containing node.
        def find(node) :

            #if the node is not in its own group , then we find the root by follwing the parent 
            if parent[node] != node :

                parent[node] = find(parent[node])

            return parent[node]



        #join the 2 groups only if their roots are different 
        def union(a , b):
            root_a = find(a)
            root_b = find(b)


            #if the roots are the same , dont join as it becomes redundant 
            if root_a == root_b :
                return False 
            

             # Swap only the root variables so root_a names the larger group.
            if size[root_a] < size[root_b] :
                root_a , root_b = root_b , root_a
            
            #this line joins the groups: the smaller group's root
            # now points to the larger group's root.
            parent[root_b] = root_a 

            size[root_a] += size[root_b]
            return True 

        
        for a , b in edges:
            if not union(a , b) :
                return [a , b]
        
        return []




        