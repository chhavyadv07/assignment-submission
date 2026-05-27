import numpy as np
from collections import Counter
P=np.array([
    [0.60,0.30,0.10,0.00],
    [0.20,0.50,0.20,0.10],
    [0.10,0.30,0.40,0.20],
    [0.05,0.15,0.30,0.50]])
A=(P.T-np.eye(4))[:-1]
A=np.vstack([A,np.ones(4)])
b=np.array([0,0,0,1])
pi=np.linalg.solve(A,b)
def simulate_markov_chain(P,n_steps,start_state):
    n_states=len(P)
    path=np.zeros(n_steps+1,dtype=int)
    path[0]=start_state
    for t in range(n_steps):
        current_state=path[t]
        next_state=np.random.choice(
            n_states,
            p=P[current_state]
        )
        path[t+1]=next_state
    return path
path=simulate_markov_chain(
    P=P,
    n_steps=10000,
    start_state=0
)
counts=Counter(path)
total_steps=len(path)
empirical_freq=np.array([counts[i]/total_steps for i in range(4)])
print("Empirical frequencies:")
print(empirical_freq)
print("Stationary distribution:")
print(pi)