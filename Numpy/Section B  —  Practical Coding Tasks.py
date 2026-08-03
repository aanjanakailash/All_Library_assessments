# Question 1: Generate a 1D NumPy array of 25 random delivery distances between 1.0 km and
#  15.0 km using np.random.uniform() with a fixed seed of 42.
import numpy as np
np.random.seed(42)
distance=np.random.uniform(1.0,15.0,25)
print(distance)



#_________________________________________________________________________________

# Queston 2:Compute the delivery fee for every order using the formula: fee = Rs 20 + Rs 5 × distance —
# applied as a single vectorised expression, not a loop
fee=np.array([])
fee=20+5*distance
print(fee)

#___________________________________________________________________________________
print("")

#  Questions 3:Use boolean indexing to extract and print all orders where the delivery fee exceeds Rs 60,
# showing both the distance and the fee for each qualifying order. 
high_fee=fee>60
print(distance[high_fee])
print("")
print(fee[high_fee])

#__________________________________________________________________________________________________
print("")
#  Question 4:Print the minimum, maximum, mean, and standard deviation of the complete fee array using
# NumPy statistical functions.
print(np.mean(distance))
print(np.median(distance))
print(np.std(distance))
print(np.max(distance))
print(np.min(distance))





