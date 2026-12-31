"""Draw the lecture and workbook signals from their numerical conditions."""
from html import escape
from math import cos, log, pi, sin

GREEN, AMBER, LINE = '#086e5c', '#b04b14', '#b4cec3'


def text(x, y, value, anchor='middle', color='#234e46', size=13):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(str(value))}</text>'


def path(points, color=GREEN, weight=1.8):
    data = ' '.join(f'{x:.1f},{y:.1f}' for x,y in points)
    return f'<polyline fill="none" stroke="{color}" stroke-width="{weight}" stroke-linejoin="round" points="{data}"/>'


def line(x,y,u,v,color=LINE):
    return path([(x,y),(u,v)],color,1)


def dot(x,y,color=AMBER):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{color}"/>'


def plot(h, body, label):
    return f'<figure class="comm-fig"><svg role="img" aria-label="{escape(label)}" viewBox="0 0 400 {h}">{body}</svg><figcaption>{escape(label)}</figcaption></figure>'


def graph(fn, start=0, end=1, n=100, color=GREEN):
    return path([fn(start+(end-start)*i/n) for i in range(n+1)],color)


def sinc(x):
    return sin(pi*x)/(pi*x) if x else 1


def waves(bits, rows, label, marks=None, samples=False):
    n = len(bits)
    w = 312/n
    h = 26 + 54*len(rows)
    body = ''.join(line(78+w*i,24,78+w*i,h-4) for i in range(n+1))
    body += ''.join(text(78+w*(i+.5),17,v) for i,v in enumerate(bits))
    for r,(name,fun) in enumerate(rows):
        y = 51+r*54
        body += text(5,y+4,name,'start',size=12)+line(78,y,390,y)
        pts=[]
        for i in range(n):
            if callable(fun):
                for j in range(41):
                    pts.append((78+w*(i+j/40),y-18*fun(i,j/40)))
            else:
                m = len(fun)//n
                for k in range(m):
                    z = y-18*int(fun[m*i+k])
                    pts.extend([(78+w*(i+k/m),z),(78+w*(i+(k+1)/m),z)])
        body += path(pts, GREEN if r%2==0 else AMBER)
        if samples and r==len(rows)-1:
            body += line(78,y-9,390,y-9,AMBER)
            body += ''.join(dot(78+w*(i+.5),y-18*int(v)) for i,v in enumerate(bits))
    if marks:
        body += ''.join(text(78+w*(i-.5),h+12,s,color=AMBER) for i,s in marks.items())
        h+=20
    return plot(h,body,label)


