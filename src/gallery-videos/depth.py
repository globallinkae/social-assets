import onnxruntime as ort,cv2,numpy as np,sys,os
ids="""ad-payroll-0527 ad-payroll-0674 ad-payroll-0876
ad-website-0404 ad-website-0379 ad-website-0397 ad-website-0234 ad-website-0092 ad-website-0310 ad-website-0195 ad-website-0192 ad-website-0163 ad-website-0293 ad-website-0154 ad-website-0015 ad-website-0342 ad-website-0055
ad-payroll-0186 ad-payroll-0066 ad-payroll-0734 ad-payroll-0513 ad-payroll-0778 ad-payroll-0417 ad-payroll-0634 ad-payroll-0418 ad-payroll-0491 ad-payroll-0814 ad-payroll-0126 ad-payroll-0450 ad-payroll-0518 ad-payroll-0086 ad-payroll-0056 ad-payroll-0252
ad-payroll-1184 ad-payroll-0914 construction-0159 construction-0131 restaurant-0130 logistics-0083 logistics-0053 cleaning-0155 cleaning-0094 mep-0149 mep-0032 hotel-0002 restaurant-0001 ad-payroll-0768 clinic-0128 logistics-0023 marine-0087 marine-0047 ad-payroll-0494 logistics-0001 ad-payroll-0601""".split()
s=ort.InferenceSession('m/dyn.onnx',providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name; print(s.get_inputs()[0].shape)
os.makedirs('d',exist_ok=True); M=np.array([.485,.456,.406],'f4');S=np.array([.229,.224,.225],'f4')
for i in ids:
    im=cv2.imread(f'img/{i}.jpg')
    if im is None: print('none',i);continue
    x=cv2.resize(im,(518,924),interpolation=cv2.INTER_CUBIC)[...,::-1].astype('f4')/255
    d=s.run(None,{n:((x-M)/S).transpose(2,0,1)[None]})[0].squeeze(); lo,hi=np.percentile(d,1),np.percentile(d,99); d=np.clip((d-lo)/(hi-lo),0,1)
    cv2.imwrite(f'd/{i}.png',(cv2.resize(d,(1080,1920),interpolation=cv2.INTER_CUBIC)*65535).clip(0,65535).astype('uint16'))
print(len(os.listdir('d')))
