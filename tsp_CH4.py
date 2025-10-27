import random

MAX_TRIALS = 100

tsp = [[0, 400, 500, 300],
       [400, 0, 300, 500],
       [500, 300, 0, 400],
       [300, 500, 400, 0]
       ]
cities = len(tsp)

def Value(state):
    total = 0
    for i in range(len(state) - 1):
        total += tsp[state[i]][state[i + 1]]
    # return to start city
    total += tsp[state[-1]][state[0]]
    return total

def get_neighbor(state):
    new_state = state[:]
    i = random.randint(0, len(state) - 1)
    j = random.randint(0, len(state) - 1)
    while i == j:
        j = random.randint(0, len(state) - 1)
    new_state[i], new_state[j] = new_state[j], new_state[i]
    return new_state

def hill_climbing(state):
    current = state[:]
    current_val = Value(current)
    trials = 0
    while trials < MAX_TRIALS:
        neighbor = get_neighbor(current)
        neighbor_val = Value(neighbor)
        if neighbor_val < current_val:
            current = neighbor
            current_val = neighbor_val
            trials = 0  # reset if we improve
        else:
            trials += 1  # count how many times no improvement
    return current

best_state = []
best_dist = 100000
for k in range(20):
    state = list(range(cities))
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    if best_dist > v:
        best_dist = v
        best_state = state

print("Best route:", best_state)
print("Shortest distance:", best_dist)
