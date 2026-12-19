"""
This file represents edges of the world graph that have to be added
for Glitched Logic: Kooper Puzzle Skip

Watt-version: https://www.youtube.com/watch?v=nAmLPFPn9eg
"""
edges_pra_add_kooper_puzzle_skip= [
    # Reflection Mimic Room Bombable Wall -> Mirrored Door Room Bombable Wall
    {"from": {"map": "PRA_19", "id": 1}, "to": {"map": "PRA_20", "id": 0}, "reqs": [["Kooper"]], "mapchange": False},
]

edges_pra_add_kooper_puzzle_skip_watt = [
    # Reflection Mimic Room Bombable Wall -> Mirrored Door Room Bombable Wall
    {"from": {"map": "PRA_19", "id": 1}, "to": {"map": "PRA_20", "id": 0}, "reqs": [["Watt"]], "mapchange": False},
]
