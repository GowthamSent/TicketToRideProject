from math import sqrt
import math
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
        # self.dictionary_r=dictionary_r #for testing purposes

# TODO: Implement the methods on the PathFinder class using an underlying graph representation
# of your choice. Feel free to use your graph classes from the practice exercises; copy the appropriate
# files into your project and import the classes at the top of this file.
# NOTE: You can assume that graphs are directed
class PathFinder:
    def __init__(self) -> None:
        self.id_name=dict()
        # self.name_id=dict()
        self.id_location=dict()
        # self.location_id=dict()
        self.id_adjacent_nodes=dict()
        # self.name_location=dict()

    # Gets a set of the ids of all nodes in the graph
    def get_nodes(self) -> Set[any]:
        return set(self.id_adjacent_nodes.keys())

    def get_edges(self, id:int) -> Set[Edge]:
        return self.id_adjacent_nodes[id]

    # TODO: adds an edge to the graph, using a the id of the start node and id of the finish node
    # NOTE: You can assume that graphs are directed and do not have to add multiple edges here (extra edges should be added by the caller)
    def add_edge(self, start_id: int, finish_id:int , cost: float) -> None:
        self.id_adjacent_nodes[start_id].add(Edge(start_id, finish_id, cost))

    # TODO: adds a node to the graph, passing in the id, friendly name, and location of the node.
    # location is a tuple with the x and y coordinates of the location
    def add_node(self, id: int, name: str, location: Tuple[float, float]) -> None:
        self.id_name.setdefault(id, name)
        self.id_location.setdefault(id, location)
        # self.name_id.setdefault(name, id)
        # self.location_id.setdefault(location, id)
        self.id_adjacent_nodes.setdefault(id, set())
        # self.name_location.setdefault(name,location)


    

    def calculate_triangular_distance(self, location1, location2):
        x_s=math.pow((location1[0]-location2[0]),2)
        y_s=math.pow((location1[1]-location2[1]),2)
        return sqrt(x_s+y_s)






    # TODO: calculates the minimum path using the id of the start city and id of the destination city, using A*
    # Returns a RouteInfo object that contains the edges for the route.  See RouteInfo above for attributes
    # Note: This implementation must use A* to get full credit. 
    def get_minimum_path(self, start_city_id: int, destination_id:int) -> RouteInfo:
        all_nodes=self.get_nodes()
        # visited_nodes_target=len(all_nodes)
        visited:Set=set()
        # visited.add(start_city_id)
        path=list()
        edge_pq=PriorityQueue()
        edge_pq.enqueue(0, start_city_id)
        node_costs:Dict[int, int]=dict()
        prev_node:Dict[int, int]=dict()
        for nodes in all_nodes:
            if nodes==start_city_id:
                node_costs.setdefault(nodes, 0)
            else:
                node_costs.setdefault(nodes, None)

        cur_node=None
        while(cur_node!=destination_id):
            cur_node=edge_pq.dequeue()
            cur_cost=node_costs[cur_node]
            for neighbor_edge in self.get_edges(cur_node):
                if (neighbor_edge.finish not in visited) and ((node_costs[neighbor_edge.finish]==None) or (cur_cost+neighbor_edge.weight<node_costs[neighbor_edge.finish])):
                    edge_pq.enqueue(cur_cost+neighbor_edge.weight+self.calculate_triangular_distance(self.id_location[neighbor_edge.finish], self.id_location[destination_id]), neighbor_edge.finish)
                    node_costs[neighbor_edge.finish]=cur_cost+neighbor_edge.weight
                    prev_node[neighbor_edge.finish]=cur_node

            visited.add(cur_node)
                    # if cur_node not in path:
                    #     path.append(cur_node)
            # print(f"visited: {visited}")
            # print(f"path: {path}")
            # print()

        # if cur_node==destination_id: #if cur_node==destination_id, we have reached destination! This means we have found shortest routes
        #     path.append(destination_id) #and we have to do it outside the while loop as the loop breaks immediately

            # print(f"current node: {cur_node}")
            # for pqo in edge_pq.heap[1:]:
            #     print(pqo)
            # print() w
        # path_of_names=dict()
        # for key, value in prev_node.items():
        #     path_of_names[self.id_name[key]]=self.id_name[value]
        # print(f"{start_city_id} to {destination_id}: ")
        # print(path_of_names)
        # print()
        id_final=self.dict_to_route(prev_node, start_city_id, destination_id)
        return RouteInfo([(self.id_name[start], self.id_name[finish]) for start, finish in id_final], id_final, node_costs[destination_id])

    def dict_to_route(self, dict_i, start, finish):
        route = list()
        while finish != start:
            route.append((finish, dict_i[finish]))
            finish = dict_i[finish]
        route.reverse()  # Reverse the list order
        return [(f, s) for s, f in route]  # Reverse the order of individual tuples

    # def dict_to_routes(self, dict_y):
    #     w_list=list()
    #     for w in dict_y.keys():
    #         w_list.append((w, dict_y[w]))
    #     return w_list
    
