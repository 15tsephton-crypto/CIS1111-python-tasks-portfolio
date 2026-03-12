# This code will calculate the gravitational attraction between two planetary bodies.
# It will need to take in three inputs: mass of the first body (m1), mass of the second body (m2)
# and the distance between the two bodies (r)
def compute_attraction(m1, m2, r):
    g = 0.000000000066743
    f = (g * m1 * m2) / (r ** 2)
    return f
m1 = 420000000
m2 = 9600000
r = 1000
f = compute_attraction(m1, m2, r)
print(f)