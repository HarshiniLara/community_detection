import networkx as nx
from networkx.algorithms.community import louvain_communities

def iterative_louvain(graph, threshold):
    """
    Apply iterative Louvain community detection to find communities in a graph 
    that satisfy a specified size threshold. Communities larger than the threshold 
    are subdivided further by iteratively applying the Louvain algorithm until 
    they meet the threshold.

    Parameters:
        graph: The input graph on which to run the community detection.
        threshold (int): The maximum allowable size for communities. Communities larger 
                         than this size will be subdivided recursively.

    Returns:
        final_communities (list): A list of communities, each represented as a set of nodes, 
                                  that satisfy the size threshold.
        summary (dict): A dictionary containing the following information:
            - "total_communities" (int): The total number of communities found.
            - "community_sizes" (list): A list of sizes for each community in the final result.
    """
    final_communities = []
    subgraph_stack = [graph]  # Stack to manage the subgraphs to be processed

    while subgraph_stack:
        current_graph = subgraph_stack.pop()  # Get the current subgraph to process
        communities = louvain_communities(current_graph, resolution=1)  # Detect communities using the Louvain algorithm

        for community in communities:
            if len(community) <= 1:  # Ignore communities with only one node
                continue
            if len(community) <= threshold:  # If the community size is below the threshold, add it to the final list
                final_communities.append(community)
            else:
                # If the community is larger than the threshold, add it to the stack for further subdivision
                subgraph_stack.append(current_graph.subgraph(community).copy())

    # Generate a summary of the results
    community_sizes = [len(community) for community in final_communities]
    summary = {
        "total_communities": len(final_communities),
        "community_sizes": community_sizes,
    }

    return final_communities, summary

# Example usage
communities, summary = iterative_louvain(nx.karate_club_graph(), 10)
print(f"Communities found: {communities}")
print(f"Total number of communities found: {summary['total_communities']}")
print(f"Community sizes: {summary['community_sizes']}")
