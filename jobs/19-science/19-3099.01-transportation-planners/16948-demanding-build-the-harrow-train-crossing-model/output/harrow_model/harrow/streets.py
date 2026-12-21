"""The street network for one scenario: closures, overpass, and quickest paths."""
import networkx as nx
import numpy as np

from .inputs import FT_PER_MILE, MPH, InputError


class Streets:
    """Ways across the tracks, each with a north and a south landing node.

    At-grade: the landings are the Front St and Railroad Ave nodes.
    Overpass: the landings are the two ends of the bridge.
    """

    def __init__(self, links, closed, overpass):
        g = nx.Graph()
        self.cross = {}
        gone = set()
        if overpass:
            gone = {frozenset(p) for p in overpass["remove_links"]}
            have = {frozenset((a, b)) for a, b in zip(links.a_node, links.b_node)}
            if gone - have:
                raise InputError(f"overpass: remove_links lists links that are not in the network: "
                                 f"{[tuple(x) for x in gone - have]}")
        for r in links.itertuples():
            if isinstance(r.rail_xing, str):
                if r.rail_xing not in closed and frozenset((r.a_node, r.b_node)) not in gone:
                    self.cross[r.rail_xing] = dict(n=int(r.a_node), s=int(r.b_node), sec=r.sec,
                                                   ft=r.length_ft, gated=True)
            elif frozenset((r.a_node, r.b_node)) not in gone:
                g.add_edge(int(r.a_node), int(r.b_node), sec=r.sec, ft=r.length_ft)
        if overpass:
            self.cross[overpass["street"]] = dict(
                n=overpass["north_node"], s=overpass["south_node"], ft=overpass["length_ft"],
                sec=overpass["length_ft"] / (overpass["speed_mph"] * MPH), gated=False)
        self.g = g
        self.names = list(self.cross)
        # seconds and feet (along the quickest path) from every landing to every node on its own side
        self.sec, self.ft = {}, {}
        for x in self.cross.values():
            for node in (x["n"], x["s"]):
                if node not in self.sec:
                    self.sec[node], path = nx.single_source_dijkstra(g, node, weight="sec")
                    self.ft[node] = {k: sum(g[a][b]["ft"] for a, b in zip(p, p[1:])) for k, p in path.items()}

    def side_path(self, a, b):
        """Seconds between two nodes on the same side."""
        if a not in self.sec:
            self.sec[a] = nx.single_source_dijkstra_path_length(self.g, a, weight="sec")
        return self.sec[a].get(b, np.inf)

    def od(self, north_nodes, south_nodes):
        """Running seconds and miles for every north zone x south zone x crossing."""
        shp = (len(north_nodes), len(south_nodes), len(self.names))
        t, m = np.full(shp, np.inf), np.full(shp, np.inf)
        for k, nm in enumerate(self.names):
            x = self.cross[nm]
            for i, a in enumerate(north_nodes):
                for j, b in enumerate(south_nodes):
                    t[i, j, k] = self.sec[x["n"]][a] + x["sec"] + self.sec[x["s"]][b]
                    m[i, j, k] = (self.ft[x["n"]][a] + x["ft"] + self.ft[x["s"]][b]) / FT_PER_MILE
        return t, m
