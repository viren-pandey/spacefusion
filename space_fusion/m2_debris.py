import random

class DebrisModel:

    def __init__(self, target_mass):
        self.mass = target_mass

    def fragment_count(self, size=0.1):
        """NASA SBM approximation"""
        return int(0.1 * (self.mass ** 0.75) * (size ** -1.71))

    def generate(self):

        fragments = []
        N = self.fragment_count()

        for i in range(N):

            fragment = {
                "id": f"frag_{i}",
                "mass": random.uniform(0.01, 1.0),
                "orbit_altitude": random.uniform(650, 900)
            }

            fragments.append(fragment)

        return fragments