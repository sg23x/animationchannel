"""4x sharper ink pictures: RealESRGAN anime 6B, weights read without torch, network written as ONNX"""
import zipfile,pickle,numpy as np,onnx,os,sys,cv2,time
from onnx import helper as h,TensorProto as T,numpy_helper as nh
def load(f):
    z=zipfile.ZipFile(f);root=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a:np.lib.stride_tricks.as_strided(st[off:],size,[q*4 for q in stride]).copy()
            if n=='OrderedDict': import collections;return collections.OrderedDict
            if n=='_rebuild_parameter': return lambda d,*a:d
            return lambda *a,**k:None
        def persistent_load(s,p): return np.frombuffer(z.read(f'{root}data/{p[2]}'),np.float32)
    return U(z.open(root+'data.pkl')).load()
if not os.path.exists('sr.onnx'):
    W=load('anime6b.pth');W=W.get('params_ema',W.get('params',W));N=[];I=[];c=[0]
    def conv(x,k,act=True):
        c[0]+=1;o=f't{c[0]}'
        for q in('weight','bias'): I.append(nh.from_array(W[f'{k}.{q}'],f'{k}.{q}'))
        N.append(h.make_node('Conv',[x,f'{k}.weight',f'{k}.bias'],[o],kernel_shape=[3,3],pads=[1]*4))
        if act: N.append(h.make_node('LeakyRelu',[o],[o+'r'],alpha=.2));o+='r'
        return o
    def op(t,a,**k): c[0]+=1;o=f't{c[0]}';N.append(h.make_node(t,a,[o],**k));return o
    I.append(nh.from_array(np.float32(.2),'k'));I.append(nh.from_array(np.float32([1,1,2,2]),'s'))
    f=conv('x','conv_first',False);b=f
    for i in range(6):
        r=b
        for j in(1,2,3):
            d=[r]
            for q in range(1,5): d.append(conv(op('Concat',d,axis=1) if len(d)>1 else d[0],f'body.{i}.rdb{j}.conv{q}'))
            r=op('Add',[r,op('Mul',[conv(op('Concat',d,axis=1),f'body.{i}.rdb{j}.conv5',False),'k'])])
        b=op('Add',[b,op('Mul',[r,'k'])])
    f=op('Add',[f,conv(b,'conv_body',False)])
    for q in('conv_up1','conv_up2'): f=conv(op('Resize',[f,'','s'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric'),q)
    y=conv(conv(f,'conv_hr'),'conv_last',False);N[-1].output[0]='y'
    g=h.make_graph(N,'sr',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],I);m=h.make_model(g,opset_imports=[h.make_opsetid('',17)]);m.ir_version=9;onnx.save(m,'sr.onnx')
import onnxruntime as ort
S=ort.InferenceSession('sr.onnx',providers=['CPUExecutionProvider'])
def up(im,tile=192,pad=12):
    H,W=im.shape[:2];o=np.zeros((H*4,W*4,3),np.uint8);P=cv2.copyMakeBorder(im,pad,pad+tile,pad,pad+tile,cv2.BORDER_REFLECT)
    for y in range(0,H,tile):
        for x in range(0,W,tile):
            t=P[y:y+tile+2*pad,x:x+tile+2*pad,::-1].astype(np.float32).transpose(2,0,1)[None]/255;r=S.run(None,{'x':t})[0][0].transpose(1,2,0)[pad*4:-pad*4,pad*4:-pad*4,::-1];h1,w1=min(tile,H-y)*4,min(tile,W-x)*4;o[y*4:y*4+h1,x*4:x*4+w1]=(r[:h1,:w1].clip(0,1)*255+.5).astype(np.uint8)
    return o
if __name__=='__main__':
    for a in sys.argv[1:]:
        t=time.time();im=cv2.imread(a+'.png')
        if im.shape[1]>2000: im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
        cv2.imwrite(a+'_4x.png',up(im));print(a,round(time.time()-t),'s')
