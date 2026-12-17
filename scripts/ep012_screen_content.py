import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw
def flat(W,H,seed):
    rng=np.random.default_rng(seed)
    im=Image.new("RGB",(W,H),(18,22,40)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,int(H*0.11)],fill=(32,40,70))
    d.ellipse([int(W*.06),int(H*.025),int(W*.06)+int(H*.06),int(H*.085)],fill=(230,160,140))
    d.rounded_rectangle([int(W*.06)+int(H*.08),int(H*.04),int(W*.55),int(H*.07)],6,fill=(200,205,220))
    y=int(H*.15)
    while y<H*0.92:
        mine=rng.random()<0.45; w=int(W*rng.uniform(.38,.72)); h=int(H*rng.uniform(.06,.11))
        x=W-w-int(W*.06) if mine else int(W*.06)
        d.rounded_rectangle([x,y,x+w,y+h],int(min(h,w)*.35),fill=(90,140,240) if mine else (225,228,236))
        y+=h+int(H*.035)
    return np.array(im)[:,:,::-1]
def apply(path,out,thr=(215,190),seed=1,pick=None,full=False,pt=None,rot=False):
    im=cv2.imread(path)
    b,g,r=[im[...,i].astype(int) for i in range(3)]
    for t0,t1 in [thr,(190,160),(170,140)]:
        m=((b>t0)&(g>t1)&(b-r>40)).astype(np.uint8)*255
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
        n,lab,st,cen=cv2.connectedComponentsWithStats(m)
        if n>1 and st[1:,4].max()>1500: break
    i=1+np.argmax(st[1:,4]) if pt is None else 1+int(np.argmin([((c[0]-pt[0])**2+(c[1]-pt[1])**2) if a>800 else 1e12 for c,a in zip(cen[1:],st[1:,4])]))
    assert i>0
    comp=(lab==i).astype(np.uint8)*255
    cnts,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    hull=cv2.convexHull(cnts[0])
    (cx,cy),(w,h),ang=cv2.minAreaRect(hull)
    box=cv2.boxPoints(((cx,cy),(w,h),ang))
    # order box so long side is vertical in flat image
    if (w>h)!=bool(rot): box=np.roll(box,1,axis=0); w,h=h,w
    W,H=300,int(300*h/max(w,1)); H=max(150,min(H,900))
    F=flat(W,H,seed)
    src=np.float32([[0,H],[0,0],[W,0],[W,H]])
    M=cv2.getPerspectiveTransform(src,np.float32(box))
    warp=cv2.warpPerspective(F,M,(im.shape[1],im.shape[0]))
    hm=np.zeros(im.shape[:2],np.uint8); cv2.fillConvexPoly(hm,hull,255)
    # keep occluders: only where pixels are bright screen (dilated comp inside hull)
    keep=hm if full else cv2.dilate(comp,np.ones((5,5),np.uint8))&hm
    mk=cv2.GaussianBlur(keep,(5,5),0).astype(np.float32)[...,None]/255
    lum=im.astype(np.float32).mean(2,keepdims=True)/255
    o=im.astype(np.float32)*(1-mk)+(warp.astype(np.float32)*(0.55+0.45*lum)+10)*mk
    cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8))
if __name__=="__main__":
    apply(sys.argv[1],sys.argv[2],seed=int(sys.argv[3]) if len(sys.argv)>3 else 1)
