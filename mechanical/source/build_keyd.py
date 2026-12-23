from pathlib import Path
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID,TopAbs_FACE,TopAbs_WIRE
from OCP.TopoDS import TopoDS
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
import json
def read(path):
 r=STEPControl_Reader(); status=r.ReadFile(str(path)); print('read',path,status,flush=True);r.TransferRoots(); return r.OneShape()
def bbox(s):
 b=Bnd_Box(); BRepBndLib.Add_s(s,b,False);return b.Get()
def explore(s,t):
 ex=TopExp_Explorer(s,t)
 while ex.More():
  yield ex.Current();ex.Next()
def vol(s):
 p=GProp_GProps();BRepGProp.VolumeProperties_s(s,p);return p.Mass()

from OCP.gp import gp_Pnt,gp_Dir,gp_Ax1,gp_Ax2,gp_Trsf,gp_Vec
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakePrism
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace,BRepBuilderAPI_Transform
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse,BRepAlgoAPI_Common
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound
from OCP.IFSelect import IFSelect_RetDone
import math,os,argparse
from OCP.TopLoc import TopLoc_Location
ROOT=Path(__file__).resolve().parents[2]
OUT=Path.cwd()/'keyd-cad-generated'
ANGLE=6; Z0=17.5; GAP=3.5; PCB_T=1.6; PLATE_T=1.5
# x=0 left PCB edge, y=0 front PCB edge; positive y toward rear.
HOLES=[(83.5,4),(327.5,101),(327.5,46),(257,4.5),(257,139.5),(83.5,139.5),(4.625932,46.378241),(4.625932,101.378241)]

def box(x0,y0,z0,x1,y1,z1):return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0),gp_Pnt(x1,y1,z1)).Shape()
def cyl(x,y,z,d,h,axis=(0,0,1)):
 return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(*axis)),d/2,h).Shape()
def clipped(x0,y0,z0,x1,y1,z1,c=2):
 p=BRepBuilderAPI_MakePolygon()
 for x,y in [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]:p.Add(gp_Pnt(x,y,z0))
 p.Close();return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(p.Wire()).Face(),gp_Vec(0,0,z1-z0)).Shape()
def boolean(cls,a,b):
 op=cls(a,b);op.Build();assert op.IsDone(),'Boolean failure';return op.Shape()
def cut(a,b):return boolean(BRepAlgoAPI_Cut,a,b)
def fuse(a,b):return boolean(BRepAlgoAPI_Fuse,a,b)
def common(a,b):return boolean(BRepAlgoAPI_Common,a,b)
def translated(s,x,y,z):
 t=gp_Trsf();t.SetTranslation(gp_Vec(x,y,z));return BRepBuilderAPI_Transform(s,t,True).Shape()
def tilt(s):
 t=gp_Trsf();t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),math.radians(ANGLE));return translated(BRepBuilderAPI_Transform(s,t,True).Shape(),0,0,Z0)
def compound(shapes):
 c=TopoDS_Compound(); bu=BRep_Builder();bu.MakeCompound(c)
 for s in shapes:bu.Add(c,s)
 return c
def check(s,name,expected=None):
 valid=BRepCheck_Analyzer(s).IsValid(); n=len(list(explore(s,TopAbs_SOLID))); v=vol(s)
 print(name, 'valid',valid,'solids',n,'vol',round(v,2),'bounds',tuple(round(x,3) for x in bbox(s)),flush=True)
 assert valid and v>0 and (expected is None or n==expected),name
 return {'name':name,'valid':valid,'solids':n,'volume_mm3':v,'bounds':bbox(s)}
def save_step(s,name):
 w=STEPControl_Writer();assert w.Transfer(s,STEPControl_AsIs)==IFSelect_RetDone;assert w.Write(str(OUT/(name+'.step')))==IFSelect_RetDone

def save_stl(s,name):
 BRepMesh_IncrementalMesh(s,.045,False,.12,True).Perform();w=StlAPI_Writer();w.ASCIIMode=False; assert w.Write(s,str(OUT/(name+'.stl')))

def save(s,name,report,expected=1):
 report.append(check(s,name,expected));save_step(s,name);save_stl(s,name)

def dist_rect(x,y,b):
 return math.hypot(max(b[0]-x,0,x-b[3]),max(b[1]-y,0,y-b[4]))

