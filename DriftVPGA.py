import numpy as np
import matplotlib.pyplot as plt
data_files=[('wow.dat','o','WOWE'),('wiwowf.dat','^','WOW')]
plt.figure(figsize=(10,6))
for name,marker,label in data_files:
    try:
        print(f"Reading {name}")
        with open(name) as n:
            lines=n.readlines()
        pga=[]
        drift=[]
        for line in lines:
            part=line.strip().split()
            if len(part)<2:
                continue
            try:
                pga.append(float(part[0]))
                drift.append(float(part[1]))
            except ValueError:
                continue
        print(f"{name} has {len(drift)} datas")
        if pga and drift:
            plt.scatter(pga,drift,label=label,marker=marker)
        else:
            print("Value error")
    except Exception as e:
        print(f"The error in {name} is due to {e}")
    
limit=[
    (0.21,'DL','red'),
    (0.685,'SD','blue'),
    (1.37,'NC','green')
]
hs_label=[]
hs_handle=[]
for y,label,color in limit:
    h=plt.axhline(y,label=label,color=color,linestyle=':',linewidth=4)
    hs_label.append(label)

plt.xlabel('PGA(g)',fontsize=12)
plt.ylabel('Drift(%)',fontsize=12)
plt.grid(True,alpha=0.6,linestyle='--')
plt.legend(fontsize=12,loc='upper right',frameon=True)
plt.xlim(0,1)
plt.ylim(0,10)
plt.tight_layout()
plt.show()
        
    
