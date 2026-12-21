import math
g=9.81; rho=1.225; D=0.254
KV=920; Kt=60/(2*math.pi*KV)
AUW=1.68; Vbat=14.8
def solve(Veff, CT, CP, R=0.12, I0=0.6):
    # find n (rev/s) where motor torque == prop torque
    lo,hi=1,400
    for _ in range(200):
        n=(lo+hi)/2
        Vemf=n*60/KV
        I=(Veff-Vemf)/R
        Qm=(I-I0)*Kt
        Qp=CP*rho*n**2*D**5/(2*math.pi)
        if Qm>Qp: lo=n
        else: hi=n
    n=(lo+hi)/2; Vemf=n*60/KV; I=(Veff-Vemf)/R
    T=CT*rho*n**2*D**4
    return n,T,I,Veff*I
cases={'mid':(0.105,0.045,0.12),'low-thrust':(0.095,0.050,0.15),'high-thrust':(0.115,0.040,0.10)}
Vload=14.0
for name,(CT,CP,R) in cases.items():
    n,Tmax,Imax,Pmax=solve(Vload,CT,CP,R)
    Th=AUW*g/4
    # hover: find Veff
    lo,hi=0.5,Vload
    for _ in range(100):
        v=(lo+hi)/2
        if solve(v,CT,CP,R)[1]<Th: lo=v
        else: hi=v
    nh,Th2,Ih,Ph=solve(v,CT,CP,R)
    TW=4*Tmax/(AUW*g)
    Ptot=4*Ph+15+3
    E=5.0*14.8*0.80
    print(f"{name}: Tmax/motor={Tmax:.1f}N ({Tmax/g*1000:.0f}g) rpm={n*60:.0f} I={Imax:.1f}A P={Pmax:.0f}W | T/W={TW:.2f} | hover thr={v/Vload*100:.0f}% rpm={nh*60:.0f} ({nh:.0f}Hz, BPF {2*nh:.0f}Hz) I={Ih:.1f}A/motor Ptot={Ptot:.0f}W t={E/Ptot*60:.1f}min")
# arm modal
for E_GPa in (70,90,110):
    for tip_g in (106,91):
        Dt,dt=16e-3,14e-3; L=0.170
        I=math.pi/64*(Dt**4-dt**4); EI=E_GPa*1e9*I
        k=3*EI/L**3
        A=math.pi/4*(Dt**2-dt**2); mb=A*L*1550
        m=tip_g/1000+0.236*mb
        f=math.sqrt(k/m)/(2*math.pi)
        print(f"E={E_GPa} tip={tip_g}g: k={k:.0f}N/m f1={f:.0f}Hz beam={mb*1000:.1f}g")
# clamp compliance: what root rotational stiffness halves margin? effective series spring
