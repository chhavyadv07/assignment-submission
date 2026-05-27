import numpy as np
n=10000
p_la=0.1
p_lb=0.20
p_lalb=0.35
p_lalbc=(p_la-p_lalb*p_lb)/(1-p_lb)
Ia=[]
Ib=[]
for i in range(n):
    lb=np.random.rand()<p_lb
    if lb!=0:
        la=np.random.rand() <p_lalb
    else:
        la=np.random.rand() <p_lalbc
    Ia.append(int(la))
    Ib.append(int(lb))
Ia=np.array(Ia)
Ib=np.array(Ib)
N=Ia+Ib
joint_prob=np.mean((Ia==1)&(Ib==1))
union_prob=np.mean((Ia==1)|(Ib==1))
EN=np.mean(N)
variance=np.var(N)
print("Estimated P(LA∩LB): ",joint_prob)
print("Estimated P(LA∪LB): ",union_prob)
print("Estimated E[N]: ",EN)
print("Estimated Var(N): ",variance)