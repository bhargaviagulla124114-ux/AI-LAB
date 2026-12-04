
# Blocks World Planning

blocks = {
    'A': 'Table',
    'B': 'Table'
}

print("Initial State:", blocks)

# Planning actions
print("\nAction 1: Pick up block A")
blocks['A'] = 'Hand'

print("Action 2: Place block A on block B")
blocks['A'] = 'B'

print("\nFinal State:", blocks)

if blocks['A'] == 'B':
    print("Goal Achieved: A is on B")
