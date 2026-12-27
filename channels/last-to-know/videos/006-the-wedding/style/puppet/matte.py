import cv2,numpy as np,onnxruntime as ort
o=ort.SessionOptions();o.enable_cpu_mem_arena=False
S=ort.InferenceSession('anime.onnx',o,providers=['CPUExecutionProvider']);i=S.get_inputs()[0];print(i.name,i.shape)
def run(im,s=1024):
    h,w=im.shape[:2];k=s/max(h,w);a=cv2.resize(im,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA);p=np.zeros((s,s,3),np.float32);y,x=(s-a.shape[0])//2,(s-a.shape[1])//2;p[y:y+a.shape[0],x:x+a.shape[1]]=a[...,::-1]/255.
    r=S.run(None,{i.name:((p-[.485,.456,.406])).astype(np.float32).transpose(2,0,1)[None]})[0][0,0];return cv2.resize(r[y:y+a.shape[0],x:x+a.shape[1]],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
for n in('yes','away_gpt'):
    im=cv2.imread(n+'.png');m=run(im);b=cv2.imread(n+'_4x.png');cv2.imwrite(n+'_m0.png',(cv2.resize(m,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8))
