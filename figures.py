"""Figures 1-3 of the paper."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from iei import P,ASSIGNED,W,scores,TCO
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif','Times New Roman','DejaVu Serif'],'font.size':8,'axes.linewidth':.6,'axes.spines.top':False,'axes.spines.right':False,'mathtext.fontset':'stix'})
B,G,O='#2F5D8A','#7A8B99','#C77C2E'
f,a=plt.subplots(figsize=(2.95,2.5)); a.set_xlim(0,100); a.set_ylim(0,100); a.axis('off')
def box(x,y,w,h,t,c,**k): a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.5',fc=c,ec='#333',lw=.7)); a.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=7,linespacing=1.15,**k)
for x,t,c in((0,'Layer I\nTelematics and\nfuel sensing\n(Case A)','#DCE8F3'),(34.5,'Layer II\nVehicle data and\nroute model\n(Case B)','#E3EEDF'),(69,'Layer III\nTerrain\ncorrection\n(Case C)','#FBEBD3')): box(x,68,31,31,t,c)
for x,t in((15.5,'D'),(50,'F, M, R'),(84.5,'T')): a.annotate('',(x,49),(x,68),arrowprops=dict(arrowstyle='-|>',lw=.8,color='#333',shrinkA=0,shrinkB=0)); a.text(x+2,58.5,t,fontsize=7.5,style='italic',va='center')
box(0,29,100,20,'Integrated Efficiency Index\nIEI = weighted sum of F, M, T, D and R','#EDEDED')
a.annotate('',(50,15),(50,29),arrowprops=dict(arrowstyle='-|>',lw=.8,color='#333',shrinkA=0,shrinkB=0))
box(12,0,76,15,'Fleet decisions: vehicle choice,\nmaintenance schedule, route policy','#fff')
f.savefig('fig1.png',dpi=400,bbox_inches='tight',pad_inches=.02)
f,ax=plt.subplots(1,2,figsize=(2.95,1.75),constrained_layout=True)
for x,l,v,t in((ax[0],['A','B','C'],[6.43,15.3,28.1],['6.4','15.3','28.1']),(ax[1],['MAN','Shacman','KAMAZ'],list(TCO),['0.491','0.520','0.598'])):
    b=x.bar(l,v,color=B if x is ax[0] else G,width=.6); x.tick_params(labelsize=7,length=2,width=.5); x.set_ylim(0,max(v)*1.15)
    for r,s in zip(b,t): x.text(r.get_x()+r.get_width()/2,r.get_height()+max(v)*.02,s,ha='center',fontsize=7)
ax[0].set_ylabel('Reported reduction, %'); ax[1].set_ylabel('TCO, USD/km'); ax[0].set_xlabel('Case'); ax[0].set_title('(a)',fontsize=8,loc='left'); ax[1].set_title('(b)',fontsize=8,loc='left'); ax[1].tick_params(axis='x',labelsize=6)
f.savefig('fig2.png',dpi=400)
d=np.load('dist.npz'); f,x=plt.subplots(figsize=(2.95,1.75),constrained_layout=True); bins=np.linspace(.6,.92,65)
x.hist(d['wa'],bins,density=True,histtype='step',color=O,lw=1.1,ls='--',label='assigned scores,\nany weights'); x.hist(d['wr'],bins,density=True,histtype='step',color=G,lw=1.1,label='rule-based scores,\nany weights'); x.hist(d['v'],bins,density=True,histtype='stepfilled',color=B,alpha=.45,label='rule-based, varied\nanchors and weights')
yl=x.get_ylim()[1]; x.set_ylim(0,yl*1.35)
for v,c in((.818,O),(.798,B)): x.axvline(v,ymax=.8,color=c,lw=.8); x.text(v+(.004 if v>.81 else -.004),yl*1.1,'%.3f'%v,ha='left' if v>.81 else 'right',fontsize=7,color=c)
x.set_xlabel('IEI'); x.set_ylabel('Density'); x.tick_params(labelsize=7,length=2,width=.5); x.legend(frameon=False,fontsize=6,loc='upper left',bbox_to_anchor=(-.01,1.03),handlelength=1.4,labelspacing=.35); x.set_xlim(.5,.92)
f.savefig('fig3.png',dpi=400)