def build():
 OUT.mkdir(parents=True,exist_ok=True)
 plate_local=read(platefile); pcb=read(pcbfile)
 boxes=[bbox(part) for part in explore(pcb,TopAbs_SOLID)]
 board=[b for b in boxes if abs((b[3]-b[0])-332)<.1 and abs((b[4]-b[1])-145)<.1 and abs((b[5]-b[2])-1.6)<.1]
 assert board, 'Could not locate exact substrate'
 bb=board[0]; dx=-bb[0];dy=-bb[1];dz=-1.55
 # Corrected plate STEP is already in PCB-local coordinates at z=3.5 mm.
 pcb_boxes=[(b[0]+dx,b[1]+dy,b[2]+dz,b[3]+dx,b[4]+dy,b[5]+dz) for b in boxes]
 components=[b for b in pcb_boxes if b[2]<-PCB_T-.25 and (b[3]-b[0])<100 and (b[4]-b[1])<100]
 print('component envelopes',len(components),'minimum z',min(b[2] for b in pcb_boxes),flush=True)
 # Pick 4 mid-board supports in empty spaces, away from middle cable lane and soldered parts.
 # Each has a 5 mm end, plus 0.5 mm compressed nonconductive pad.
 supports=[]
 for tx,ty in [(95,51),(95,95),(235,51),(235,95)]:
  choices=[]
  for x in range(tx-10,tx+11):
   for y in range(ty-9,ty+10):
    clearance=min(dist_rect(x,y,b) for b in components)
    if clearance>=3.4:choices.append((math.hypot(x-tx,y-ty),-clearance,x,y))
  if choices:
   _,_,x,y=min(choices);supports.append((x,y))
 print('support points',supports,flush=True)
 # Body in local angled coordinates. World floor is horizontal.
 # Clip corners 2mm; 3.4mm nominal wall. Cavity covers actual plate/board tolerances.
 outer=lambda z0,z1:clipped(-4.2,-4.2,z0,336.2,149.2,z1,2)
 cavity=lambda z0,z1:clipped(-.8,-.8,z0,332.8,145.8,z1,.6)
 worldclip=box(-10,-20,0,350,170,60)
 floorclear=box(-10,-20,3,350,170,60)
 raw_bottom=common(tilt(outer(-60,-1.6)),worldclip)
 void=common(tilt(cavity(-60,-1.55)),floorclear)
 bottom=cut(raw_bottom,void)
 for x,y in HOLES:
  boss=common(tilt(cyl(x,y,-60,7.5,58.4)),worldclip)
  bottom=fuse(bottom,boss)
  pilot=tilt(cyl(x,y,-6.9,3.4,5.35));bottom=cut(bottom,pilot)
 for x,y in supports:
  post=common(tilt(cyl(x,y,-60,5,57.9)),worldclip)
  bottom=fuse(bottom,post)
 # Rear USB connector mounts from inside; local y rear. 12.4 x 5.6 center aperture,
 # 17 mm pitch with 3.2 clearance screws. Verify physical flange/thread geometry.
 usb_x=166;usb_z=-12
 bottom=cut(bottom,tilt(box(usb_x-6.2,145.4,usb_z-2.8,usb_x+6.2,150,usb_z+2.8)))
 for x in [usb_x-8.5,usb_x+8.5]:bottom=cut(bottom,tilt(cyl(x,145.4,usb_z,3.2,4.5,(0,1,0))))
 # Upper bezel: underside completely clears board and plate; lip begins on plate top.
 upper_local=cut(outer(-1.6,7.8),cavity(-1.61,5.0))
 upper_local=cut(upper_local,box(7.4,10.4,4.99,324.6,136.7,7.9))
 for x,y in HOLES:
  upper_local=cut(upper_local,cyl(x,y,4.98,3.0,3.0));upper_local=cut(upper_local,cyl(x,y,6.2,5.2,1.7))
 upper=tilt(upper_local)
 spacer=cut(cyl(0,0,0,6,3.5),cyl(0,0,-.1,3.0,3.7))
 spacers=[tilt(translated(spacer,x,y,0)) for x,y in HOLES]
 # Standalone port test coupon (flat) allows a small print before full case.
 coupon=box(0,0,0,33,3.4,14)
 coupon=cut(coupon,box(16.5-6.2,-.1,7-2.8,16.5+6.2,3.5,7+2.8))
 for x in [8,25]:coupon=cut(coupon,cyl(x,-.1,7,3.2,3.6,(0,1,0)))
 # Validation against PCB and plate: use component bbox to test post interference and actual
 # board/plate against upper shell. Whole PCB boolean is expensive, so check bodies separately.
 report=[]
 save(bottom,'Keyd-BottomCase',report);save(upper,'Keyd-UpperCase',report);save(spacer,'Keyd-Spacer-3.5mm',report);save(coupon,'Keyd-USB-Port-Test',report)
 plate_placed=tilt(plate_local)
 save_step(plate_placed,'Keyd-Plate-Aligned');save_step(plate_local,'Keyd-Plate-Corrected')
 # Assembled reference includes supplied PCB and plate, no added switches/keycaps.
 # Preserve component instancing in the compact assembly.
 def located(shape,tf): return shape.Moved(TopLoc_Location(tf))
 tr=gp_Trsf();tr.SetTranslation(gp_Vec(dx,dy,dz)); pcb_ref=located(pcb,tr)
 tr=gp_Trsf();tr.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),math.radians(ANGLE)); pcb_ref=located(pcb_ref,tr)
 tr=gp_Trsf();tr.SetTranslation(gp_Vec(0,0,Z0));pcb_ref=located(pcb_ref,tr)
 if not parts_only: save_step(compound([bottom,upper,plate_placed,pcb_ref,*spacers]),'Keyd-Assembly-Compact')
 # Preview meshes for local validation only.
 save_stl(plate_placed,'Keyd-Plate-Reference')
 for label,a,b in [('upper_vs_plate',upper,plate_placed),('upper_vs_bottom',upper,bottom)]:
  print('interference',label,vol(common(a,b)),flush=True)
 # Upper case printable with top face flat: undo 6 degree tilt and flip, so bezel top faces bed.
 t=gp_Trsf();t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),math.pi)
 print_upper=translated(BRepBuilderAPI_Transform(upper_local,t,True).Shape(),4.2,149.2,7.8)
 save_stl(print_upper,'Keyd-UpperCase-print-face-down')
 Path(OUT/'validation.json').write_text(json.dumps({'parts':report,'board_bbox_source':bb,'pcb_min_local_z':min(b[2] for b in pcb_boxes),'supports':supports,'holes':HOLES,'plate_aligned_bbox':bbox(plate_local),'angle_deg':ANGLE},indent=2))
 print('DONE',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--pcb',type=Path,default=ROOT/'pcb/reference/Keyd.step')
 parser.add_argument('--plate',type=Path,default=ROOT/'mechanical/plate/Keyd-Plate-Corrected.step')
 parser.add_argument('--output',type=Path,default=OUT)
 parser.add_argument('--parts-only',action='store_true')
 args=parser.parse_args()
 pcbfile,platefile,OUT,parts_only=args.pcb,args.plate,args.output,args.parts_only
 build()



