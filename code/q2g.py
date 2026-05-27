import numpy as np
P=np.array([
    [0.60,0.25,0.05,0.10],
    [0.00,0.50,0.50,0.00],
    [0.00,0.50,0.50,0.00],
    [0.00,0.00,0.00,1.00]])
state=0
path=[state]
for i in range(100):
    state=np.random.choice([0,1,2,3],p=P[state])
    path.append(state)
print("One simulated path:")
print(path)