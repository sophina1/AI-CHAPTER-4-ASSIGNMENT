import random

MAX_TRIALS = 100

tsp = [[0, 400, 500, 300],
[400, 0, 300, 500],
[500, 300, 0, 400],
[300, 500, 400, 0]
]
cities = len(tsp)

# ------------------------------
# Value Function: Calculate total distance of the route including return to start
# ------------------------------
def Value(state):
    distance = 0
    for i in range(len(state)):
        distance += tsp[state[i]][state[(i + 1) % len(state)]]
    return distance

# ------------------------------
# Get Neighbor Function: Return a new state by swapping two random cities (excluding the first city)
# ------------------------------
def get_neighbor(state):
    neighbor = state.copy()
    i, j = random.sample(range(1, cities), 2)
    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
    return neighbor

# ------------------------------
# Hill Climbing Function
# ------------------------------
def hill_climbing(state):
    for _ in range(MAX_TRIALS):
        neighbor = get_neighbor(state)
        if Value(neighbor) < Value(state):
            state = neighbor
    return state

# ------------------------------
# Random Restart Hill Climbing
# ------------------------------
best_state = []
best_dist = float('inf')

for k in range(20):
    state = list(range(cities))
    random.shuffle(state[1:])
    state = hill_climbing(state)
    v = Value(state)
    if v < best_dist:
        best_dist = v
        best_state = state

print("Best route found:", best_state)
print("Total distance:", best_dist)