from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

base=Path(r'D:/RI-Assignment'); ev=base/'simulation_evidence'
doc=Document(); sec=doc.sections[0]
sec.top_margin=Cm(2); sec.bottom_margin=Cm(2); sec.left_margin=Cm(2.2); sec.right_margin=Cm(2.2)
styles=doc.styles
for nm in ['Normal','Title','Heading 1','Heading 2','Caption']:
 s=styles[nm]; s.font.name='Times New Roman'; s.font.color.rgb=RGBColor.from_string('000000')
styles['Normal'].font.size=Pt(11); styles['Normal'].paragraph_format.space_after=Pt(5); styles['Normal'].paragraph_format.line_spacing=1.08
for nm,size in [('Title',18),('Heading 1',14),('Heading 2',12),('Caption',10)]: styles[nm].font.size=Pt(size)
styles['Heading 1'].paragraph_format.space_before=Pt(10); styles['Heading 1'].paragraph_format.space_after=Pt(5)
styles['Heading 2'].paragraph_format.space_before=Pt(7); styles['Heading 2'].paragraph_format.space_after=Pt(3)
styles['Title'].paragraph_format.space_after=Pt(8)
foot=sec.footer.paragraphs[0]; foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=foot.add_run('Robotics Intelligence Assignment  •  '); r.font.size=Pt(9)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); foot._p.append(fld)

def para(t='',boldlead=None):
 p=doc.add_paragraph()
 if boldlead and t.startswith(boldlead): p.add_run(boldlead).bold=True; p.add_run(t[len(boldlead):])
 else: p.add_run(t)
 return p

def heading(t,level=1): doc.add_heading(t,level=level)
def table(headers,rows,widths=None):
 t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=True
 for i,h in enumerate(headers): t.rows[0].cells[i].text=h
 for cell in t.rows[0].cells:
  cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
  for r in cell.paragraphs[0].runs: r.bold=True
  tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),'E7EDF2'); tcPr.append(sh)
 trPr=t.rows[0]._tr.get_or_add_trPr(); repeat=OxmlElement('w:tblHeader'); repeat.set(qn('w:val'),'true'); trPr.append(repeat)
 for row in rows:
  cells=t.add_row().cells
  for i,v in enumerate(row):
   cells[i].text=str(v); cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
 for row in t.rows:
  for cell in row.cells:
   for p in cell.paragraphs:
    p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2)
    for run in p.runs: run.font.size=Pt(10)
 doc.add_paragraph().paragraph_format.space_after=Pt(0)
 return t

