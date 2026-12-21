import json,random,os,html
from weasyprint import HTML
root=os.path.dirname(os.path.abspath(__file__))
CSS='''@page{size:A4;margin:15mm}body{font-family:"Noto Sans CJK SC",sans-serif;color:#111}
h1{text-align:center;font-size:22px;margin:0 0 8px}.head{font-size:13px;margin-bottom:14px}
table{width:100%;border-collapse:collapse}td{border:1px solid #999;padding:10px 8px;font-size:15px}
.ans{page-break-before:always}'''
def make(fname,title,rows,cols,answers=None):
    def tbl(items):
        trs=''
        for i in range(0,len(items),cols):
            chunk=items[i:i+cols]+['']*(cols-len(items[i:i+cols]))
            trs+='<tr>'+''.join(f'<td>{html.escape(x)}</td>' for x in chunk)+'</tr>'
        return f'<table>{trs}</table>'
    body=f'<h1>{title}</h1><div class="head">姓名：________　日期：________　用时：________　得分：________</div>'+tbl(rows)
    if answers:
        body+=f'<div class="ans"><h1>{title} · 答案</h1>'+tbl(answers)+'</div>'
    HTML(string=f'<style>{CSS}</style>{body}').write_pdf(os.path.join(root,fname))
    print(fname)
for name,label in [('cvcWords','CVC自然拼读50词'),('digraphWords','二合字母20词')]:
    data=json.load(open(os.path.join(root,'data',name+'.json')))
    make(f'英语-{label}-认读表.pdf',label+'认读表',[f"{i+1}. {w['word']}　{w['zh']}" for i,w in enumerate(data)],2)
    make(f'英语-{label}-听写单.pdf',label+'听写单',[f"{i+1}. ____________　{w['zh']}" for i,w in enumerate(data)],2,[f"{i+1}. {w['word']}" for i,w in enumerate(data)])
random.seed(20261221)
def gen(kind,n=48):
    qs=[]
    while len(qs)<n:
        if kind=='within20':
            a,b=random.randint(2,20),random.randint(1,20)
            if random.random()<0.5 and a+b<=20: q,ans=f'{a} + {b} =',a+b
            elif a>=b: q,ans=f'{a} - {b} =',a-b
            else: continue
        elif kind=='within100':
            a,b=random.randint(11,99),random.randint(11,99)
            if random.random()<0.5 and a+b<=100: q,ans=f'{a} + {b} =',a+b
            elif a>=b: q,ans=f'{a} - {b} =',a-b
            else: continue
        else:
            a,b=random.randint(2,9),random.randint(2,9)
            if random.random()<0.5: q,ans=f'{a} × {b} =',a*b
            else: q,ans=f'{a*b} ÷ {a} =',b
        if q not in [x[0] for x in qs]: qs.append((q,ans))
    return qs
for kind,label in [('within20','20以内加减法'),('within100','100以内加减法'),('muldiv','表内乘除法')]:
    qs=gen(kind)
    make(f'数学-{label}48题.pdf',label,[f'{i+1}. {q} ____' for i,(q,a) in enumerate(qs)],4,[f'{i+1}. {a}' for i,(q,a) in enumerate(qs)])
pinyin=[('shān shuǐ','山水'),('rì yuè','日月'),('tiān dì','天地'),('rén kǒu','人口'),('dà xiǎo','大小'),('shàng xià','上下'),('mù ěr','目耳'),('shǒu zú','手足'),('huǒ shān','火山'),('shuǐ tián','水田'),('bái yún','白云'),('hóng huā','红花'),('xiǎo niǎo','小鸟'),('dà xiàng','大象'),('mǎ chē','马车'),('yú ér','鱼儿'),('yǔ sǎn','雨伞'),('fēng chē','风车'),('xuě huā','雪花'),('yuè liang','月亮'),('tài yáng','太阳'),('xīng xing','星星'),('péng you','朋友'),('lǎo shī','老师')]
make('语文-看拼音写词24题.pdf','看拼音写词',[f'{i+1}. {p}（　　　）' for i,(p,w) in enumerate(pinyin)],3,[f'{i+1}. {w}' for i,(p,w) in enumerate(pinyin)])
make('语文-词语注音24题.pdf','词语注音',[f'{i+1}. {w}（　　　　　）' for i,(p,w) in enumerate(pinyin)],3,[f'{i+1}. {p}' for i,(p,w) in enumerate(pinyin)])
make('语文-课文背诵填空.pdf','课文背诵填空',[
 '1. 江南可采莲，____________，鱼戏莲叶间。',
 '2. 鹅，鹅，鹅，____________，白毛浮绿水，____________。',
 '3. 锄禾日当午，____________。谁知盘中餐，____________。',
 '4. 床前明月光，____________。举头望明月，____________。',
 '5. 远看山有色，____________。春去花还在，____________。'],1,
 ['1. 莲叶何田田','2. 曲项向天歌；红掌拨清波','3. 汗滴禾下土；粒粒皆辛苦','4. 疑是地上霜；低头思故乡','5. 近听水无声；人来鸟不惊'])
