import pygame,random,math,array
pygame.init()
pygame.mixer.init(22050,-16,1)
def mk(fr,ms):
 a=array.array('h',[int(12000*math.sin(6.28*fr*i/22050)) for i in range(int(22*ms))])
 return pygame.mixer.Sound(buffer=a.tobytes())
flap=mk(700,80);ting=mk(1100,150);hit=mk(140,400)
s=pygame.display.set_mode((0,0))
W,H=s.get_size()
c=pygame.time.Clock()
f=pygame.font.SysFont(None,90)
f2=pygame.font.SysFont(None,45)
y=H//2;v=0;z=0;sc=0;best=0;st=0;got=0;n=0
px=W;pg=random.randint(200,H-350)
badal=[[50,80],[220,50],[330,120]]
taare=[[random.randint(0,W),random.randint(0,H//2)] for i in range(60)]
run=True
while run:
 for e in pygame.event.get():
  if e.type==pygame.QUIT:run=False
  if e.type==pygame.MOUSEBUTTONDOWN:
   if st==0:st=1;v=-12;flap.play()
   elif st==1:v=-12;flap.play()
   else:y=H//2;v=0;px=W;sc=0;st=0
 n=n+1
 if st==0:y=H//2+int(15*math.sin(n/10))
 if st==1:
  v=v+0.6;y=y+v;z=(z+3)%40
  px=px-(4+sc*0.4)
  if px<-90:px=W;pg=random.randint(200,H-350);got=0
  if px+80<75 and not got:
   sc=sc+1;got=1;ting.play()
   if sc>best:best=sc
  if y>H-122 or y<25:st=2;hit.play()
  if px<135 and px+80>75 and (y-20<pg or y+20>pg+190):st=2;hit.play()
 raat=(sc//5)%2
 s.fill((15,20,60) if raat else (0,180,255))
 if raat:
  for t in taare:pygame.draw.circle(s,(255,255,255),t,2)
  pygame.draw.circle(s,(240,240,220),(W-70,80),32)
  pygame.draw.circle(s,(15,20,60),(W-55,70),28)
 else:
  pygame.draw.circle(s,(255,220,0),(W-70,80),35)
 for b in badal:
  b[0]-=1
  if b[0]<-80:b[0]=W+20
  pygame.draw.ellipse(s,(70,80,120) if raat else (255,255,255),(b[0],b[1],80,32))
 pygame.draw.polygon(s,(30,80,60) if raat else (80,170,110),[(0,H-100),(W//3,H-300),(W*2//3,H-100),(W-80,H-260),(W,H-100)])
 if st>0:
  pygame.draw.rect(s,(0,180,60),(px,0,80,pg))
  pygame.draw.rect(s,(0,150,50),(px-5,pg-35,90,35))
  pygame.draw.rect(s,(0,180,60),(px,pg+190,80,H))
  pygame.draw.rect(s,(0,150,50),(px-5,pg+190,90,35))
 pygame.draw.rect(s,(240,220,140),(0,H-100,W,100))
 pygame.draw.rect(s,(60,200,80),(0,H-100,W,28))
 for i in range(W//40+2):
  x=i*40-z
  pygame.draw.polygon(s,(40,170,60),[(x,H-72),(x+20,H-100),(x+40,H-72)])
 yy=int(y);wy=[-14,0,10,0][(n//5)%4]
 pygame.draw.ellipse(s,(255,220,0),(75,yy-22,60,44))
 pygame.draw.ellipse(s,(240,140,0),(78,yy-2+wy,32,18))
 pygame.draw.polygon(s,(255,120,0),[(132,yy-4),(155,yy+2),(132,yy+9)])
 pygame.draw.circle(s,(255,255,255),(118,yy-9),11)
 pygame.draw.circle(s,(0,0,0),(122,yy-9),5)
 t=f.render(str(sc),1,(255,255,255));s.blit(t,(W//2-20,40))
 t=f2.render("BEST: "+str(best),1,(255,255,255));s.blit(t,(20,40))
 if st==0:
  t=f.render("TAP TO START",1,(255,255,255));s.blit(t,(W//2-210,H//3))
 if st==2:
  t=f.render("GAME OVER",1,(255,0,0));s.blit(t,(W//2-180,H//3))
  m=""
  if sc>=20:m="GOLD MEDAL!"
  elif sc>=10:m="SILVER MEDAL!"
  elif sc>=5:m="BRONZE MEDAL!"
  if m:
   t=f2.render(m,1,(255,215,0));s.blit(t,(W//2-110,H//3+90))
 pygame.display.flip();c.tick(60)
#end
