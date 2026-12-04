
# Value Iteration

states = [0, 1, 2]
rewards = [0, 0, 10]

gamma = 0.9
values = [0, 0, 0]

for iteration in range(10):
    new_values = values.copy()

    for state in range(2):
        new_values[state] = (
            rewards[state] +
            gamma * values[state + 1]
        )

    new_values[2] = rewards[2]
    values = new_values

print("State Values:")
for state, value in enumerate(values):
    print("State", state, ":", round(value, 2))
