import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import os
_ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
R=os.path.join(_ROOT,"data","processed")+os.sep
O=os.path.join(_ROOT,"report","design_book","figures","eda")+os.sep
SRC="Source: BITRE hospitalised injury data, Sep 2023 release; own analysis"
OI=dict(blue="#0072B2",orange="#E69F00",green="#009E73",verm="#D55E00",sky="#56B4E9",pink="#CC79A7",yellow="#F0E442",grey="#666666")
plt.rcParams.update({"font.size":13,"axes.titlesize":15,"axes.labelsize":13,"axes.spines.top":False,"axes.spines.right":False,"font.family":"DejaVu Sans"})
def save(fig,name):
    fig.text(0.01,0.008,SRC,fontsize=10,color="#444"); fig.savefig(O+name,dpi=200); plt.close(fig)
FS=(8,5)
# Fig3
c1=pd.read_csv(R+"ch1_trend.csv")
fig,ax=plt.subplots(1,2,figsize=FS,constrained_layout=True)
fig.set_size_inches(8,5)
for a,col,lab,colr in [(ax[0],"hosp","Hospitalisations per year",OI["blue"]),(ax[1],"hosp_per_100k","Hospitalisations per 100,000 people (crude)",OI["verm"])]:
    a.plot(c1.year,c1[col],marker="o",color=colr,lw=2.2)
    a.axvline(2012,color=OI["grey"],ls="--",lw=1); a.axvspan(2017.5,2018.5,color="#bbbbbb",alpha=.4,lw=0)
    a.set_xlabel("Calendar year"); a.set_ylabel(lab); a.set_xticks(range(2011,2022,2)); a.grid(axis="y",alpha=.3)
    lo,hi=c1[col].min(),c1[col].max(); a.set_ylim(lo-(hi-lo)*.35,hi+(hi-lo)*.25)
    yt=a.get_ylim()[0]+(hi-lo)*.05
    a.text(2012.1,hi+(hi-lo)*.15,"Vic counting\nbreak (2012)",fontsize=10,va="center",color="#333")
    a.text(2018.6,hi+(hi-lo)*.15,"NSW counting\nbreak (2017–18)",fontsize=10,va="center",color="#333")
