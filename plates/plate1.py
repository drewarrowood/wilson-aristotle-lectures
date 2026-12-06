import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
rng=np.random.default_rng(1859)
N=1000
def run(p0,s,gens):
    p=p0; tr=[p]
    for g in range(gens):
        w=p*(1+s)/(p*(1+s)+(1-p))
        p=rng.binomial(2*N,w)/(2*N); tr.append(p)
        if p in (0,1): tr+= [p]*(gens-g-1); break
    return tr
fig,ax=plt.subplots(1,2,figsize=(12,4.8))
for s,c,lab in [(0.0,'0.6','no advantage (s = 0)'),(0.05,'#8b2500','5% advantage (s = 0.05)')]:
    for i in range(30):
        ax[0].plot(run(0.05,s,400),color=c,lw=0.8,alpha=0.7,label=lab if i==0 else None)
ax[0].set_xlabel('generations'); ax[0].set_ylabel('share of the variant'); ax[0].set_title('A. Thirty populations each, starting at 5%')
ax[0].legend(frameon=False)
svals=[0,0.005,0.01,0.02,0.03,0.05]; reps=4000; out=[]
for s in svals:
    fixed=0
    for r in range(reps):
        p=1/(2*N)
        while 0<p<1:
            w=p*(1+s)/(p*(1+s)+(1-p)); p=rng.binomial(2*N,w)/(2*N)
        fixed+= p==1
    out.append(fixed/reps); print(s,fixed/reps)
ax[1].plot(svals,out,'o',color='#8b2500',label='simulated (4,000 runs each)')
xs=np.linspace(0,0.05,50); ax[1].plot(xs,2*xs,'k--',lw=1,label="Haldane's approximation, 2s")
ax[1].axhline(1/(2*N),color='0.6',lw=0.8); ax[1].text(0.03,0.004,'neutral: 1 in 2N',color='0.4')
ax[1].set_xlabel('advantage s'); ax[1].set_ylabel('chance a single new copy takes over'); ax[1].set_title('B. One new mutant in 1,000 diploid animals')
ax[1].legend(frameon=False)
fig.suptitle('Plate I. Chance supplies the variant; selection makes the outcome "for the most part"',fontsize=12)
fig.tight_layout(); fig.savefig('plates/plate1-selection.png',dpi=150)
