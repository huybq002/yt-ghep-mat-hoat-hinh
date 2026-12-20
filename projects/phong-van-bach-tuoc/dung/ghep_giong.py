import json,subprocess,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
dong=json.load(open(D+'/am_thanh/dong.json'))
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
GAP={11:0.45,12:0.85,3:0.0,6:0.0,9:0.0}  # nghỉ thêm trước câu chốt (đúng nhịp hài)
cur=0.25;tim=[];cap=[];inp=[];fl=[]
for d in dong:
    i=d['i'];cur+=GAP.get(i,0)
    if d.get('sil'):
        d.update(start=round(cur,3),end=round(cur+1.1,3));cur+=1.1+0.25;tim.append(d);continue
    mp=f'{D}/am_thanh/dong/{i:02d}/giong_doc.mp3';pd=json.load(open(f'{D}/am_thanh/dong/{i:02d}/phu_de.json'));L=pd[-1]['ket_thuc']+0.2
    d.update(start=round(cur,3),end=round(cur+L,3),mp3=mp);tim.append(d)
    for c in json.load(open(f'{D}/am_thanh/dong/{i:02d}/phu_de.json')):
        cap.append(dict(chu=c['chu'],bat_dau=round(c['bat_dau']+cur,3),ket_thuc=round(c['ket_thuc']+cur,3),sp=d['sp']))
    inp+=['-i',mp];fl.append((len(inp)//2-1,cur));cur+=L+0.28
total=round(cur+2.2,2)
parts=[];lab=[]
for k,(idx,st) in enumerate(fl):
    parts.append(f'[{idx}:a]aformat=sample_rates=44100:channel_layouts=mono,adelay={int(st*1000)}[a{k}]');lab.append(f'[a{k}]')
fc=';'.join(parts)+';'+''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,apad=whole_dur={total}[o]'
subprocess.check_call(['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map','[o]','-t',str(total),D+'/am_thanh/giong.wav'])
json.dump(dict(dong=tim,tong=total),open(D+'/am_thanh/thoi_gian.json','w'),ensure_ascii=False,indent=1)
json.dump(cap,open(D+'/am_thanh/phu_de.json','w'),ensure_ascii=False)
for t in tim: print(t['i'],t['sp'],t['start'],t['end'],t['txt'])
print('tong',total)
