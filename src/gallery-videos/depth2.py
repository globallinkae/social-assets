import onnxruntime as ort,cv2,numpy as np,sys,os
ids="ad-website-0385".split()
s=ort.InferenceSession('m/dyn.onnx',providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name; print(s.get_inputs()[0].shape)
os.makedirs('d',exist_ok=True); M=np.array([.485,.456,.406],'f4');S=np.array([.229,.224,.225],'f4')
for i in ids:
    im=cv2.imread(f'img/{i}.jpg')
    if im is None: print('none',i);continue
    x=cv2.resize(im,(518,924),interpolation=cv2.INTER_CUBIC)[...,::-1].astype('f4')/255
    d=s.run(None,{n:((x-M)/S).transpose(2,0,1)[None]})[0].squeeze(); lo,hi=np.percentile(d,1),np.percentile(d,99); d=np.clip((d-lo)/(hi-lo),0,1)
    cv2.imwrite(f'd/{i}.png',(cv2.resize(d,(1080,1920),interpolation=cv2.INTER_CUBIC)*65535).clip(0,65535).astype('uint16'))
print(len(os.listdir('d')))
