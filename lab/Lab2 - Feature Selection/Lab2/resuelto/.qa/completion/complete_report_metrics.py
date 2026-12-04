from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA, QuadraticDiscriminantAnalysis as QDA
from sklearn.decomposition import PCA
from sklearn.metrics import confusion_matrix

out=Path('Lab2/resuelto/.qa/completion'); out.mkdir(parents=True,exist_ok=True)
a=np.loadtxt('Lab2/BD_phoneme.csv',delimiter=','); X=a[:,:256]; y=a[:,256].astype(int)
tr,te=train_test_split(np.arange(len(y)),train_size=.7,random_state=5,stratify=y)
mean=X[tr].mean(axis=0); X=X-mean
xt,xv,yt,yv=X[tr],X[te],y[tr],y[te]
names=['aa','ao','dc','iy','sh']; colors=['r','g','b','c','m']
result={'n_train':len(tr),'n_test':len(te),'classes':names}
def score(A,B):
    ans={}
    for name,cls in [('LC',LDA),('QC',QDA)]:
        model=cls().fit(A,yt)
        ans[name]={'train':float(np.mean(model.predict(A)!=yt)), 'test':float(np.mean(model.predict(B)!=yv)), 'matrix':confusion_matrix(yv,model.predict(B)).tolist()}
    return ans
for key,idx in [('all',np.arange(256)),('first64',np.arange(64)),('manual',[10,25])]:
    result[key]=score(xt[:,idx],xv[:,idx]); print(key,result[key],flush=True)
fig,axes=plt.subplots(3,2,figsize=(10,10)); freq=np.arange(256)*8/256
for i,(name,c) in enumerate(zip(names,colors)):
    ax=axes.flat[i]; ax.plot(freq,X[y==i+1].T,color=c,alpha=.06,lw=.35)
    ax.plot(freq,X[y==i+1].mean(axis=0),color='black',lw=1)
    ax.set(title=name,xlabel='Frecuencia (kHz)',ylabel='Log-potencia centrada')
    axes.flat[5].plot(np.arange(256),X[y==i+1].mean(axis=0),color=c,label=name)
axes.flat[5].set(xlabel='Indice de feature',ylabel='Media por clase',title='Espectros medios'); axes.flat[5].legend()
fig.tight_layout(); fig.savefig(out/'spectra.png',dpi=160); plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(10,4.5)); idx=[10,25]; A=xt[:,idx]; B=xv[:,idx]
gx,gy=np.meshgrid(np.linspace(X[:,10].min()-1,X[:,10].max()+1,300),np.linspace(X[:,25].min()-1,X[:,25].max()+1,300))
for ax,cls,name in zip(axes,[LDA,QDA],['LC (LDA)','QC (QDA)']):
    m=cls().fit(A,yt); pred=m.predict(np.c_[gx.ravel(),gy.ravel()]).reshape(gx.shape)
    ax.contourf(gx,gy,pred,levels=np.arange(.5,6),colors=colors,alpha=.13)
    ax.contour(gx,gy,pred,levels=np.arange(1.5,5),colors='gray',linewidths=.7)
    for i,(label,c) in enumerate(zip(names,colors)):
        ax.scatter(B[yv==i+1,0],B[yv==i+1,1],s=6,c=c,alpha=.45,label=label)
    ax.set(title=name,xlabel='Feature 10',ylabel='Feature 25'); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(out/'boundaries.png',dpi=180); plt.close(fig)
print('Fitting PCA',flush=True)
pca=PCA(svd_solver='full').fit(xt); pt=pca.transform(xt); pv=pca.transform(xv)
# Evaluate every possible PCA dimension. The split is fixed for all comparisons.
curves=[]
for d in range(1,257):
    curves.append({'d':d,**score(pt[:,:d],pv[:,:d])})
    if d%16==0: print('PCA dimension',d,flush=True)
result['pca']=curves; result['pca_variance']=pca.explained_variance_ratio_.tolist()
mda=LDA(n_components=4).fit(xt,yt); mt=mda.transform(xt); mv=mda.transform(xv)
result['mda']=[{'d':d,**score(mt[:,:d],mv[:,:d])} for d in range(1,5)]
def curveplot(data,filename,title):
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,cl in zip(axes,['LC','QC']):
        for split,style in [('train','-'),('test','--')]:
            ax.plot([r['d'] for r in data],[100*r[cl][split] for r in data],style,label=split)
        ax.set(xlabel='Numero de componentes',ylabel='Error (%)',title=cl); ax.grid(alpha=.2); ax.legend()
    fig.suptitle(title); fig.tight_layout(); fig.savefig(out/filename,dpi=180); plt.close(fig)
curveplot(result['pca'],'pca_curves.png','Phoneme: PCA ajustado con training')
curveplot(result['mda'],'mda_curves.png','Phoneme: MDA ajustado con training')
(out/'metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
for method in ['pca','mda']:
    for cl in ['LC','QC']:
        best=min(result[method],key=lambda r:r[cl]['test'])
        print(method,cl,'best',best['d'],best[cl],flush=True)
print('DONE',flush=True)
