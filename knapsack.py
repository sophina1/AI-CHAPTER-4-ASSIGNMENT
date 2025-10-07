import random
from math import exp

MAX_TRIALS = 100
MAX_SIDEWAYS = 100

# ------------------------------
# Problem Setup
# ------------------------------
Objects = {'A': (10, 2), 'B': (6, 3), 'C': (4, 8),
           'D': (8, 5), 'E': (9, 5), 'F': (7, 6)}
C = 15

Items = list(Objects.keys())
nObjects = len(Objects)

# ------------------------------
# Value Function
# ------------------------------
def Value(state):
    total_weight = 0
    total_value = 0
    for i in range(nObjects):
        if state[i] == 1:
            value, weight = Objects[Items[i]]
            total_weight += weight
            total_value += value
    if total_weight > C:
        return -1 
    return total_value

# ------------------------------
# Get Neighbor Function
# ------------------------------
def get_neighbor(state):
    neighbor = state.copy()
    i = random.randrange(nObjects)
    neighbor[i] = 1 - neighbor[i]
    return neighbor

# ------------------------------
# Hill Climbing Function
# ------------------------------
def hill_climbing(state):
    for _ in range(MAX_TRIALS):
        neighbor = get_neighbor(state)
        if Value(neighbor) > Value(state):
            state = neighbor
    return state

# ------------------------------
# Random Restart Hill Climbing
# ------------------------------
bestValue = -1
bestState = []

for k in range(40): 
    state = [random.randrange(2) for _ in range(nObjects)]
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    if v > bestValue:
        bestValue = v
        bestState = state

print('Best state found: ', bestState)
print('Best value: ', bestValue)
