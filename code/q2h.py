import numpy as np
P=np.array([
    [0.60,0.25,0.05,0.10],
    [0.00,0.50,0.50,0.00],
    [0.00,0.50,0.50,0.00],
    [0.00,0.00,0.00,1.00]])
n=1000
count_state3=0
count_class12=0
for i in range(n):
    state=0
    for j in range(100):
        state=np.random.choice([0,1,2,3],p=P[state])
    if state==3:
        count_state3+=1
    if state in [1,2]:
        count_class12+=1
print("Proportion ending in state 3:",count_state3/n)
print("Proportion ending in class {1,2}:",count_class12/n)