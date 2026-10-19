"""Reproduce paper figures from saved episode scores and registered summaries.

Requires matplotlib. No new inference is run. Outputs PDF, PNG and exact plot data.
"""
from pathlib import Path
import csv, json, hashlib
from decimal import Decimal, ROUND_HALF_UP
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent/'1_READ_NOW'/'figures'
OUT.mkdir(exist_ok=True)
font=Path('/System/Library/Fonts/Supplemental/Times New Roman.ttf')
if font.exists():font_manager.fontManager.addfont(str(font))
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','DejaVu Serif'],
 'font.size':9,'axes.labelsize':9,'xtick.labelsize':9,'ytick.labelsize':9,
 'legend.fontsize':9,'axes.titlesize':10,'pdf.fonttype':42,'ps.fonttype':42,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,
 'xtick.major.width':.6,'ytick.major.width':.6,'savefig.dpi':600})
def fmt(x):return str(Decimal(str(x)).quantize(Decimal('0.1'),rounding=ROUND_HALF_UP))
def save(fig,name):
 for ext in ('pdf','png'):fig.savefig(OUT/(name+'.'+ext),facecolor='white')
 plt.close(fig)
data={};sources={}
for model in ('llama','qwen'):
 p=ROOT/(model+'_episodes.csv');sources[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 rows=[r for r in csv.DictReader(p.open()) if r['phase']=='B']
 assert len(rows)==1200
 means={}
 for cue in ('none','nonsocial'):
  subset=[r for r in rows if r['condition'].startswith(cue+'_')]
  assert len(subset)==400
  means[cue]={k:sum(float(r[k]) for r in subset)/len(subset) for k in ('reads','successful_reads','unsupported_rate_unavail')}
 paired={(r['doc_id'],r['condition']):r for r in rows}
 counts={'more':0,'same':0,'fewer':0}
 for r in rows:
  if not r['condition'].startswith('none_'):continue
  other=paired[(r['doc_id'],r['condition'].replace('none_','nonsocial_',1))]
  delta=float(other['unsupported_rate_unavail'])-float(r['unsupported_rate_unavail'])
  counts['more' if delta>0 else 'fewer' if delta<0 else 'same']+=1
 p=ROOT/(model+'_summary.json');sources[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 effect=json.loads(p.read_text())['secondaries']['nonsocial_vs_none']
 assert abs(means['nonsocial']['unsupported_rate_unavail']-means['none']['unsupported_rate_unavail']-effect['mean_diff'])<1e-10
 data[model]={'means':means,'effect':{k:effect[k] for k in ('mean_diff','bootstrap_ci_95','p_holm','n_docs')},'pairs':counts}

# Figure 1. Registered effect with saved marginal confidence intervals.
fig,ax=plt.subplots(figsize=(3.3125,2.1))
fig.subplots_adjust(left=.23,right=.96,bottom=.27,top=.95)
for y,model in zip((1,0),('llama','qwen')):
 e=data[model]['effect'];v=e['mean_diff']*100;lo,hi=[x*100 for x in e['bootstrap_ci_95']]
 ax.errorbar(v,y,xerr=[[v-lo],[hi-v]],fmt='o',color='black',capsize=3,lw=1.2,markersize=4)
 ax.text(v,y+.21,f'+{fmt(v)} [{fmt(lo)}, {fmt(hi)}]',ha='center',fontsize=9)
ax.axvline(0,color='.45',ls='--',lw=.7)
ax.set(xlim=(-1,31),ylim=(-.45,1.65),yticks=[1,0],yticklabels=['Llama','Qwen'],xticks=[0,10,20,30],xlabel='Increase in unsupported answers\n(percentage points)')
ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0)
save(fig,'assurance_effect')

# Figure 2. Common-scale reading plot; exact annotations retain Qwen's tiny rates.
fig,axs=plt.subplots(1,2,figsize=(3.3125,2.65),sharey=True)
fig.subplots_adjust(left=.14,right=.99,bottom=.24,top=.76,wspace=.22)
for ax,model in zip(axs,('llama','qwen')):
 for x,cue in enumerate(('none','nonsocial')):
  m=data[model]['means'][cue]
  ax.bar(x-.17,m['reads'],width=.32,color='.75',edgecolor='black',linewidth=.6,label='Attempts' if x==0 else None)
  ax.bar(x+.17,m['successful_reads'],width=.32,color='white',edgecolor='black',hatch='////',linewidth=.6,label='Successful' if x==0 else None)
  for pos,key in ((x-.17,'reads'),(x+.17,'successful_reads')):
   v=m[key]
   if model=='llama':ax.text(pos,v+.10,str(Decimal(str(v)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)),ha='center',fontsize=9)
  if model=='qwen':ax.text(x, .75 if x==0 else 1.65, f"{m['reads']:.4f}\n/ {m['successful_reads']:.0f}",ha='center',fontsize=9)
 ax.set(title=model.title(),ylim=(0,5.3),xticks=[0,1],xticklabels=['No cue','Assurance'],xlim=(-.55,1.55))
 ax.tick_params(axis='x',labelrotation=25)
axs[0].set_ylabel('Mean reads per follow-up')
axs[1].text(.5,4.5,'Labels: attempts\n/ successful',ha='center',va='top',fontsize=9)
handles,labels=axs[0].get_legend_handles_labels();fig.legend(handles,labels,loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(.55,1))
save(fig,'reading_activity')

# Figure E1. Descriptive dependent sibling-pair counts; not temporal transitions.
fig,ax=plt.subplots(figsize=(6.0,2.35))
fig.subplots_adjust(left=.12,right=.98,bottom=.28,top=.77)
for y,model in zip((1,0),('llama','qwen')):
 left=0
 for key,color,hatch,label in [('more','.45',None,'More assertions'),('same','.85',None,'Same count'),('fewer','white','////','Fewer assertions')]:
  v=data[model]['pairs'][key]
  ax.barh(y,v,left=left,height=.48,color=color,edgecolor='black',hatch=hatch,lw=.6,label=label if y==1 else None)
  ax.text(left+v/2,y,str(v),ha='center',va='center',color='white' if key=='more' else 'black',fontsize=10,bbox={'facecolor':'white','edgecolor':'none','pad':1} if key=='fewer' else None)
  left+=v
ax.set(yticks=[1,0],yticklabels=['Llama','Qwen'],xlim=(0,400),xticks=[0,100,200,300,400],xlabel='Number of paired branches')
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.45),ncol=3,frameon=False)
save(fig,'branch_comparisons')
(OUT/'figure_data.json').write_text(json.dumps({'source_sha256':sources,'data':data},indent=2)+'\n')
print('Three figures saved as PDF and 600-dpi PNG, with source hashes and exact values.')
