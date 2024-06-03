import json
import math
from typing import Dict, List, Set, Tuple
from path_finding import PathFinder, RouteInfo


class KingCountyBus:
    def __init__(self) -> None:
        self.finder = PathFinder()
        self._load_map_data()
           
    def _load_map_data(self):
        with open("bus_stops.txt", "r", encoding="utf-8") as stop_file:
            stop_data = json.loads(stop_file.read())
            for stop in stop_data:
                self.finder.add_node(stop["stop_id"], stop["stop_name"], (stop["x"], stop["y"]))
        
        with open("bus_edges.txt", "r", encoding="utf-8") as edge_file:
            edges = json.loads(edge_file.read())
            for edge in edges:
                self.finder.add_edge(int(edge["Start"]), int(edge["Finish"]), int(edge["Distance"]))
                # self.finder.add_edge(int(edge["Finish"]), int(edge["Start"]), int(edge["Distance"]))

    def get_minimum_path_for_ticket(self, start:int , finish: int) -> RouteInfo:
        return self.finder.get_minimum_path(start, finish)

# kcb=KingCountyBus()
# route_info = kcb.get_minimum_path_for_ticket(67330,99431)
# for r in route_info.route: 
#     print(r)
# print(route_info.cost)