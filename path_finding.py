from math import sqrt
import sys
from typing import Dict, List, Set, Tuple
from priority_queue import PriorityQueue
from graph_base_class import Edge

#start
# You do not need to change this class.  It is used as the return type for get_minimum_path
class RouteInfo:
    def __init__(self, 
                 route: List[Tuple[str, str]], # list of tuples of friendly names for the start and destination cities
                 route_ids: List[Tuple[int, int]], # list of tuples of ids for the start and destination cities
                 cost: int) -> None: # the total cost of the route from start to destination
        self.route = route
        self.route_ids = route_ids
        self.cost = cost

# TODO: Implement the methods on the PathFinder class using an underlying graph representation
# of your choice. Feel free to use your graph classes from the practice exercises; copy the appropriate
# files into your project and import the classes at the top of this file.
# NOTE: You can assume that graphs are directed
class PathFinder:
    def __init__(self) -> None:
        self.id_name=dict()
        self.name_id=dict()
        self.id_location=dict()
        self.location_id=dict()
        self.id_adjacent_nodes=dict()
        self.name_location=dict()

    # Gets a set of the ids of all nodes in the graph
    def get_nodes(self) -> Set[any]:
        return set(self.id_adjacent_nodes.keys())
    
    # Returns a set of the ids of nodes adjacent to the given node (i.e. there's an arc from the node to the neighbor)
    def get_neighbors(self, id:str) -> Set[any]:
        answer_set=set()
        for edges in self.id_adjacent_nodes[id]:
            answer_set.add(self.name_id[edges.finish])
        return answer_set

    def get_edges(self, id:int) -> Set[Edge]:
        return self.id_adjacent_nodes[id]

    # TODO: adds an edge to the graph, using a the id of the start node and id of the finish node
    # NOTE: You can assume that graphs are directed and do not have to add multiple edges here (extra edges should be added by the caller)
    def add_edge(self, start_id: int, finish_id:int , cost: float) -> None:
        self.id_adjacent_nodes[start_id].add(Edge(self.id_name[start_id], self.id_name[finish_id], cost))

    # TODO: adds a node to the graph, passing in the id, friendly name, and location of the node.
    # location is a tuple with the x and y coordinates of the location
    def add_node(self, id: int, name: str, location: Tuple[float, float]) -> None:
        self.id_name.setdefault(id, name)
        self.id_location.setdefault(id, location)
        self.name_id.setdefault(name, id)
        self.location_id.setdefault(location, id)
        self.id_adjacent_nodes.setdefault(id, set())
        self.name_location.setdefault(name,location)


    

    def calculate_triangular_distance(self, location1, location2):
        x_s=(location1[0]-location2[0])**2
        y_s=(location1[1]-location2[1])**2
        return sqrt(x_s+y_s)






    # TODO: calculates the minimum path using the id of the start city and id of the destination city, using A*
    # Returns a RouteInfo object that contains the edges for the route.  See RouteInfo above for attributes
    # Note: This implementation must use A* to get full credit. 
    def get_minimum_path(self, start_city_id: int, destination_id:int ) -> RouteInfo:
        all_nodes=self.get_nodes()
        visited_nodes_target=len(all_nodes)
        visited:Set=set()
        visited.add(start_city_id)
        path:List=list()
        path.append(start_city_id)
        edge_pq=PriorityQueue()
        edge_pq.enqueue(0, start_city_id)
        node_costs:Dict[int, int]=dict()
        for nodes in all_nodes:
            if nodes==start_city_id:
                node_costs.setdefault(nodes, 0)
            else:
                node_costs.setdefault(nodes, None)

        while(len(visited)<visited_nodes_target) and not edge_pq.is_empty():
            cur_node=edge_pq.dequeue()
            cur_cost=node_costs[cur_node]
            for neighbor_edge in self.get_edges(cur_node):
                if (neighbor_edge.finish not in visited) and (node_costs[neighbor_edge.finish]==None or cur_cost+neighbor_edge.weight<node_costs[neighbor_edge.finish]):
                    edge_pq.enqueue(neighbor_edge.weight+self.calculate_triangular_distance(self.name_location[neighbor_edge.finish], self.id_location[destination_id]), self.name_id[neighbor_edge.finish])
                    node_costs[neighbor_edge.finish]=cur_cost+neighbor_edge.weight
                    visited.add(cur_node)
                    path.append(cur_node)
            # print(f"current node: {cur_node}")
            # for pqo in edge_pq.heap[1:]:
            #     print(pqo)
            # print() w
        path_of_names=list()
        for i_d in path:
            path_of_names.append(self.id_name[i_d])

        return RouteInfo(self.list_to_route(path_of_names), self.list_to_route(path), node_costs[destination_id])

    def list_to_route(self, list_i):
        w_list=list()
        index=0
        while(index+1<=len(list_i)-1):
            w_list.append((list_i[index],list_i[index+1]))
            index+=1
        return w_list
    