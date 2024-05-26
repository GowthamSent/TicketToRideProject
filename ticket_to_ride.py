import json
from typing import List, Set, Tuple, Dict

from path_finding import PathFinder, RouteInfo


class TicketToRide:
    def __init__(self) -> None:
        self.path_finder = PathFinder()
        self._load_map_data()

    def get_minimum_path_for_ticket(self, start: int, finish: int) -> RouteInfo:
        return self.path_finder.get_minimum_path(start, finish)

    
    def _load_map_data(self):
        with open("game_city_locations.json", "r", encoding="utf-8") as file_data:
            path_data = json.loads(file_data.read())
            for node in path_data["cities"]:
                self.path_finder.add_node(node["id"], node["name"], node["location"])
            for edge in path_data["tracks"]:
                self.path_finder.add_edge(self.path_finder.name_id[edge["city_1"]], self.path_finder.name_id[edge["city_2"]], edge["distance"])
                self.path_finder.add_edge(self.path_finder.name_id[edge["city_2"]], self.path_finder.name_id[edge["city_1"]], edge["distance"])

            # TODO: Update load_map_data to load the tracks into your graph
            # Use the example for cities above, and open game_city_locations.json to see the fields for "tracks"
            # IMPORTANT: TicketToRide is an undirected graph, so add edges accordingly!

# p=PathFinder()
# print(p.calculate_triangular_distance((4,0), (0,3)))
# print(p.list_to_route([1,2,3]))