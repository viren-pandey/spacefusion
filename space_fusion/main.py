import json
import sys

from m1_conjunction import ConjunctionModel
from m2_debris import DebrisModel
from m3_cascade import CascadeModel


def load_catalog(path):
    """Load satellite catalog from JSON file"""

    with open(path, "r") as f:
        data = json.load(f)

    satellites = []

    for sat in data["satellites"]:
        satellites.append({
            "name": sat["name"],
            "lat": sat["lat"],
            "lon": sat["lon"],
            "alt": sat["alt_km"]
        })

    return satellites


def to_position(sat):
    """Convert satellite record to simple position vector"""
    return [sat["lat"], sat["lon"], sat["alt"]]


def main():

    print("\nLoading satellite catalog...")

    satellites = load_catalog("data/catalog.json")

    print("Satellites loaded:", len(satellites))

    if len(sys.argv) >= 3:
        try:
            idx1 = int(sys.argv[1]) - 1
            idx2 = int(sys.argv[2]) - 1
            satA = satellites[idx1]
            satB = satellites[idx2]
        except (ValueError, IndexError):
            print("Invalid indices. Usage: python main.py <index1> <index2>")
            sys.exit(1)
    else:
        print("\nAvailable satellites:")
        for i, sat in enumerate(satellites, 1):
            print(f"  {i}. {sat['name']}")
        print("\nUsage: python main.py <index1> <index2>")
        sys.exit(0)

    pos1 = to_position(satA)
    pos2 = to_position(satB)

    print("Pair:")
    print("  ", satA["name"])
    print("  ", satB["name"])


    m1 = ConjunctionModel(pos1, pos2)

    risk = m1.run()

    print("Collision Probability: {:.7f}".format(risk["Pc"]))
    print("Minimum Distance:", risk["min_distance"])


    objects = []


    # Trigger debris if collision risk high
    if risk["Pc"] > 0.001:

        print("\n--- M2 Debris Generation ---")

        m2 = DebrisModel(target_mass=800)

        debris = m2.generate()

        print("Fragments Generated:", len(debris))

        objects = debris[:200]


    print("\n--- M3 Cascade Simulation ---")

    m3 = CascadeModel(objects)

    events = m3.run()

    print("Cascade Events:", events)


if __name__ == "__main__":
    main()