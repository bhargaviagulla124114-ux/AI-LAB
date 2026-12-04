
# Simple Reflex Agent

def reflex_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    else:
        return "Left"


location = "A"
status = "Dirty"

for i in range(4):
    action = reflex_agent(location, status)
    print("Location:", location)
    print("Status:", status)
    print("Action:", action)

    if action == "Suck":
        status = "Clean"
    elif action == "Right":
        location = "B"
    else:
        location = "A"
