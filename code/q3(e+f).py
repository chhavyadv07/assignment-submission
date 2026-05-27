import numpy as np
def return_to_origin(d,steps):
    pos=np.zeros(d,dtype=int)
    for _ in range(steps):
        coord=np.random.randint(d)
        move=np.random.choice([-1,1])
        pos[coord]+=move
        if np.all(pos==0):
            return True
    return False
path_lengths=[100,1000,10000]
for steps in path_lengths:
    print("\nPath length:",steps)
    for d in [1,2,3]:
        count=0
        for _ in range(1000):
            if return_to_origin(d,steps):
                count+=1
        proportion=count/1000
        print(f"Dimension {d}:{proportion}")