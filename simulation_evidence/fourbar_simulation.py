"""Reproducible ideal planar four-bar kinematic simulation.
Outputs six figures and a numerical summary. Lengths are in mm, angles in degrees.
Dependencies: Python 3, numpy, matplotlib. Run: python fourbar_simulation.py
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
D = np.array([100.0, 0.0])
O = np.array([0.0, 0.0])
OUTPUT = 70.0
DESIGNS = {'Original': (30.0, 90.0), 'Modified': (40.0, 85.0)}

def solve(theta_deg, crank, coupler):
    """Vectorized circle intersection: B is left of directed vector A->D."""
    theta = np.deg2rad(np.asarray(theta_deg, dtype=float))
    A = np.stack((crank*np.cos(theta), crank*np.sin(theta)), axis=-1)
    AD = D - A
    dist = np.linalg.norm(AD, axis=-1)
    if np.any((dist >= coupler + OUTPUT) | (dist <= abs(coupler - OUTPUT))):
        raise ValueError('Circles do not intersect in two distinct points')
    unit = AD / dist[..., None]
    a = (coupler**2 - OUTPUT**2 + dist**2) / (2*dist)
    h = np.sqrt(np.maximum(0, coupler**2 - a**2))
    perp = np.stack((-unit[..., 1], unit[..., 0]), axis=-1)
    B = A + a[..., None]*unit + h[..., None]*perp
    phi = np.rad2deg(np.arctan2(B[..., 1], B[..., 0]-D[0]))
    mu = np.rad2deg(np.arccos(np.clip((coupler**2+OUTPUT**2-dist**2)/(2*coupler*OUTPUT),-1,1)))
    return A, B, phi, mu

def configure_plot(design, angle, filename):
    crank, coupler = DESIGNS[design]
    A,B,phi,mu = solve(angle, crank, coupler)
    fig, ax = plt.subplots(figsize=(8.8, 5.0), constrained_layout=True)
    fig.patch.set_facecolor('white')
    ax.set_aspect('equal'); ax.set_xlim(-60,145); ax.set_ylim(-75,100)
    ax.set_xticks(np.arange(-50,151,50)); ax.set_yticks(np.arange(-50,101,50))
    ax.grid(color='#e0e7ee', lw=.75); ax.axhline(0,color='#a3acb9',lw=.8)
    ax.plot([O[0],D[0]],[O[1],D[1]], color='#334155',lw=5,solid_capstyle='round',zorder=2)
    for p,q,color in [(O,A,'#1769aa'),(A,B,'#de8c00'),(D,B,'#a32939')]:
        ax.plot([p[0],q[0]],[p[1],q[1]],color=color,lw=5,solid_capstyle='round',zorder=3)
    for pt, label, offset in [(O,'O',(-12,-15)),(D,'D',(7,-15)),(A,'A',(-14,7)),(B,'B',(7,7))]:
        ax.scatter(*pt,s=75,facecolors='white',edgecolors='#10253f',lw=1.8,zorder=5)
        ax.annotate(label,pt,xytext=offset,textcoords='offset points',fontweight='bold',fontsize=11,zorder=6)
    # Fixed-pivot symbols appear below the fixed joint locations.
    for x in [0,100]:
        ax.plot([x-7,x+7],[-7,-7],color='#334155',lw=1.4)
        for dx in [-5,0,5]: ax.plot([x+dx-2,x+dx+1],[-11,-7],color='#334155',lw=1)
    ax.set_xlabel('x (mm)'); ax.set_ylabel('y (mm)')
    ax.set_title(f'{design} design | input θ = {angle}° | output φ = {float(phi):.2f}°',fontweight='bold',fontsize=12)
    legend = [Line2D([0],[0],color=c,lw=4,label=t) for c,t in [('#334155','O–D: ground'),('#1769aa','O–A: input crank'),('#de8c00','A–B: coupler'),('#a32939','D–B: output rocker')]]
    ax.legend(handles=legend,loc='upper left',bbox_to_anchor=(1.01,1.0),frameon=False,fontsize=9)
    ax.text(1.01,.56, f'Input: CCW about O\nO–D = 100 mm\nO–A = {crank:.0f} mm\nA–B = {coupler:.0f} mm\nD–B = 70 mm\nOutput: angle of D→B',transform=ax.transAxes,va='top',fontsize=9,linespacing=1.6,color='#253547')
    fig.savefig(HERE/filename,dpi=190,bbox_inches='tight',facecolor='white')
    plt.close(fig)

def make_plots(theta, results):
    fig, axs = plt.subplots(1,2,figsize=(11,4.4),constrained_layout=True)
    for name,color in [('Original','#1769aa'),('Modified','#a32939')]:
        A,B,phi,mu = results[name]
        axs[0].plot(theta,phi,label=name,color=color,lw=2)
        axs[1].plot(B[:,0],B[:,1],label=name,color=color,lw=2)
        axs[1].scatter([B[0,0]],[B[0,1]],color=color,s=25)
    axs[0].axhline(90,color='#4b5563',ls='--',lw=1,label='Target limits (90°, 150°)')
    axs[0].axhline(150,color='#4b5563',ls='--',lw=1)
    axs[0].set(xlabel='Input angle θ (degrees, CCW)',ylabel='Output angle φ (degrees from +x)',xlim=(0,360),title='Output rocker angle')
    axs[0].grid(color='#dbe3eb');axs[0].legend(fontsize=8,loc='upper left')
    axs[1].set(xlabel='B x-coordinate (mm)',ylabel='B y-coordinate (mm)',title='Output point B trajectory')
    axs[1].set_aspect('equal',adjustable='box');axs[1].grid(color='#dbe3eb');axs[1].legend(fontsize=8)
    fig.suptitle('Four-bar simulation: original and modified designs',fontweight='bold',fontsize=13)
    fig.savefig(HERE/'comparison_plot.png',dpi=190,bbox_inches='tight',facecolor='white');plt.close(fig)

if __name__ == '__main__':
    theta=np.linspace(0,360,36001)
    results={name:solve(theta,*params) for name,params in DESIGNS.items()}
    for name,angle,fn in [('Original',0,'original_0.png'),('Original',120,'original_120.png'),('Original',330,'original_330.png'),('Modified',0,'modified_0.png'),('Modified',240,'modified_240.png')]:
        configure_plot(name,angle,fn)
    make_plots(theta,results)
    lines=['Ideal planar four-bar simulation; positive intersection of A and D circles.', 'Angles are degrees; lengths and coordinates are millimetres.', 'Input: theta = 60 degrees/s CCW; one revolution takes 6 s.', 'Numerical sweep: 36001 samples, theta 0 to 360 inclusive, step 0.01 degrees.', f'Python {__import__("platform").python_version()}, NumPy {np.__version__}, Matplotlib {matplotlib.__version__}.','']
    for name,(A,B,phi,mu) in results.items():
        imin=int(np.argmin(phi));imax=int(np.argmax(phi)); acute=np.minimum(mu,180-mu)
        lines.extend([name, f'Angle min/max/range = {phi[imin]:.6f}, {phi[imax]:.6f}, {np.ptp(phi):.6f} deg',f'Input theta at min/max = {theta[imin]:.2f}, {theta[imax]:.2f} deg',f'B x bounds = {B[:,0].min():.6f}, {B[:,0].max():.6f} mm',f'B y bounds = {B[:,1].min():.6f}, {B[:,1].max():.6f} mm',f'Transmission angle min/max = {mu.min():.6f}, {mu.max():.6f} deg; min acute = {acute.min():.6f} deg'])
        for a in [0,120,240,330,360]:
            i=int(a*100)
            lines.append(f'theta {a} deg: A=({A[i,0]:.4f}, {A[i,1]:.4f}), B=({B[i,0]:.4f}, {B[i,1]:.4f}), phi={phi[i]:.4f} deg')
        lines.append('')
    (HERE/'numerical_results.txt').write_text('\n'.join(lines),encoding='utf-8')
    print('\n'.join(lines))
