import numpy as np, cv2, subprocess
from scipy.spatial import cKDTree
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
R=Path(__file__).resolve().parents[1]; OUT=R/"assets/motion"; OUT.mkdir(parents=True,exist_ok=True); W,H,FPS=960,540,60; BG=np.array([20,15,11],np.uint8)
rng=np.random.default_rng(37)
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def bez(p,n=100):
 p=np.array(p,float); u=np.linspace(0,1,n)[:,None];return (1-u)**3*p[0]+3*(1-u)**2*u*p[1]+3*(1-u)*u*u*p[2]+u**3*p[3]
def chain(*s):
 q=np.concatenate([bez(p) for p in s]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; t=np.linspace(0,d[-1],400);return np.c_[np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])]
# Centerlines traced manually over the approved raster artwork. No redraw of the final pixels.
paths=[chain([(12,77),(76,-48),(178,33),(279,117)],[(279,117),(346,174),(433,163),(424,94)]),chain([(30,152),(113,38),(183,78),(266,123)],[(266,123),(338,171),(411,152),(425,94)]),chain([(110,170),(65,116),(191,-65),(247,30)],[(247,30),(280,62),(298,116),(314,128)]),chain([(112,176),(180,217),(293,137),(337,108)],[(337,108),(385,75),(416,66),(424,94)])]
scale=1.53; off=np.array([110,45]); paths=[p*scale+off for p in paths]
# Four independent moving heads per ribbon, each writes a continuous segment.
segments=[p[a:b+1] for p in paths for a,b in [(0,133),(133,266),(266,399)]]
N=len(segments); starts=np.array([p[0] for p in segments]); phase=rng.uniform(0,2*np.pi,(N,4)); freq=rng.uniform(1.8,5.7,(N,4)); amp=rng.uniform([90,45],[285,125],(N,2)); centers=rng.uniform([-110,-55],[110,55],(N,2))
colors=np.array([(247,250,247),(214,229,0),(210,230,210)]*4)
def chaos(t):
 a=phase+freq*(t+.55*t*t);return np.c_[480+centers[:,0]+amp[:,0]*(.72*np.sin(a[:,0])+.28*np.sin(a[:,2])),192+centers[:,1]+amp[:,1]*(.72*np.sin(a[:,1])+.28*np.sin(a[:,3]))]
def progress(t): return np.clip((t-1.72)/1.55,0,1)**.95

def position(t):
 if t<1.72:
  b=smooth((t-.92)/.8);return chaos(t)*(1-b)+starts*b
 v=progress(t);return np.array([np.array([np.interp(v,np.linspace(0,1,len(p)),p[:,k]) for k in range(2)]) for p in segments])
ref=cv2.imread(str(R/'assets/brand/logo-reference-crop.png')); ref=cv2.resize(ref,(742,298),interpolation=cv2.INTER_CUBIC)
x0,y0=110,45; yy,xx=np.indices(ref.shape[:2]); edge=np.minimum.reduce([xx,yy,ref.shape[1]-1-xx,ref.shape[0]-1-yy]); feather=smooth(edge/9)[...,None]; ref=(ref*feather+BG*(1-feather)).astype(np.uint8)
# Each source pixel is deposited when its nearest traveling head passes it.
coords=np.concatenate(segments); arrival=np.concatenate([np.linspace(1.72,3.27,len(p)) for p in segments]); tree=cKDTree(coords); dist,ind=tree.query(np.c_[xx.ravel()+x0,yy.ravel()+y0]); times=arrival[ind].reshape(xx.shape); dist=dist.reshape(xx.shape)
# The star is traced outward from its center, after the ribbons have been drawn.
starcenter=np.array([439,62])*scale+off; radius=np.hypot(xx+x0-starcenter[0],yy+y0-starcenter[1]); star=(xx>403*scale)&(yy<105*scale); times[star]=3.14+np.minimum(radius[star]/55,1)*.36
base=np.broadcast_to(BG,(H,W,3)).copy(); text=Image.new('RGB',(W,H),(11,15,20)); d=ImageDraw.Draw(text)
for s,y,sz,col,font in [('mental-model-first',365,53,'#F7FAF9','Lato-Bold.ttf'),('From Chaos to Clarity.',432,30,'#00E5D6','Lato-Regular.ttf'),('Understand deeply. Think independently.',478,20,'#C9CED1','Lato-Regular.ttf')]:
 d.text((W/2,y),s,font=ImageFont.truetype('/usr/share/fonts/truetype/lato/'+font,sz),fill=col,anchor='mt')
text=cv2.cvtColor(np.array(text),cv2.COLOR_RGB2BGR)
cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'untangling-v3.mp4')]; proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for i in range(5*FPS):
 t=i/FPS; frame=base.copy(); mask=smooth((t-times)/.045)[...,None]; frame[y0:y0+298,x0:x0+742]=(BG+(ref.astype(float)-BG)*mask).astype(np.uint8)
 fade=(1-smooth((t-3.19)/.17))*smooth(t/.12)
 if fade>0:
  trail=np.zeros_like(frame); dur=.15+.09*smooth(t/.9); samples=np.array([position(max(0,t-dur*(1-j/25))) for j in range(26)]); head=position(t)
  for k in range(N):
   pts=np.rint(samples[:,k]).astype(int); col=colors[k]
   for j in range(1,26):
    cv2.line(trail,tuple(pts[j-1]),tuple(pts[j]),tuple(int(v*fade*(j/25)**1.7) for v in col),1+(j>20),cv2.LINE_AA)
   cv2.circle(trail,tuple(np.rint(head[k]).astype(int)),2+(k%3==0),tuple(int(v*fade) for v in col),-1,cv2.LINE_AA)
  glow=cv2.GaussianBlur(trail,(0,0),3); frame=cv2.add(frame,cv2.addWeighted(trail,1,glow,.85,0))
 a=smooth((t-3.48)/.35)
 if a:frame[355:]=cv2.addWeighted(frame[355:],1-a,text[355:],a,0)
 proc.stdin.write(frame.tobytes())
 if i in [60,120,150,180,215,270]:cv2.imwrite(str(OUT/f'motion-v3-frame-{i}.png'),frame)
proc.stdin.close();assert proc.wait()==0