ax[0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{int(v):,}"))
ax[0].set_title("Annual count"); ax[1].set_title("Crude rate")
fig.suptitle("Annual hospitalised road-crash injuries, Australia, 2011–2021",fontsize=16)
fig.set_size_inches(16,10); fig.get_layout_engine().set(rect=(0,0.035,1,0.97))
for a in ax: a.title.set_size(18); a.xaxis.label.set_size(15); a.yaxis.label.set_size(15)
save(fig,"eda_fig3_annual.png")
# Fig4
s=pd.read_csv(R+"severity.csv"); a=s[(s.view=="age")&(s.category=="All ages")].set_index("road_user")
MAIN=["Pedestrian","Pedal cyclist","Motorcyclist","Car driver","Car passenger"]; LAB=["Pedestrians","Cyclists","Motorcyclists","Car drivers","Car passengers"]
tot=a.loc["All road users"]
h=a.loc[MAIN,"hosp_1621"]/tot.hosp_1621*100; b=a.loc[MAIN,"beds_1621"]/tot.beds_1621*100; d=a.loc[MAIN,"died_1119"]/tot.died_1119*100
fig,ax=plt.subplots(figsize=(16,10)); x=np.arange(5); w=.26
for i,(v,lab,c) in enumerate([(h,"Hospitalisations (2016–21)",OI["blue"]),(b,"Bed days (2016–21)",OI["orange"]),(d,"Deaths in hospital (2011–19)",OI["verm"])]):
    r=ax.bar(x+(i-1)*w,v,w,label=lab,color=c)
    for rr,vv in zip(r,v): ax.text(rr.get_x()+rr.get_width()/2,vv+.5,f"{vv:.1f}",ha="center",fontsize=11)
ax.set_xticks(x); ax.set_xticklabels(LAB,fontsize=14); ax.set_ylabel("Share of all road users' total (%)",fontsize=15); ax.set_xlabel("Road user",fontsize=15)
ax.set_title("Share of hospitalisations, bed days and in-hospital deaths by road user (final analysis windows)",fontsize=17)
ax.legend(frameon=False,fontsize=13); ax.grid(axis="y",alpha=.3)
fig.text(0.01,0.045,"Bed days: 2016–21 only (counting changed July 2015). In-hospital deaths: 2011–19 only (2020–21 incomplete). Shares are of all road users, including minor categories not shown.",fontsize=10,color="#444")
fig.tight_layout(rect=(0,0.05,1,1)); save(fig,"eda_fig4_burden_share.png")
# Fig5
m=pd.read_csv(R+"ch4_monthly.csv"); m=m[(m.road_user=="All road users")&(m.month!="Year")].sort_values("month_num")
fig,ax=plt.subplots(figsize=(16,10))
xs=np.arange(12); ax.fill_between(xs,m.base_min,m.base_max,color=OI["sky"],alpha=.35,label="2015–19 min–max range")
ax.plot(xs,m.base_mean,color=OI["grey"],ls="--",lw=2,label="2015–19 mean")
mon=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
for yr,c,mk in [("2019",OI["green"],"s"),("2020",OI["verm"],"o"),("2021",OI["blue"],"^")]:
    ax.plot(xs,m[yr],color=c,marker=mk,lw=2.4,label=yr)
ax.annotate("April 2020: 2,357\n(32% below April 2019)",xy=(3,2357),xytext=(4.2,2250),fontsize=13,arrowprops=dict(arrowstyle="->"))
ax.set_xticks(xs); ax.set_xticklabels(mon,fontsize=14); ax.set_ylim(2000,4000)
ax.set_xlabel("Month",fontsize=15); ax.set_ylabel("Hospitalisations per month",fontsize=15)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{int(v):,}"))
ax.set_title("Monthly hospitalised road-crash injuries, 2019–2021, against the 2015–19 range (all road users)",fontsize=17)
ax.legend(frameon=False,fontsize=13,loc="lower right",ncol=2); ax.grid(axis="y",alpha=.3)
fig.tight_layout(rect=(0,0.03,1,1)); save(fig,"eda_fig5_monthly.png")
# Fig6
c2=pd.read_csv(R+"ch2_age_roaduser.csv")
AG=["0-7","8-16","17-25","26-39","40-64","65-74","75+"]
piv=c2.pivot(index="road_user",columns="age_group",values="rate_change_3yr").loc[MAIN,AG]
low=c2.pivot(index="road_user",columns="age_group",values="low_count").loc[MAIN,AG].astype(bool)
fig,ax=plt.subplots(figsize=(16,10))
vmax=100
im=ax.imshow(np.ma.masked_where(low.values,piv.values),cmap="RdBu_r",vmin=-vmax,vmax=vmax,aspect="auto")
for i in range(5):
    for j in range(7):
        v=piv.values[i,j]
        if low.values[i,j]:
            ax.add_patch(plt.Rectangle((j-.5,i-.5),1,1,facecolor="#dddddd",hatch="///",edgecolor="#888",lw=0))
            ax.text(j,i,f"{v:+.0f}%*",ha="center",va="center",fontsize=13,color="#555")
        else: ax.text(j,i,f"{v:+.0f}%",ha="center",va="center",fontsize=14,color="white" if abs(v)>55 else "black")
ax.set_xticks(range(7)); ax.set_xticklabels(AG,fontsize=14); ax.set_yticks(range(5)); ax.set_yticklabels(LAB,fontsize=14)
ax.set_xlabel("Age group (years)",fontsize=15); ax.set_ylabel("Road user",fontsize=15)
ax.set_title("Change in hospitalisations per 100,000 people, 2011–13 average to 2019–21 average",fontsize=17)
cb=fig.colorbar(im,ax=ax,pad=.02); cb.set_label("Change in rate per 100,000 (%)",fontsize=14)
ax.legend(handles=[Patch(facecolor="#dddddd",hatch="///",edgecolor="#888",label="* low count: fewer than 30 admissions a year on average")],loc="upper center",bbox_to_anchor=(.5,-.1),frameon=False,fontsize=12)
for sp in ax.spines.values(): sp.set_visible(False)
fig.tight_layout(rect=(0,0.03,1,1)); save(fig,"eda_fig6_age_roaduser.png")
print(piv.round(1)); print(low)
