import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import csv
p=Path(__file__).resolve().parent
r=np.sqrt(3)/6
M={'Euler explicit':([[0]],[1]),'RK4':([[0,0,0,0],[.5,0,0,0],[0,.5,0,0],[0,0,1,0]],[1/6,1/3,1/3,1/6]),'Euler implicit':([[1]],[1]),'Trapezoidal':([[0,0],[.5,.5]],[.5,.5]),'Radau IIA':([[5/12,-1/12],[.75,.25]],[.75,.25]),'Gauss':([[.25,.25-r],[.25+r,.25]],[.5,.5])}
def step(t,y,h,lam,g,name):
    A,b=map(np.array,M[name]); c=A.sum(axis=1); tt=t+h*c
    Y=np.linalg.solve(np.eye(len(b))-h*lam*A,y*np.ones(len(b))+h*A@g(tt))
    if np.allclose(A[-1],b,rtol=0,atol=1e-14) and abs(c[-1]-1)<1e-14: return Y[-1]
    return y+h*b@(lam*Y+g(tt))
def solve(te,y0,h,lam,g,name):
    t=np.linspace(0,te,int(np.ceil(te/h))+1); y=np.empty(len(t)); y[0]=y0
    for i in range(len(t)-1): y[i+1]=step(t[i],y[i],t[i+1]-t[i],lam,g,name)
    return t,y
hs=2.**(-np.arange(2,8)); rows=[]
fig,ax=plt.subplots(figsize=(8,5))
for m in M:
    es=[]
    for h in hs:
        t,y=solve(1,1,h,-1,lambda t:np.zeros_like(t),m); e=max(abs(y-np.exp(-t))); es.append(e); rows.append([m,h,e])
    ax.loglog(hs,es,'o-',label=m)
ax.set(xlabel='Step size',ylabel='Maximum absolute error',title="Convergence on y' = -y"); ax.legend(); ax.grid(True,which='both',alpha=.3); fig.tight_layout(); fig.savefig(p/'convergence.png',dpi=150); plt.close(fig)
with open(p/'convergence.csv','w') as f:
    w=csv.writer(f); w.writerow(['method','step_size','max_abs_error']); w.writerows(rows)
t,y=solve(7,0,.01,-1e6,lambda t:1e6*np.sin(t)+np.cos(t),'Radau IIA'); e=np.abs(y-np.sin(t)); print('stiff error',e.max()); assert e.max()<1e-5
fig,ax=plt.subplots(2,1,figsize=(8,6),sharex=True); ax[0].plot(t,y,label='Radau IIA'); ax[0].plot(t,np.sin(t),'--',label='Exact'); ax[0].set_ylabel('y(t)'); ax[0].legend(); ax[0].set_title('Stiff Prothero–Robinson test'); ax[1].semilogy(t,np.maximum(e,np.finfo(float).eps)); ax[1].set(xlabel='t',ylabel='Absolute error');
for a in ax:a.grid(alpha=.3)
fig.tight_layout(); fig.savefig(p/'stiff_solution.png',dpi=150)
