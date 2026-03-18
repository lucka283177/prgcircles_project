import math
def radius_sum(r1, r2):
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
def has_intersection(circle_1, circle_2):
    x1, y1, r1 = circle_1["x"], circle_1 ["y"], circle_1["r"]
    x2, y2, r2 = circle_2["x"], circle_2["y"], circle_2["r"]

    d = euclid_distance(x1, y1, x2, y2)
    r_sum = radius_sum(r1, r2)
    r_diff = abs(r1 - r2)

    if isclosed(d, r_sum):
        return {"intersects": True, "intersections_count": 1}
    if isclosed(d, r_diff):
        return {"intersects": True, "intersections_count": 1}
    if d > r_sum:
        return {"intersects": False, "intersections_count": 0}
    if d < r_diff:
        return {"intersects": False, "intersections_count": 0}
    return {"intersects": True, "intersections_count": 2}

import matplotlib.pyplot as plt

fig, ax = plt.subplots()  # připravení okna pro vykreslení

circle = plt.Circle((0, 0), 2, fill=False, color="blue")  # vytvoření kružnice
ax.add_patch(circle)  # přidání kružnice do okna

ax.set_xlim(-5, 5) # nastavení rozsahu os, aby bylo vidět celý graf
ax.set_ylim(-5, 5)

ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
plt.show()  # zobrazení okna s kružnicí

if __name__ =="__main__":
    print(radius_sum(2, 3))
    print(euclid_distance(0, 0, 3, 0))
    



