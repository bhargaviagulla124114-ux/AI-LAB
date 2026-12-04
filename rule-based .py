
print("Simple Health Expert System")

fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()
cold = input("Do you have cold? (yes/no): ").lower()

if fever == "yes" and cough == "yes":
    print("Suggestion: Possible flu. Consult a doctor.")
elif cold == "yes" and fever == "no":
    print("Suggestion: Possible common cold.")
elif fever == "no" and cough == "no" and cold == "no":
    print("You seem to have no reported symptoms.")
else:
    print("Monitor your symptoms and consult a doctor.")
