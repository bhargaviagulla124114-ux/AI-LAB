
# Propositional Logic

rain = True
clouds = True

# Rule: If it rains, the road is wet
if rain:
    road_wet = True
else:
    road_wet = False

print("Rain:", rain)
print("Clouds:", clouds)
print("Road is wet:", road_wet)

# Logical inference
if rain and road_wet:
    print("Conclusion: It is raining and the road is wet.")
else:
    print("Conclusion cannot be derived.")
