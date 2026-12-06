import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(11,6)); ax.axis('off')
# leaves y positions
L={'Human':7,'Cow':6,'Dolphin':5,'Baleen whale':4,'Pangolin':3,'Armadillo':1.5,'Anteater':0.5}
info={'Human':('teeth with enamel','ENAM intact','k'),
'Cow':('teeth with enamel (upper incisor buds never erupt)','ENAM intact','k'),
'Dolphin':('teeth with enamel','ENAM intact','k'),
'Baleen whale':('no teeth in the adult; foetal tooth buds resorbed','ENAM broken (stop codons / frameshifts)','#8b2500'),
'Pangolin':('no teeth','ENAM broken','#8b2500'),
'Armadillo':('teeth without enamel','ENAM broken','#8b2500'),
'Anteater':('no teeth','ENAM broken','#8b2500')}
x0=6
def h(x1,x2,y,c='k'): ax.plot([x1,x2],[y,y],color=c,lw=1.5)
def v(x,y1,y2): ax.plot([x,x],[y1,y2],color='k',lw=1.5)
# clades
h(5,x0,L['Dolphin']); h(5,x0,L['Baleen whale'],'#8b2500'); v(5,4,5)
h(4,5,4.5); h(4,x0,6); v(4,4.5,6)
h(3,4,5.25); h(3,x0,3,'#8b2500'); v(3,3,5.25)
h(2,3,4.1); h(2,x0,7); v(2,4.1,7)
h(3.5,x0,1.5,'#8b2500'); h(3.5,x0,0.5,'#8b2500'); v(3.5,0.5,1.5)
h(1,2,5.55); h(1,3.5,1.0); v(1,1.0,5.55); h(0.5,1,3.3)
for k,y in L.items():
    a,b,c=info[k]; ax.text(x0+0.1,y,k,va='center',fontsize=11,weight='bold',color=c)
    ax.text(x0+3.0,y+0.12,a,va='center',fontsize=8.5,color='0.25'); ax.text(x0+3.0,y-0.2,b,va='center',fontsize=8.5,color=c)
ax.text(0.5,7.9,'Plate II. The rudiment read from the genes',fontsize=13,weight='bold')
ax.text(0.5,-0.6,'Schematic tree after Meredith et al. 2009, PLoS Genetics 5(9): e1000634. Branch lengths are not to scale.\nRed: lineages that lost teeth or enamel. The enamel gene is still there in each, broken in different places,\nbecause the loss happened separately: once in baleen whales, once in pangolins, in xenarthrans on their own branch.',fontsize=8.5,color='0.3',va='top')
ax.set_xlim(0,14.5); ax.set_ylim(-1.8,8.3)
fig.savefig('plates/plate2-enam.png',dpi=150,bbox_inches='tight')
