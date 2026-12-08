import json,sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import CMYKColorSep
from pypdf import PdfReader,PdfWriter
d=sys.argv[1]; cuts=json.load(open(d+'/cuts.json'))
W,H=210*mm,297*mm
cc=CMYKColorSep(0,1,0,0,spotName='CutContour',density=1)
def draw(path):
  c=canvas.Canvas(path,pagesize=(W,H));c.setStrokeColor(cc);c.setLineWidth(.25)
  for x,y,w,h in cuts['labels']: c.roundRect(x*mm,H-(y+h)*mm,w*mm,h*mm,2*mm,stroke=1,fill=0)
  for x,y,r in cuts['circles']: c.circle(x*mm,H-y*mm,r*mm,stroke=1,fill=0)
  c.save()
draw(d+'/_cut.pdf')
art=PdfReader(d+'/_art.pdf').pages[0]; cut=PdfReader(d+'/_cut.pdf').pages[0]
art.merge_page(cut); w=PdfWriter(); w.add_page(art); w.write(d+'/Kaya-Lux-Stikeri-PECHAT+CutContour.pdf')
import shutil; shutil.copy(d+'/_cut.pdf',d+'/Kaya-Lux-Stikeri-SAMO-CutContour.pdf')
print('ok')
