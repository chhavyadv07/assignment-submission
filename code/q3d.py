import numpy as np
def random_walk(d,steps):
    pos=np.zeros(d,dtype=int)
    path=[pos.copy()]
    for k in range(steps):
        coord=np.random.randint(d)
        move=np.random.choice([-1,1])
        pos[coord]+=move
        path.append(pos.copy())
    return np.array(path)
walk1=random_walk(1,1000)
walk2=random_walk(2,1000)
walk3=random_walk(3,1000)
print("1D walk shape:",walk1.shape)
print("2D walk shape:",walk2.shape)
print("3D walk shape:",walk3.shape)