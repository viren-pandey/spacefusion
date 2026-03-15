import json
import math
import random

def load_catalog(path):

    with open(path, "r") as f:
        data = json.load(f)

    satellites = []

    for sat in data["satellites"]:
        satellites.append({
            "name": sat["name"],
            "lat": sat["lat"],
            "lon": sat["lon"],
            "alt_km": sat["alt_km"]
        })

    return satellites


def distance(p1, p2):
    lat1, lon1, alt1 = p1
    lat2, lon2, alt2 = p2
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c + (alt2 - alt1)


def perturb(pos, sigma=0.01):
    return [
        pos[0] + random.gauss(0, sigma),
        pos[1] + random.gauss(0, sigma),
        pos[2] + random.gauss(0, sigma * 10)
    ]