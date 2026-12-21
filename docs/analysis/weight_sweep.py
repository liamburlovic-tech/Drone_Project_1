import math,sys

g=9.81
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'propulsion_calcs.py')).read().split('cases=')[0])
cases={'mid':(0.105,0.045,0.12),'cons':(0.095,0.050,0.15)}
print("auw,thr_mid,thr_cons,t_mid,t_cons")
for auw in [1.4,1.5,1.6,1.68,1.7,1.8,1.9,2.0,2.1]:
    row=[auw]
    res={}
    for name,(CT,CP,R) in cases.items():
        Th=auw*g/4; lo,hi=0.5,14.0
        for _ in range(100):
            v=(lo+hi)/2
            if solve(v,CT,CP,R)[1]<Th: lo=v
            else: hi=v
        n,T,I,P=solve(v,CT,CP,R)
        res[name]=(v/14.0*100, 59.2/(4*P+18)*60)
    print(f"{auw},{res['mid'][0]:.0f},{res['cons'][0]:.0f},{res['mid'][1]:.1f},{res['cons'][1]:.1f}")
