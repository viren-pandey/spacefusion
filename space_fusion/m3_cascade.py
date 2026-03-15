import random

class CascadeModel:

    def __init__(self, objects):
        self.objects = objects

    def collision_probability(self, obj1, obj2):

        diff = abs(obj1["orbit_altitude"] - obj2["orbit_altitude"])

        if diff < 10:
            return random.uniform(0.0001, 0.01)

        return 0

    def run(self):

        events = []

        for i in range(len(self.objects)):
            for j in range(i+1, len(self.objects)):

                pc = self.collision_probability(
                    self.objects[i],
                    self.objects[j]
                )

                if random.random() < pc:
                    events.append((i, j))

        return events