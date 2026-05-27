import numpy as np
P=np.array([
    [0.60,0.30,0.10,0.00],
    [0.20,0.50,0.20,0.10],
    [0.10,0.30,0.40,0.20],
    [0.05,0.15,0.30,0.50]
])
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
print("First 20 states:")
print(path[:20])