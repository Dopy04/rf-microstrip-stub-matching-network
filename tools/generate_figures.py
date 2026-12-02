#!/usr/bin/env python3
"""Regenerate the original illustrative graphics for the RF matching report.

These figures are engineering illustrations, NOT extracted fabrication layers
or measured RF data. Source calculation and PCB coordinates are documented in
docs/design_data.json and docs/design_review.md.
"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
DATA = json.loads((ROOT / "docs" / "design_data.json").read_text())

# Functional matching topology
fig, ax = plt.subplots(figsize=(12.5, 4))
ax.plot([0.6, 10.8], [2, 2], lw=13, color="#214f75", solid_capstyle="round")
ax.plot([5.75, 5.75], [2, 0.65], lw=13, color="#214f75", solid_capstyle="butt")
ax.add_patch(Rectangle((0.3,1.66),1.0,0.68,fc="#e6edf2",ec="#1d2c39",lw=2))
ax.add_patch(Rectangle((10.2,1.66),1.0,0.68,fc="#e6edf2",ec="#1d2c39",lw=2))
ax.plot([5.4,6.1],[0.65,0.65],color="#1d2c39",lw=2)
ax.text(0.8,2.7,"J1 · VNA",ha="center",fontsize=13)
ax.text(10.7,2.7,"J2 · Complex load",ha="center",fontsize=13)
ax.text(5.75,2.55,"T-junction",ha="center",fontsize=13)
ax.text(6.08,0.8,"Open-circuit stub",va="center",fontsize=12)
ax.annotate("",xy=(5.75,2.12),xytext=(10.5,2.12),arrowprops={"arrowstyle":"<->","lw":1.3,"color":"#b44b40"})
ax.text(8.15,2.3,"d (from load)",ha="center",fontsize=12,color="#b44b40")
ax.annotate("",xy=(5.35,0.65),xytext=(5.35,2),arrowprops={"arrowstyle":"<->","lw":1.3,"color":"#b44b40"})
ax.text(5.15,1.25,"l",ha="right",fontsize=13,color="#b44b40")
ax.set(xlim=(0,11.5),ylim=(0,3.2))
ax.axis("off")
fig.savefig(OUT/"matching_topology.png",dpi=180,bbox_inches="tight")
plt.close(fig)

# Reconstructed Smith-like reflection-coefficient locus, with exact y(d).
zL=complex(DATA["load_ohm"]["real"],DATA["load_ohm"]["imag"])/DATA["reference_impedance_ohm"]
yL=1/zL
d = np.linspace(0,0.49999,1400)
t=np.tan(2*np.pi*d)
yd=(yL+1j*t)/(1+1j*yL*t)
gamma=(1-yd)/(1+yd)
fig,ax=plt.subplots(figsize=(8,8))
ax.add_patch(Circle((0,0),1,fill=False,color="#252b32",lw=2))
for g in [0.2,0.5,1.0,2.0,5.0]:
    center=(-g/(g+1),0)
    radius=1/(g+1)
    ax.add_patch(Circle(center,radius,fill=False,edgecolor="#ced7df",lw=0.9))
for b in [-5,-3,-1,1,3,5]:
    vals=np.linspace(0,30,300)
    y=vals+1j*b
    gam=(1-y)/(1+y)
    ax.plot(gam.real,gam.imag,color="#e1e6eb",lw=0.9)
ax.plot(gamma.real,gamma.imag,lw=2.2,color="#316d94",label="Constant |reflection| path")
for key, label in [("smith_ideal_solution_A","A"),("smith_ideal_solution_B","B")]:
    pos=DATA[key]["d_lambda_g"]
    y=(yL+1j*np.tan(2*np.pi*pos))/(1+1j*yL*np.tan(2*np.pi*pos))
    g=(1-y)/(1+y)
    ax.plot([g.real],[g.imag],"o",ms=9,color="#d25241")
    ax.annotate(label,(g.real,g.imag),xytext=(8,12),textcoords="offset points",fontsize=14,weight="bold")
gl=(1-yL)/(1+yL)
ax.plot(gl.real,gl.imag,"s",ms=7,color="#243b4c")
ax.annotate("Load", (gl.real,gl.imag),xytext=(8,-20),textcoords="offset points",fontsize=12)
ax.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12),aspect="equal")
ax.grid(alpha=0.12)
ax.set_title("Numerical Smith-chart trajectory · 2 GHz",fontsize=15)
ax.set_xlabel("Reflection coefficient, Re(Γ)")
ax.set_ylabel("Reflection coefficient, Im(Γ)")
fig.tight_layout()
fig.savefig(OUT/"smith_solution_locus.png",dpi=170)
plt.close(fig)

# Simplified routing geometry from the saved coordinates, NOT Gerber artwork.
w=DATA["board_measured_from_kicad"]["outline_width_mm"]
h=DATA["board_measured_from_kicad"]["outline_height_mm"]
trace=DATA["board_measured_from_kicad"]["top_RF_trace_width_mm"]
tee_x=21.5; tee_y=9.0
fig,ax=plt.subplots(figsize=(10.5,8.5))
ax.add_patch(Rectangle((0,0),w,h,facecolor="#e8f3ed",edgecolor="#2f4144",lw=2))
ax.plot([tee_x-20,tee_x+25.9675],[tee_y,tee_y],lw=trace*7,color="#b77844",solid_capstyle="butt")
ax.plot([tee_x,tee_x],[tee_y,tee_y+23.81],lw=trace*7,color="#b77844",solid_capstyle="butt")
ax.add_patch(Rectangle((tee_x-20-0.8,tee_y-2.8),3.7,5.6,facecolor="#d6dbe0",edgecolor="#596a7a",lw=1))
ax.add_patch(Rectangle((tee_x+25.9675-2.5,tee_y-2.8),3.7,5.6,facecolor="#d6dbe0",edgecolor="#596a7a",lw=1))
ax.annotate("J1 / VNA",(tee_x-20,tee_y-4),ha="left",fontsize=11)
ax.annotate("J2 / load",(tee_x+25.9675,tee_y-4),ha="right",fontsize=11)
ax.annotate("Open end",(tee_x+3,tee_y+24),fontsize=12,color="#43545b")
ax.set_xlim(-2,w+2);ax.set_ylim(h+2,-2)
ax.set_aspect("equal")
ax.set_title("Illustrative KiCad RF routing · not a fabrication plot")
ax.set_xlabel("PCB x (mm)");ax.set_ylabel("PCB y (mm)")
ax.grid(alpha=0.12)
fig.tight_layout()
fig.savefig(OUT/"pcb_routing_overview.png",dpi=170)
plt.close(fig)
print("Created matching_topology.png, smith_solution_locus.png, pcb_routing_overview.png")
