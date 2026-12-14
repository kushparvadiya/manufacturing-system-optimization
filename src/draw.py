from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import ezdxf
from src.model import ROOT,GROUPS,loads,A

def run():
    fig,ax=plt.subplots(figsize=(8,4)); ax.bar(['Baseline','Redesign'],[840,1260],color=['#64748b','#087e8b']);ax.axhline(A['demand'],ls='--',color='#b45309',label='Demand');ax.set_ylabel('Theoretical pens per shift');ax.legend();fig.tight_layout();fig.savefig(ROOT/'figures/capacity.png',dpi=160);plt.close(fig)
    for name,g in GROUPS.items():
        doc=ezdxf.new();doc.units=6;m=doc.modelspace();fig,ax=plt.subplots(figsize=(9,4))
        def rect(x,y,w,h,label):
            m.add_lwpolyline([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],close=True);m.add_text(label,dxfattribs={'height':.16,'insert':(x+.1,y+.4)});ax.add_patch(Rectangle((x,y),w,h,fill=False,edgecolor='#087e8b',lw=2));ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=9)
        rect(0,0,12,5,'');rect(.4,2,1.5,1,'Input');rect(10.1,2,1.5,1,'Output')
        for i,t in enumerate(loads(g)):rect(2.2+i*1.9,2,1.5,1,f'S{i+1}: {t:g}s')
        ax.set(xlim=(-.3,12.3),ylim=(-.3,5.3),aspect='equal',xlabel='Metres',ylabel='Metres',title=f'{name}: conceptual layout (12 m x 5 m)');fig.tight_layout()
        for ext in ['png','svg']:fig.savefig(ROOT/f'figures/{name.lower()}_layout.{ext}',dpi=160)
        doc.saveas(ROOT/f'cad/{name.lower()}.dxf');assert not ezdxf.readfile(ROOT/f'cad/{name.lower()}.dxf').audit().errors;plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,2));ax.axis('off'); labels=['Receive','Feed barrel','Insert refill','Fit spring','Attach tip','Fit cap','Inspect','Pack','Ship'];
    for i,label in enumerate(labels):
        ax.text(i/9+.05,.5,label,ha='center',va='center',fontsize=8,bbox=dict(boxstyle='round',fc='#e5f1f2',ec='#087e8b'),transform=ax.transAxes)
        if i<8:ax.annotate('',xy=((i+1)/9+.008,.5),xytext=(i/9+.092,.5),xycoords='axes fraction',arrowprops=dict(arrowstyle='->'))
    fig.savefig(ROOT/'figures/flow.png',dpi=180,bbox_inches='tight');fig.savefig(ROOT/'figures/flow.svg',bbox_inches='tight');plt.close(fig)
if __name__=='__main__':run()
