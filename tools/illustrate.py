"""Turn a photo into the portfolio's illustrated style, keeping the face detailed.

Usage: python3 tools/illustrate.py INPUT.jpg OUTPUT.jpg CX,CY,RX,RY
CX,CY,RX,RY = centre and radii (in pixels, after resizing to 1200px wide) of an
ellipse around the face; that area keeps finer detail. Needs opencv-python-headless and numpy.
Example (the hero image): python3 tools/illustrate.py assets/originals/p2.jpg img/p2.jpg 500,735,150,195
"""
import cv2,numpy as np,sys
src,dst=sys.argv[1],sys.argv[2]
img=cv2.imread(src);img=cv2.resize(img,(1200,int(img.shape[0]*1200/img.shape[1])),interpolation=cv2.INTER_AREA)
H,W=img.shape[:2]
def toon(im,sp,sr,K,minarea):
    c=im.copy()
    for _ in range(2): c=cv2.pyrMeanShiftFiltering(c,sp,sr)
    for _ in range(3): c=cv2.bilateralFilter(c,9,60,60)
    Z=c.reshape(-1,3).astype(np.float32)
    _,lab,cen=cv2.kmeans(Z,K,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,10,1.0),2,cv2.KMEANS_PP_CENTERS)
    q=cen[lab.flatten()].reshape(c.shape).astype(np.uint8)
    hsv=cv2.cvtColor(q,cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.25,0,255)
    q=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    b=im.copy()
    for _ in range(2): b=cv2.bilateralFilter(b,7,40,40)
    e=cv2.Canny(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),45,110)
    n,l,st,_=cv2.connectedComponentsWithStats(e,8)
    keep=np.isin(l,np.where(st[:,cv2.CC_STAT_AREA]>=minarea)[0][1:]).astype(np.uint8)*255
    keep=cv2.dilate(keep,np.ones((2,2),np.uint8))
    out=q.copy();out[keep>0]=(out[keep>0]*0.25).astype(np.uint8);return out
bg=toon(img,16,38,12,140)
# face-detail version: lighter smoothing, more colours, finer lines
fd=img.copy()
for _ in range(2): fd=cv2.bilateralFilter(fd,9,45,9)
Z=fd.reshape(-1,3).astype(np.float32)
_,lab,cen=cv2.kmeans(Z,28,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,10,1.0),2,cv2.KMEANS_PP_CENTERS)
fq=cen[lab.flatten()].reshape(fd.shape).astype(np.uint8)
fq=cv2.addWeighted(fq,.7,fd,.3,0)
g=cv2.cvtColor(fd,cv2.COLOR_BGR2GRAY)
fe=cv2.adaptiveThreshold(cv2.medianBlur(g,5),255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,7)
fq=cv2.bitwise_and(fq,fq,mask=fe);fq=cv2.addWeighted(fq,.8,cv2.bitwise_and(fd,fd),.2,0)
hsv=cv2.cvtColor(fq,cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.2,0,255);fq=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
cx,cy,rx,ry=[int(v) for v in sys.argv[3].split(',')]
mask=np.zeros((H,W),np.float32)
cv2.ellipse(mask,(cx,cy),(rx,ry),0,0,360,1,-1)
mask=cv2.GaussianBlur(mask,(0,0),25)[...,None]
out=(fq*mask+bg*(1-mask)).astype(np.uint8)
cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,86])
