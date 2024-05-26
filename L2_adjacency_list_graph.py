# from typing import Set, List, Dict
# from graph_base_class import Edge, GraphBaseClass


# # Implement Graph using an adjacency list as the underlying representation
# class AdjacencyListGraph(GraphBaseClass):

#     # if is_directed is true, this should be a directed graph.  If false, it's an undirected graph
#     # Make sure your implementation accounts for node order on an edge for directed and is neutral for undirected
#     # super sets a property self.is_directed to the parameter value
#     def __init__(self, is_directed:bool) -> None:
#         self.nodes:Dict=dict()
#         super().__init__(is_directed)
    
#     # Adds a node named "name" to the graph.
#     def add_node(self, name:any) -> None:
#         self.nodes.setdefault(name, set()) #if node is not in the graph space, add it with no nodes attached!  

#     # Removes the node named "name" and all arcs connected to it
#     def remove_node(self, name:any) -> None:
#         self.nodes.pop(name)
#         for edge_key in self.nodes.keys():
#             discard_element=None
#             for edge in self.nodes[edge_key]:
#                 if edge.finish==name:
#                     discard_element=edge
#                     break
#             if discard_element is not None:
#                 self.nodes[edge_key].remove(discard_element)
            

#     def print_adjacency_list(self):
#         for key in self.get_nodes():
#             print(f"connecting from {key}:")
#             for edges in self.nodes[key]:
#                 print(edges)
#             print("")
#         print("-----------------------------------------------------------------")

    
#     # Gets a set of the names of all nodes in the graph
#     def get_nodes(self) -> Set[any]:
#         return set(self.nodes.keys())

#     # Returns True if the node name1 is connected to the node name2 and False otherwise
#     def is_connected(self, name1:any, name2:any) -> bool:
#         if name1 in self.get_nodes():
#             for n in self.nodes[name1]:
#                 if n.finish==name2:
#                     return True
#             return False
#         return False #code accounts for directed or undirected graph.

#     # Adds an edge from node start to node finish with the weight specified
#     def add_edge(self, start:any, finish:any, weight:int) -> None:
#         self.nodes[start].add(Edge(start, finish, weight))
#         if not self.is_directed:
#             self.nodes[finish].add(Edge(finish, start, weight))

#     # Returns a set of the names of nodes adjacent to the given node (i.e. there's an arc from the node to the neighbor)
#     def get_neighbors(self, name:str) -> Set[any]:
#         answer_set=set()
#         for edges in self.nodes[name]:
#             answer_set.add(edges.finish)
#         return answer_set
    
#     # Gets a set of edges leading out of the given node
#     def get_edges(self, name:str) -> Set[Edge]:
#         return self.nodes[name]
