import networkx as nx
from networkx.algorithms.community import k_clique_communities

def incremental_k_clique(graph, threshold):
    """
    Incrementally apply k-clique community detection to find communities in a graph 
    that satisfy a specified size threshold. Communities larger than the threshold 
    are subdivided by recursively applying the k-clique algorithm with an increased value of k.

    Parameters:
        graph: The input graph on which to perform the community detection.
        threshold (int): The maximum allowable size for communities. Communities larger 
                         than this threshold will be added to the stack for further processing.

    Returns:
        final_communities (list): A list of communities, each represented as a set of nodes, 
                                  that meet the size threshold.
        summary (dict): A dictionary containing the following information:
            - "total_communities" (int): The total number of communities found.
            - "community_sizes" (list): A list of sizes for each community in the final result.
    """
    initial_k = 3  # Starting value for k in k-clique community detection
    final_communities = []  # List to store final communities that meet the size threshold
    subgraph_stack = [(graph, initial_k)]  # Stack to manage subgraphs and current k value

    while subgraph_stack:
        current_graph, current_k = subgraph_stack.pop()  # Get the current subgraph and k value
        communities = list(k_clique_communities(current_graph, k=current_k))  # Detect communities with the current k value

        for community in communities:
            if len(community) <= 1:  # Ignore single-member communities
                continue
            elif len(community) <= threshold:  # If community size is below the threshold, add it to the final list
                final_communities.append(community)
            else:
                # If the community is larger than the threshold, add it to the stack for further processing
                subgraph = current_graph.subgraph(community).copy()
                subgraph_stack.append((subgraph, current_k + 1))  # Increment k for further processing

    # Generate a summary of the results
    community_sizes = [len(community) for community in final_communities]
    summary = {
        "total_communities": len(final_communities),
        "community_sizes": community_sizes,
    }

    return final_communities, summary

# Example usage
communities, summary = incremental_k_clique(nx.karate_club_graph(), threshold=10)
print(f"Communities found: {communities}")
print(f"Total number of communities found: {summary['total_communities']}")
print(f"Community sizes: {summary['community_sizes']}")
