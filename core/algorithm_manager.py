from generation.random_dfs import generate_maze
from generation.random_prim import generate_maze as generate_prim
from generation.recursive_division import generate_maze as generate_recursive_division


from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.astar import astar


GENERATORS = {
    "Randomized DFS": generate_maze,
    "Randomized Prim": generate_prim,
    "Recursive Division": generate_recursive_division
}


SOLVERS = {
    "BFS": bfs,
    "DFS": dfs,
    "A*": astar
}


def get_generator(name):
    if name not in GENERATORS:
        raise ValueError(f"Unknown maze generator: {name}")

    return GENERATORS[name]


def get_solver(name):
    if name not in SOLVERS:
        raise ValueError(f"Unknown pathfinding algorithm: {name}")

    return SOLVERS[name]


def get_generator_names():
    return list(GENERATORS.keys())


def get_solver_names():
    return list(SOLVERS.keys())