
#Maximum Network Saving Problem - Graph Theory Solution




def maximum_saving(input_network: str) -> int:


    rows = input_network.strip().splitlines()
    matrix = [row.split(",") for row in rows]
    n = len(matrix)  # Number of nodes in the network
    
    print(f"Step 1: Parsed {n} nodes from input network")
   
    edges = []
    total_cost = 0
    edges_for_mst = [] 
    
    for i in range(n):
        for j in range(i + 1, n):  
            if j < len(matrix[i]) and matrix[i][j] != "-":
                weight = int(matrix[i][j])
                edges.append((weight, i, j))
                total_cost += weight
                edges_for_mst.append((weight, i, j))
            # For MST: also check lower triangle if upper is missing
            # This handles cases where the input matrix might not be perfectly symmetric
            elif i < len(matrix[j]) and matrix[j][i] != "-":
                weight = int(matrix[j][i])
                edges_for_mst.append((weight, i, j))  # Include for MST but don't count in total
    
    # Use edges_for_mst for Kruskal's algorithm (contains all available edges)
    edges = edges_for_mst
    
    print(f"Step 2: Found {len(edges)} edges with total cost: {total_cost}")
    
    parent = list(range(n))  # Initially, each node is its own parent
    rank = [0] * n  # Initially, all trees have rank 0
    
    def find(x):
        """
        Find the root of the set containing x with path compression.
        Path compression: Make all nodes point directly to root for efficiency.
        
        Args:
            x: Node to find root for
            
        Returns:
            Root node of the set containing x
        """
        if parent[x] != x:
            parent[x] = find(parent[x])  # Path compression: point directly to root
        return parent[x]
    
    def union(x, y):
        """
        Union two sets containing x and y using union by rank.
        Union by rank: Attach smaller tree under root of larger tree.
        
        Args:
            x: First node
            y: Second node
            
        Returns:
            True if union was successful (nodes were in different sets)
            False if nodes were already in the same set (would create cycle)
        """
        root_x = find(x)
        root_y = find(y)
        
        if root_x == root_y:
            return False
        
        # Union by rank: attach smaller tree under larger tree's root
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
           
            parent[root_y] = root_x
            rank[root_x] += 1
        
        return True  # Union successful
    
    print("Step 3: Initialized Union-Find data structure")
    
    
    edges.sort() 
    mst_cost = 0
    edges_used = 0
    mst_edges = []  # Track edges in MST for visualization
    
    print("Step 4: Running Kruskal's algorithm to find MST...")
    
    for weight, u, v in edges:
        # Try to add this edge to MST
        if union(u, v):  # If it doesn't create a cycle
            mst_cost += weight
            edges_used += 1
            mst_edges.append((u, v, weight))
            print(f"  Added edge ({u}, {v}) with weight {weight} to MST")
            
            # Optimization: A tree with n nodes needs exactly (n-1) edges
            if edges_used == n - 1:
                print(f"  MST complete! Found {edges_used} edges (need {n-1} for {n} nodes)")
                break
    
    
    maximum_saving = total_cost - mst_cost
    
    print(f"\nStep 5: Calculating maximum saving...")
    print(f"  Total cost (all edges): {total_cost}")
    print(f"  MST cost (optimal connection): {mst_cost}")
    print(f"  Maximum saving: {maximum_saving}")
    print(f"\nMST edges: {mst_edges}")
    
    return maximum_saving


# ============================================================================
# EXAMPLE USAGE
# ============================================================================
if __name__ == "__main__":

    input_network = """-,14,10,19,-,-,-
14,-,15,-,18,-,-
10,-,-,26,-,29,-
19,15,26,-,16,17,21
-,18,-,16,-,-,9
-,-,29,17,-,-,25
-,-,-,21,9,25,-"""
    
    print("=" * 70)
    print("MAXIMUM NETWORK SAVING PROBLEM")
    print("=" * 70)
    print("\nInput Network (Adjacency Matrix):")
    print(input_network)
    print("\n" + "=" * 70)
    print("SOLUTION PROCESS:")
    print("=" * 70 + "\n")
    
    result = maximum_saving(input_network)
    
    print("\n" + "=" * 70)
    print(f"FINAL RESULT: Maximum Saving = {result}")
    print("=" * 70)

