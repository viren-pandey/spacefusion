import random
from utils import distance, perturb

class ConjunctionModel:

    def __init__(self, sat1, sat2):
        self.sat1 = sat1
        self.sat2 = sat2

    def run(self, iterations=5000, collision_radius=0.01):

        random.seed()

        collisions = 0
        min_distance = 1e9

        for _ in range(iterations):

            p1 = perturb(self.sat1)
            p2 = perturb(self.sat2)

            d = distance(p1, p2)

            if d < min_distance:
                min_distance = d

            if d <= collision_radius:
                collisions += 1

        probability = collisions / iterations

        return {
            "Pc": probability,
            "min_distance": min_distance
        }