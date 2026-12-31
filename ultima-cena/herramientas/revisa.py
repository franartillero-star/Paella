"""Revisa el MP4 terminado de principio a fin: revisa.py pelicula.mp4 [trozo trozos]
Sin trozo: formato, duración y sonido. Con trozo: descodifica esa parte entera y busca errores, negros, imágenes paradas y saltos sueltos."""
import sys,json,subprocess,os,numpy as np
A=sys.argv[1];S=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/')
if len(sys.argv)<3:
    j=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',A],capture_output=True,text=True,check=True).stdout)
    for s in j['streams']:print({k:s.get(k) for k in('codec_name','profile','width','height','pix_fmt','avg_frame_rate','nb_frames','duration','sample_rate','channels','bit_rate','display_aspect_ratio','start_time') if s.get(k) is not None})
    print('duración',j['format']['duration'],'tamaño MB',round(int(j['format']['size'])/1e6,1))
    r=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    a,b=r(A),r(S+'mezcla.wav');n=min(len(a),len(b));F=np.fft.irfft(np.fft.rfft(a[:n],2*n)*np.conj(np.fft.rfft(b[:n],2*n)));k=int(np.argmax(F));k=k-2*n if k>n else k
    print('desfase del sonido respecto a la mezcla: %.2f ms'%(k/8.),'parecido %.4f'%np.corrcoef(a[:n],b[:n])[0,1]);sys.exit()
k,n=int(sys.argv[2]),int(sys.argv[3]);T=150/n;a=k*T;w,h=240,135
p=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',f'{a:.4f}','-i',A,'-t',f'{T:.4f}','-an','-vf',f'scale={w}:{h}:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True);f=np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w).astype(np.float32)
print('trozo',k,'fotogramas',len(f),'errores:',p.stderr.decode().strip()[:300] or 'ninguno')
m=f.mean((1,2));d=abs(np.diff(f,axis=0)).mean((1,2));t=a+np.arange(len(f))/24
print('  oscuros:',[round(float(x),2) for x in t[m<18]][:40]);print('  parados:',[round(float(x),2) for x in t[1:][d<.02]][:20])
# un fotograma suelto distinto: salta a la ida y a la vuelta pero sus vecinos se parecen
v=[i for i in range(1,len(f)-1) if min(d[i-1],d[i])>4*abs(f[i+1]-f[i-1]).mean()+1.5];print('  sueltos:',[round(float(t[i]),2) for i in v])
c=[(round(float(t[i+1]),2),round(float(d[i]),1)) for i in range(2,len(d)-2) if d[i]>3.2*np.median(d[max(0,i-6):i+7])+2.];print('  cortes/saltos:',c)