def fig(name,caption,width=6.35):
 p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1); p.add_run().add_picture(str(ev/name), width=Inches(width))
 p=doc.add_paragraph(caption,style='Caption'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(6)

doc.add_heading('M.Tech Robotics Intelligence Simulation Assignment',0)
para('Four-bar crank–rocker for a robotic transfer sweep')
heading('1. Student and project details')
table(['Field','Details'],[['Student name','________________________________________'],['Registration number','________________________________________'],['Project title','Four-bar crank–rocker for a robotic transfer sweep'],['Simulation software','Python 3.13.2, NumPy 2.5.2 and Matplotlib 3.11.1'],['Date of submission','________________________________________']])
heading('2. Application and problem description')
heading('2.1 Robotic task',2)
para('A planar transfer arm must sweep an end-effector support between two angular stations. For this example the specified stations are 90° and 150°, measured counter-clockwise from the positive x-axis at the output pivot. These are assumed design targets for this open-ended assignment, not dimensions supplied in the template. The output point B represents a point on the support; grasping, payload dynamics and a complete robot are outside this kinematic model.')
heading('2.2 Suitability of the tool',2)
para('A Python numerical model solves the closed-loop geometry at each input angle. NumPy provides repeatable calculations, and Matplotlib produces configuration views and motion plots. The resulting figures are generated simulation frames, not screenshots from a commercial mechanism package. This approach is suitable for comparing planar geometry, but it does not calculate contact forces or dynamics [2, 3].')
heading('2.3 Input and output',2)
para('The motor drives crank O–A counter-clockwise through one full revolution at 60°/s. Coupler A–B drives rocker D–B, which oscillates about fixed pivot D. The measured output is rocker angle φ and the position of point B. The required motion is a repeatable sweep through both chosen station angles.')
heading('3. Mechanism design and configuration')
heading('3.1 Links, joints and mechanism',2)
para('Figure 1 defines the original linkage. O and D are fixed revolute pivots; A and B are moving revolute joints. The ground, input, coupler and output are identified by colour and legend.')
fig('original_0.png','Figure 1. Original mechanism and link/joint labels at θ = 0°.')
table(['Element','Type / location','Role'],[['O–D','Fixed ground link, O = (0, 0), D = (100, 0) mm','Supports the two fixed pivots'],['O–A','Input crank, revolute joints at O and A','Converts motor rotation to coupler motion'],['A–B','Coupler, revolute joints at A and B','Transfers motion between crank and rocker'],['D–B','Output rocker, revolute joint at D','Produces the angular transfer sweep; B is the tracing point']])
heading('3.2 Dimensions and design parameters',2)
table(['Parameter','Original value','Unit'],[['Ground link O–D','100','mm'],['Input crank O–A','30','mm'],['Coupler A–B','90','mm'],['Output rocker D–B','70','mm'],['O and D coordinates','(0, 0) and (100, 0)','mm'],['Chosen station angles','90 and 150','degrees']])
heading('3.3 Design rationale',2)
para('The ground pivots establish a compact 100 mm base, while a 70 mm rocker defines the output radius. The 30 mm crank is the shortest link and is adjacent to ground. Revolute joints allow a one-degree-of-freedom planar mechanism. For the original, shortest + longest = 30 + 100 = 130 mm, less than 70 + 90 = 160 mm. This strict Grashof condition and the selected ground link support a crank–rocker arrangement [1]. The dimensions are a design choice for the example; their ability to meet the assumed targets is tested below.')
heading('4. Simulation procedure')
para('1. Fix O = (0, 0) and D = (100, 0) mm. Define the four rigid link lengths and the four revolute joints. Set θ = 0° on the positive x-axis, increasing counter-clockwise.')
para('2. For each input angle θ, calculate A = (a cos θ, a sin θ), where a is the crank length. Construct circles centred at A and D with radii b (coupler) and c (rocker), respectively. Select the intersection B to the left of the directed line A→D, consistently retaining this assembly branch.')
para('3. Calculate φ = atan2(Bᵧ − Dᵧ, Bₓ − Dₓ), and record B and φ. Sweep θ from 0° to 360° inclusive in 0.01° steps. Repeat after changing a and b, with the same fixed pivots, speed and branch. Draw the configurations and plot the recorded outputs.')
para('For reproduction, let d = |D − A|, e = (D − A)/d, q = (b² − c² + d²)/(2d), h = √(b² − q²), and e⊥ = (−eᵧ, eₓ). The selected intersection is B = A + qe + he⊥. A valid non-tangent closure requires |b − c| < d < b + c.')
table(['Simulation setting','Value / description'],[['Input link / joint','O–A driven at O'],['Input direction and speed','Constant 60°/s counter-clockwise'],['Duration and sampling','6 s, 36,001 configurations, 0.01° per step (1/6000 s)'],['Output observed','Rocker angle φ and position B; motion curves and frames'],['Model assumptions','Rigid links, ideal planar revolute joints, no load, clearance, friction or collisions']])
heading('5. Simulation results – original design')
para('The following views are actual rendered outputs of the numerical simulation, at three different input positions. They are plotted configurations rather than a graphical simulator interface.')
fig('original_0.png','Figure 2. Initial configuration: θ = 0°, φ = 99.99°.')
fig('original_120.png','Figure 3. Intermediate configuration: θ = 120°, φ = 117.68°.')
fig('original_330.png','Figure 4. Near the end of the input cycle: θ = 330°, φ = 115.15°.')
heading('5.1 Motion observed',2)
para('The output first decreases from 99.99° to 92.05° at θ ≈ 35.66°, then increases to 143.82° at θ ≈ 223.53°, and finally decreases to 99.99° at θ = 360°. Thus the rocker reverses twice and pauses instantaneously at each extreme; the motor continues rotating. The angular span is 51.77°. The linkage returns to its initial geometry after one input revolution, but it does not reach either assumed station: it misses 90° by 2.05° and 150° by 6.18°.')
heading('5.2 Output motion and trajectory',2)
fig('comparison_plot.png','Figure 5. Simulated rocker angle and point B path over one complete cycle.',6.5)
para('Point B is constrained to a circle of radius 70 mm centred at D. Both designs trace an arc of that same circle; their angular coverage differs. At θ = 0°, the original B is (87.86, 68.94) mm; at θ = 120°, it is (67.48, 61.99) mm. The curves and bounds are sampled outputs, with angular extrema rounded to 0.01°.')
heading('6. Design modification and comparison')
table(['Parameter','Original','Modified','Reason'],[['Crank O–A','30 mm','40 mm','Increase the input excursion to enlarge the rocker sweep.'],['Coupler A–B','90 mm','85 mm','Shift and widen the angular sweep while maintaining full-cycle closure.']])
para('The ground and rocker remain 100 mm and 70 mm, respectively. The modified strict Grashof check is 40 + 100 = 140 mm < 70 + 85 = 155 mm. The numerical closure check below also confirms that the selected branch exists throughout the sampled cycle.')
heading('6.1 Modified mechanism configurations',2)
fig('modified_0.png','Figure 6. Modified mechanism at θ = 0°, φ = 98.73°.')
fig('modified_240.png','Figure 7. Modified mechanism at θ = 240°, φ = 155.49°.')
table(['Comparison criterion','Original design','Modified design'],[['Output angular range','92.05°–143.82°; span 51.77°','87.03°–156.87°; span 69.84°'],['B coordinate range','x: 43.50–97.50 mm; y: 41.32–69.96 mm','x: 35.63–103.62 mm; y: 27.49–70.00 mm'],['Trajectory','Circular arc, radius 70 mm about D','Same circle, wider arc'],['Reach 90° and 150°','Neither target reached','Both targets reached'],['Minimum acute transmission angle','49.99°','44.24°'],['Interference / limitation','Ideal centreline model; collisions and link thickness not checked','Same limitation; lower minimum transmission angle']])
heading('6.2 Design selection',2)
para('The modified design is preferred for the stated 90° and 150° stations: its range encloses both targets, whereas the original falls short at both ends. Its 69.84° sweep exceeds the original by 18.07°, approximately 34.9%. The wider sweep comes with a lower minimum acute coupler–rocker transmission angle, 44.24° versus 49.99°, which can make force transfer less favourable near that geometry. The rocker passes through the stations rather than dwelling there; timed sensing and control, or a suitable holding mechanism, would be needed for loading and unloading. Actual torque and loads cannot be inferred from this position-only simulation.')
heading('7. Engineering discussion')
para('Cycle completion and closure. Both models return to their initial positions after one complete driven revolution on the selected branch. For the original, centre distance |A–D| ranges from 70 to 130 mm; the two circles intersect at distinct points for 20 < |A–D| < 160 mm. For the modified design it ranges from 60 to 140 mm, within 15 < |A–D| < 155 mm. Therefore neither design reaches a circle-tangency closure singularity during the cycle.')
para('Turning points and interference. At the rocker extremes the input crank and coupler are collinear and the rocker speed is momentarily zero, but the driven crank can continue through these positions; they are not automatically a jam. Some link centrelines cross the ground line in projection. A real assembly needs suitable out-of-plane offsets, spacers and clearance checks. The ideal line model cannot establish physical collision-free operation.')
para('Physical implementation. Before construction, determine payload and inertial loads, required actuator torque and speed, link strength and stiffness, bearing friction, joint wear and backlash, mounting clearances, stops and guarding. A dynamic analysis and a finite-thickness CAD interference check are needed before selecting a motor or claiming safe operation. This study does not model elasticity, gravity, control error or manufacturing tolerances.')
heading('8. Conclusion')
para('A four-bar crank–rocker was modelled over a complete input revolution using planar loop closure. The original produced a 51.77° output sweep but missed the selected transfer stations. Changing the crank from 30 to 40 mm and the coupler from 90 to 85 mm increased the sweep to 69.84° and covered both stations. The modified design is recommended for further development, subject to force, clearance and physical validation. The study illustrates how link dimensions affect reach, output reversal and transmission geometry.')
heading('9. References and software acknowledgement')
para('[1] University of Illinois, MechRef, “Four-Bar Linkages,” https://mechref.engr.illinois.edu/dyn/aml.html (Grashof classification and linkage concepts).')
para('[2] NumPy Developers, “NumPy documentation,” https://numpy.org/doc/ (numerical array calculations).')
para('[3] Matplotlib Developers, “Matplotlib documentation,” https://matplotlib.org/stable/ (plotting).')
para('Software used: Python 3.13.2, NumPy 2.5.2, Matplotlib 3.11.1. All mechanism views and numerical results in this document were generated from the stated equations; no external mechanism image was adapted.')
para('Reproduction: implement the equations and parameters in Section 4, or run the accompanying fourbar_simulation.py with Python, NumPy and Matplotlib installed. The generated images and numerical summary are saved beside the script.')
out=base/'Robotics_Intelligence_Assignment_Solved.docx'; doc.save(out); print(out)
