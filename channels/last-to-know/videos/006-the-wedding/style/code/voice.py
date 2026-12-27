import os,subprocess,sys
M=os.path.expanduser('~/freevoice');U='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/';os.makedirs(M,exist_ok=True)
for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
    if not os.path.exists(f'{M}/{f}'): subprocess.run(['curl','-sfL','-o',f'{M}/{f}.part',U+f],check=True);os.rename(f'{M}/{f}.part',f'{M}/{f}')
subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','kokoro-onnx','soundfile'],check=True)
from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin')
for n,t,v,s in(('you','You and my sister?','af_heart',.92),('dan','Yes.','am_fenrir',.82),('nar','But he squeezes your hand. Three times.','am_michael',.95)):
    a,sr=k.create(t,voice=v,speed=s,lang='en-us');sf.write(n+'.wav',a,sr);print(n,round(len(a)/sr,2),sr)
