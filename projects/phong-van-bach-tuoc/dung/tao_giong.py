import subprocess,json,sys,os,ssl,runpy
D=os.path.dirname(os.path.abspath(__file__))+'/..'
VOI={'T':('vi-VN-NamMinhNeural','+55%'),'N':('vi-VN-NamMinhNeural','+22%'),'D':('vi-VN-NamMinhNeural','+0%'),'O':('vi-VN-HoaiMyNeural','+30%'),'L':('vi-VN-NamMinhNeural','-30%')}
dong=[l.rstrip('\n').split('|',1) for l in open(D+'/kich_ban.txt',encoding='utf8') if l.strip()]
res=[]
for i,(sp,txt) in enumerate(dong):
    od=f'{D}/am_thanh/dong/{i:02d}';os.makedirs(od,exist_ok=True)
    import shutil
    [os.remove(od+'/'+f) for f in os.listdir(od)]
    if txt.strip()=='...':
        res.append(dict(i=i,sp=sp,txt=txt,sil=True));continue
    open(od+'/loi.txt','w',encoding='utf8').write(txt)
    v,r=VOI[sp]
    p=subprocess.run(['python3','/tmp/claude-0/s/521291415474/scratchpad/chay_tts.py',D+'/../../.claude/skills/ghep-mat-hoat-hinh/tap-lenh/giong_doc.py',od+'/loi.txt',od,'--giong',v,'--toc-do='+r],capture_output=True,text=True)
    print(i,sp,p.stdout.strip().splitlines()[-1:] ,p.stderr.strip()[-200:])
    res.append(dict(i=i,sp=sp,txt=txt))
json.dump(res,open(D+'/am_thanh/dong.json','w'),ensure_ascii=False)
