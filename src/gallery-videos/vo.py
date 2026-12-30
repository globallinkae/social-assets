import soundfile as sf,numpy as np,json,os
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin'); os.makedirs('vo',exist_ok=True)
V={'web':('bf_emma','en-gb',1.0,["Right now, someone is searching for what you sell.","In the car.","On the street.","On the sofa.","So, what do they find?","A website that opens fast.","In English, and in Arabic.","With WhatsApp, one tap away.","That's how a search becomes a customer.","Global Link. Websites, built for your business."]),
'pay':('am_michael','en-us',1.0,["End of the month.","Same desk. Same pile.","Hours on paper. Typed again. Checked again.","There is a calmer way.","Take a photo of the timesheet.","The system reads the hours. You check them.","Payroll, payslips and W P S follow.","Same team. A much quieter month end.","Global Link. H R and payroll systems."]),
'work':('bm_george','en-gb',.95,["Before the city wakes up, your people are already at work.","They build it.","They cook it.","They move it.","They clean it.","They fix it.","All day. And long after dark.","Keeping track of it all shouldn't be the hard part.","Attendance. Jobs. Payroll. Clients. One system, for the whole business.","Global Link. Built in Abu Dhabi."])}
D={}
for n,(v,l,sp,t) in V.items():
    D[n]=[]
    for i,x in enumerate(t):
        a,sr=k.create(x,voice=v,speed=sp,lang=l); a=np.asarray(a); nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+1200]; sf.write(f'vo/{n}{i}.wav',a,sr); D[n].append(round(len(a)/sr,2))
json.dump(D,open('vo/d.json','w')); print(D)
