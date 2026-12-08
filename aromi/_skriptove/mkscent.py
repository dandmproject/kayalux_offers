from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageChops
import sys
D='/tmp/claude-0/-home-user-kayalux-offers/dac59b2b-51dd-5414-ac42-84b01e3b5ad7/scratchpad/site/'
FP=D+'playfair-latin.ttf'
def relabel(base,name,color=None,out=None):
  im=Image.open(D+'scents/'+base+'.jpg').convert('RGB')
  if color:
    g=ImageOps.grayscale(im); col=ImageOps.colorize(g,(0,0,0),color,mid=tuple(int(c*.55) for c in color)).convert('RGB')
    m=Image.new('L',im.size,255); d=ImageDraw.Draw(m); d.rectangle((400,0,800,1200),fill=0); d.rectangle((0,1110,1200,1200),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(40)).point(lambda v:int(v*.85))
    im=Image.composite(col,im,m)
    sm=Image.new('L',im.size,0); d=ImageDraw.Draw(sm)
    for y0,y1 in ((878,897),(1066,1086)): d.rectangle((405,y0,795,y1),fill=255)
    col2=ImageOps.colorize(g,(0,0,0),color).convert('RGB'); im=Image.composite(col2,im,sm)
  # erase name band
  tile=im.crop((400,1040,800,1064))
  for y in range(898,996,24): im.paste(tile,(400,y))
  im.paste(im.crop((400,995,800,1000)).resize((400,4)),(400,994))
  bl=im.crop((400,895,800,1000)).filter(ImageFilter.GaussianBlur(1.2)); im.paste(bl,(400,895))
  d=ImageDraw.Draw(im); sz=47
  while True:
    F=ImageFont.truetype(FP,sz); sp=sz*.2
    w=sum(d.textlength(c,font=F) for c in name)+sp*(len(name)-1)
    if w<=310 or sz<=28: break
    sz-=1
  x=600-w/2; by=945+sz*.708/2
  for c in name:
    d.text((x,by),c,font=F,fill=(196,172,128),anchor='ls'); x+=d.textlength(c,font=F)+sp
  im.save(out or D+'out_'+name+'.jpg',quality=95)
if __name__=='__main__':
  relabel('onyx','MANHATTAN',(70,110,190),D+'../test1.jpg'); relabel('onyx','ONYX',None,D+'../test2.jpg')
