import subprocess,re,sys
def segments(f, noise=-40, d=0.15):
    out=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af",f"silencedetect=noise={noise}dB:d={d}","-f","null","-"],capture_output=True,text=True).stderr
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    ss=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]
    se=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
    # speech = complement of silences
    sil=list(zip(ss,se+[dur]*(len(ss)-len(se))))
    speech=[]; t=0.0
    for a,b in sil:
        if a-t>0.05: speech.append([t,a])
        t=b
    if dur-t>0.05: speech.append([t,dur])
    return speech
def merge(speech,gap):
    m=[list(speech[0])]
    for a,b in speech[1:]:
        if a-m[-1][1]<gap: m[-1][1]=b
        else: m.append([a,b])
    return m
if __name__=="__main__":
    f=sys.argv[1]; sp=segments(f)
    gaps=sorted(round(sp[i+1][0]-sp[i][1],2) for i in range(len(sp)-1))
    print(len(sp),"raw segments; gaps sorted:",gaps)

def vol(f,a,b):
    out=subprocess.run(["ffmpeg","-hide_banner","-ss",str(a),"-t",str(b-a),"-i",f,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    mv=re.search(r"mean_volume: ([-\d.]+)",out); mx=re.search(r"max_volume: ([-\d.]+)",out)
    return float(mv.group(1)), float(mx.group(1))

def clean(f, gap=0.6, quiet=-45, minlen=0.1):
    sp=[s for s in segments(f) if s[1]-s[0]>=minlen and vol(f,*s)[0]>quiet]
    return merge(sp,gap)
