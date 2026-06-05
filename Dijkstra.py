# Nama   : Izzatu Khoirul Fata
# NIM    : 24060124120039
# Kelas  : D

import math
import random
import time
import heapq

def euclidean_distance(point1, point2):

    return math.hypot(
        point2[1] - point1[1],
        point2[2] - point1[2]
    )

def generate_seedlings(num_seedlings, seed=42):

    random.seed(seed)

    seedlings = []

    for i in range(num_seedlings):

        x = random.randint(0, 100)
        y = random.randint(0, 100)

        seedlings.append(
            (
                i + 1,
                x,
                y
            )
        )

    return seedlings

def dijkstra_pathfinding(start_node, seedlings):
    start_time = time.perf_counter()
    route = [start_node]
    explored_nodes = 1
    total_distance = 0
    current_node = start_node
    unvisited = seedlings.copy()
    while unvisited:

        priority_queue = []

        for node in unvisited:

            distance = euclidean_distance(
                current_node,
                node
            )

            heapq.heappush(
                priority_queue,
                (
                    distance,
                    node
                )
            )

        distance, next_node = (
            heapq.heappop(
                priority_queue
            )
        )

        total_distance += distance

        route.append(
            next_node
        )

        current_node = (
            next_node
        )

        unvisited.remove(
            next_node
        )

        explored_nodes += 1

    execution_time = (

        time.perf_counter()

        - start_time

    ) * 1000

    return {

        "route": route,

        "total_distance":
        total_distance,

        "explored_nodes":
        explored_nodes,

        "execution_time_ms":
        execution_time
    }

def main():
    print("======================================")
    print(" DIJKSTRA PATHFINDING PEMUPUKAN BIBIT ")
    print("======================================")

    num_seedlings = int(
        input(
            "\nMasukkan jumlah bibit: "
        )
    )

    start_node = (
        0,
        0,
        0
    )

    seedlings = (
        generate_seedlings(
            num_seedlings
        )
    )

    result = (
        dijkstra_pathfinding(
            start_node,
            seedlings
        )
    )

    walking_speed = 1.0

    estimated_time_seconds = (

        result[
            "total_distance"
        ]

        /

        walking_speed
    )

    estimated_time_minutes = (

        estimated_time_seconds

        / 60
    )

    print(
        "\n========== HASIL PENGUJIAN =========="
    )

    print(
        f"Jumlah Bibit              : "
        f"{num_seedlings}"
    )

    print(
        f"Total Jarak Tempuh        : "
        f"{result['total_distance']:.2f} meter"
    )

    print(
        f"Node Dieksplorasi         : "
        f"{result['explored_nodes']}"
    )

    print(
        f"Waktu Eksekusi Algoritma  : "
        f"{result['execution_time_ms']:.6f} ms"
    )

    print(
        f"Estimasi Waktu Perjalanan : "
        f"{estimated_time_minutes:.2f} menit"
    )

    print(
        "\n========== URUTAN KUNJUNGAN =========="
    )

    for i, node in enumerate(
        result["route"]
    ):

        print(
            f"{i}. "
            f"Bibit {node[0]} "
            f"({node[1]}, {node[2]})"
        )

if __name__ == "__main__":
    main()