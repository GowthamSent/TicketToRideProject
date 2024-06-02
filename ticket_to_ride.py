import json
import math
from typing import List, Set, Tuple, Dict
from path_finding import PathFinder, RouteInfo 


class TicketToRide:
    def __init__(self) -> None:
        self.path_finder = PathFinder()
        self.name_id=dict()
        self._load_map_data()
        

    def get_minimum_path_for_ticket(self, start: int, finish: int) -> RouteInfo:
        return self.path_finder.get_minimum_path(start, finish)

    
    def _load_map_data(self):
        with open("game_city_locations.json", "r", encoding="utf-8") as file_data:
            path_data = json.loads(file_data.read())
            for node in path_data["cities"]:
                self.path_finder.add_node(node["id"], node["name"], node["location"])
                self.name_id.setdefault(node["name"], node["id"]) #because all names are unique, this is fine!
            for edge in path_data["tracks"]:
                self.path_finder.add_edge(self.name_id[edge["city_1"]], self.name_id[edge["city_2"]], float(edge["distance"]))
                self.path_finder.add_edge(self.name_id[edge["city_2"]], self.name_id[edge["city_1"]], float(edge["distance"]))

            # TODO: Update load_map_data to load the tracks into your graph
            # Use the example for cities above, and open game_city_locations.json to see the fields for "tracks"
            # IMPORTANT: TicketToRide is an undirected graph, so add edges accordingly!

# p=PathFinder()
# print(p.calculate_triangular_distance((4,0), (0,3)))
# r['a']='b'
# r['b']='c'
# print(p.dict_to_routes(r))
# t_t_r=TicketToRide()
# route=t_t_r.get_minimum_path_for_ticket(33, 15)
# print()
# print(route.route)
# print()
# print(route.route_ids)
# print()
# print(route.cost)
# print()

# print(route.dictionary_r)
# print(f"hd: {t_t_r.path_finder.calculate_triangular_distance(t_t_r.path_finder.id_location[2], t_t_r.path_finder.id_location[15])}")
# a={1,2,3}
# b={1,2,3}
#saint marie to montreal: overall cost 5
#saint marie to toronto: 2+2.7170756338387037
# print(p.list_to_route([1,2,3,4,5]))