def figure(key):
    if not key:
        return ''
    if key == 'six':
        b = '10010011'
        a = list(map(int,b))
        z = [2*i-1 for i in a]
        def rz(values):
            return [v for b in values for v in (b,0)]
        return waves(b,[('单极 NRZ',a),('双极 NRZ',z),('单极 RZ',rz(a)),('双极 RZ',rz(z)),('空号差分','01001000'),('传号差分','11100010')],'沿竖线逐格读。灰色横线为零电平，差分两行从低电平起步。')
    if key=='hdb':
        return waves('1011000000000101',[('AMI',[1,0,-1,1]+[0]*9+[-1,0,1]),('HDB3',[1,0,-1,1,0,0,0,1,-1,0,0,-1,0,1,0,-1])],'第 8、9、12 位依次是 V+、B−、V−。',{8:'V',9:'B',12:'V'})
    if key=='cmi':
        return waves('101100101',[('双相码','100110100101100110'),('CMI','110100110101000111')],'每格读两半。上行 1 写成 10，下行 1 在 11 与 00 间轮换。')
    if key=='levels':
        body=''
        for y,n in [(111,3),(239,2)]:
            b='110101011000010111100001'
            levels=[int(b[k:k+n],2) for k in range(0,len(b),n)]
            body+=text(12,y-87,str(2**n)+' 电平','start')
            pts=[]
            for i,v in enumerate(levels):
                x=18+31*i
                z=y-80*v/(2**n-1)
                body+=line(x,y-82,x,y)+text(x+15,y+17,v)
                pts.extend([(x,z),(x+31,z)])
            body+=line(18,y,390,y)+path(pts)
        return plot(265,body,'横向每格同样宽。传完 24 位，八电平用 8 格，四电平用 12 格。')
    if key=='rectin':
        body=''
        for y,w,name in [(66,114,'T'),(163,57,'T/2')]:
            body+=line(29,y,375,y)+line(200,y-58,200,y+4)+text(190,y-33,1)
            body+=path([(200-w,y),(200-w,y-44),(200+w,y-44),(200+w,y)])
            body+=text(200,y+18,'宽度 '+name)+text(375,y+17,'t')
        return plot(191,body,'两个单位高度的矩形脉冲都以 t=0 为中心。')
    if key=='rects':
        body = line(28,132,380,132)+line(28,20,28,132)+line(198,20,198,132,AMBER)
        for ratio,c in [(1,GREEN),(.5,AMBER)]:
            body+=graph(lambda x:(28+170*x,132-100*(ratio*sinc(ratio*x))**2),0,2,color=c)
            body+=dot(198,132-100*(ratio*sinc(ratio))**2,c)
        return plot(159,body+text(28,151,0)+text(198,151,'1/T')+text(368,151,'2/T'),'画出 |G(f)|²/T²。绿色宽 T 的脉冲在 1/T 归零，橙色宽 T/2 的脉冲仍有非零值。')
    if key=='compare':
        body=''
        for k,(v,w) in enumerate(zip('abc',[160,80,80])):
            y=75+98*k
            body+=text(14,y-37,v)+line(28,y,380,y)+line(200,y-65,200,y)+text(187,y-54,1)
            body+=path([(200-w,y),*([(200-w,y-49),(200+w,y-49)] if k==1 else [(200,y-49)]),(200+w,y)])
            for m in range(-4,5,2):
                body+=text(200+m*40,y+16,m)
        return plot(298,body,'横轴 ω，单位为 1 000π rad/s。三种频响峰值均归一化到 1。')
    if key in ('trapezoid','joined'):
        body = line(20,125,390,125)+line(25,20,25,125)+text(13,42,1)
        for x,t in [(116,'(1−α)ω₀'),(200,'ω₀'),(284,'(1+α)ω₀')]:
            body+=line(x,37,x,125)+text(x,145,t)
        body+=path([(25,37),(116,37),(284,125),(375,125)])
        if key=='joined':
            body+=path([(25,125),(116,125),(284,37),(375,37)],AMBER)
            body+=text(200,20,'两者相加恒为 1')
        return plot(161,body+dot(200,81)+text(25,145,0)+text(375,145,'ω'),'只画正半轴。ω₀ 对应半高点。' if key=='trapezoid' else '相邻的两个频谱副本在斜边互补。')
    if key=='roll':
        body = line(30,130,370,130)+line(30,24,30,130)
        for v in [0,600,840,1200]:
            body+=text(30+v*.28,149,v)+line(30+v*.28,24,30+v*.28,130)
        for a,c in [(.4,GREEN),(1,AMBER)]:
            body+=graph(lambda x:(30+336*x,130-50*(1+cos(pi*max(0,min(1,(2*x-1+a)/(2*a)))))),color=c)
        return plot(160,body,'横轴为 Hz。两条曲线都经过 600 Hz 半高点。绿色在 840 Hz 截止，橙色在 1 200 Hz 截止。')
    if key=='eye':
        body=''
        for y,n in [(78,1),(228,2)]:
            body+=text(25,y-56,str(n)+'T','start')+line(32,y,380,y)
            for i in range(n):
                w=336/n
                x=36+w*(i+.5)
                body+=line(x,y-51,x,y+51)+text(x,y+64,'抽样')
                for sign,c in [(1,GREEN),(-1,AMBER)]:
                    body+=graph(lambda t:(36+w*(i+t),y-43*sign*sin(pi*t)**2),color=c)+dot(x,y-43*sign,c)
        return plot(302,body,'理想无噪声叠加。每个眼的中心到零门限相距 1，眼高为 2。')
    if key in ('carriers','fsk'):
        b='1011001'
        if key=='carriers':
            return waves(b,[('OOK',lambda i,t:int(b[i])*sin(4*pi*t)),('2PSK',lambda i,t:(1-2*int(b[i]))*sin(4*pi*t)),('2DPSK',lambda i,t:(1-2*int('1101110'[i]))*sin(4*pi*t))],'第三行先改写为相对码 1101110，再按 0 正相、1 反相画图。')
        body=line(24,113,380,113)
        for v,c in [(4,GREEN),(6,AMBER)]:
            body+=graph(lambda x:(25+35*x,113-88*sinc((x-v)/2)**2),0,10,color=c)
        body+=''.join(text(25+35*x,132,x) for x in [0,2,4,6,8,10])
        return waves(b,[('2FSK',lambda i,t:cos(2*pi*(2+int(b[i]))*t))],'遇 1 画三周，遇 0 画两周。')+plot(145,body,'正频率轴以 kHz 计。仅示意两支路的连续谱分量，外侧零点在 2、8 kHz。')

    if key=='receive':
        def branch(bit,mode):
            def value(i,t):
                if i%2!=bit:
                    return 0
                carrier=cos(2*pi*(2+bit*2)*t)
                return [carrier,1,carrier**2,.5][mode]
            return value
        rows=[('2FSK',lambda i,t:cos(2*pi*(2+2*(i%2))*t))]
        for j,name in enumerate(['带通','包络','相乘','低通']):
            rows.extend([(prefix+name,branch(k,j)) for k,prefix in [(1,'高频'),(0,'低频')]])
        return waves('0101',rows,'前两对是分路与包络。后两对是相干相乘与低通，低通输出幅度取 1/2。')
    if key=='psk':
        z=[1,-1,1,-1,-1,1]
        return waves('010110',[('双极基带',z),('2PSK',lambda i,t:z[i]*cos(4*pi*t)),('相乘',lambda i,t:z[i]*cos(4*pi*t)**2),('低通',lambda i,t:z[i]/2)],'同相相乘后低通，正值判 0，负值判 1。')
    if key=='odd':
        return waves('011010',[('规则一',lambda i,t:cos(3*pi*t+[0,0,0,1,1,0][i]*pi)),('规则二',lambda i,t:cos(3*pi*t+[3,2,1,2,1,2][i]*pi/2))],'以 cos 为参考，每格一周半。每次跨过竖线时单独处理相位跳变。')
    if key=='sampling':
        body=line(16,122,388,122)+line(200,18,200,122)+text(200,143,0)
        for m in [-1,0,1]:
            for k in [-2,-1,1,2]:
                f=m*5+k
                x=200+25*f
                c=GREEN if m==0 else AMBER
                body+=path([(x,122),(x,122-44*abs(k))],c)+dot(x,122-44*abs(k),c)+text(x,143,f)
        return plot(155,body,'横轴为 kHz。绿色原谱和两侧橙色副本相距 5 kHz，纵向仅表示冲激权值之比。')
    if key=='mulaw':
        body=line(32,192,366,192)+line(32,12,32,192)+line(32,192,352,22)
        body+=graph(lambda u:(32+32*u,192-170*log(1+10*u)/log(101)),0,10)
        for u in [0,1,2.5,5,7.5,10]:
            body+=dot(32+32*u,192-170*log(1+10*u)/log(101))+text(32+32*u,211,u)
        return plot(222,body+text(16,25,10),'横轴输入电压，纵轴输出电压，单位均为 V。灰线是线性映射，曲线在小信号处更陡。')
    if key.startswith('pcm'):
        v=int(key[3:])
        start,step={635:(512,32),312:(256,16),112:(64,4),1270:(1024,64)}[v]
        k=(v-start)//step
        lo=start+k*step
        mid=lo+step//2
        body=text(200,22,f'幅值所在段 · 每格 {step}Δ')
        for i in range(16):
            color=AMBER if i==k else '#d2e7df'
            body+=f'<rect x="{24+i*22}" y="38" width="21" height="26" fill="{color}"/>'
            body+=text(34+i*22,56,i,color='white' if i==k else GREEN,size=11)
        body+=text(24,83,start,'start')+text(376,83,start+16*step,'end')
        x=44+(v-lo)*312/step
        body+=line(44,137,356,137)+line(x,111,x,137,AMBER)+text(x,104,f'{v}Δ',color=AMBER)
        for j,value in enumerate([lo,mid,lo+step]):
            body+=line(44+156*j,129,44+156*j,145,GREEN)+text(44+156*j,165,value)
        return plot(179,body+dot(x,137),f'放大第 {k} 格（从 0 计）。下方分别标出靠零边界、中点和远端边界，单位为 Δ。')
    if key=='ook':
        b='1001'
        return waves(b,[('基带',b),('带通',lambda i,t:int(b[i])*cos(6*pi*t)),('全波整流',lambda i,t:int(b[i])*abs(cos(6*pi*t))),('包络',b)],'理想包络按峰值归一化。橙线为示意门限，圆点为四个抽样值。',samples=True)
    raise ValueError(key)
