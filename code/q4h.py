import numpy as np
P=np.array([
    [0.60,0.30,0.10,0.00],
    [0.20,0.50,0.20,0.10],
    [0.10,0.30,0.40,0.20],
    [0.05,0.15,0.30,0.50]
])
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
r=np.array([0.012,0.004,-0.006,-0.025])
returns_path=r[path[1:]]
empirical_average=np.mean(returns_path)
theoretical_average=np.dot(pi,r)
print("Empirical average return:")
print(empirical_average)
print("Theoretical average return:")
print(theoretical_average)