
# Simple Bayesian Classifier

def bayes_theorem(prior, likelihood, evidence):
    return (prior * likelihood) / evidence

# Probability values
p_rain = 0.3
p_cloudy_given_rain = 0.8
p_cloudy = 0.5

result = bayes_theorem(
    p_rain,
    p_cloudy_given_rain,
    p_cloudy
)

print("Probability of Rain:", result)
print("Percentage:", result * 100, "%")
