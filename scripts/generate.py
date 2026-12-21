import json,random,os
random.seed(20261221)
root=os.path.join(os.path.dirname(__file__),'..')
def load(f):
    return json.load(open(os.path.join(root,'data',f+'.json')))
def sheet(title,rows,cols,path,answers=None):
    lines=[f'# {title}','',f'姓名：________　日期：________　用时：________　得分：________','']
    lines.append('| '+' | '.join(['题目']*cols)+' |')
    lines.append('| '+' | '.join(['---']*cols)+' |')
    for i in range(0,len(rows),cols):
        chunk=rows[i:i+cols]+['']*(cols-len(rows[i:i+cols]))
        lines.append('| '+' | '.join(chunk)+' |')
    if answers:
        lines+=['','## 答案','']
        for i in range(0,len(answers),cols):
            chunk=answers[i:i+cols]+['']*(cols-len(answers[i:i+cols]))
            lines.append('| '+' | '.join(chunk)+' |')
    open(os.path.join(root,path),'w').write('\n'.join(lines)+'\n')

# English word sheets
for name,title in [('cvcWords','CVC 自然拼读词（50词）'),('digraphWords','二合字母词（20词）')]:
    data=load(name)
    rows=[f"{i+1}. {w['word']}　{w.get('zh','')}" for i,w in enumerate(data)]
    sheet(title+'·认读记忆表',rows,2,f'english/{name}-reading.md')
    rows=[f"{i+1}. ________　{w.get('zh','')}" for i,w in enumerate(data)]
    ans=[f"{i+1}. {w['word']}" for i,w in enumerate(data)]
    sheet(title+'·听写默写单',rows,2,f'english/{name}-dictation.md',ans)

# Math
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
for kind,title in [('within20','20以内加减法'),('within100','100以内加减法'),('muldiv','表内乘除法')]:
    qs=gen(kind)
    sheet(title,[f'{i+1}. {q} ____' for i,(q,a) in enumerate(qs)],4,f'math/{kind}.md',
          [f'{i+1}. {a}' for i,(q,a) in enumerate(qs)])

# Chinese
pinyin=[('shān shuǐ','山水'),('rì yuè','日月'),('tiān dì','天地'),('rén kǒu','人口'),('dà xiǎo','大小'),('shàng xià','上下'),('mù ěr','目耳'),('shǒu zú','手足'),('huǒ shān','火山'),('shuǐ tián','水田'),('bái yún','白云'),('hóng huā','红花'),('xiǎo niǎo','小鸟'),('dà xiàng','大象'),('mǎ chē','马车'),('yú ér','鱼儿'),('yǔ sǎn','雨伞'),('fēng chē','风车'),('xuě huā','雪花'),('yuè liang','月亮'),('tài yáng','太阳'),('xīng xing','星星'),('péng you','朋友'),('lǎo shī','老师')]
sheet('看拼音写词·补字',[f'{i+1}. {p}（　　）' for i,(p,w) in enumerate(pinyin)],3,'chinese/pinyin-write.md',[f'{i+1}. {w}' for i,(p,w) in enumerate(pinyin)])
sheet('词语注音·拼音抽卡',[f'{i+1}. {w}（　　　　）' for i,(p,w) in enumerate(pinyin)],3,'chinese/word-pinyin.md',[f'{i+1}. {p}' for i,(p,w) in enumerate(pinyin)])
poems=['''# 课文背诵填空

姓名：________　日期：________

1. 江南可采莲，________，鱼戏莲叶间。
2. 鹅，鹅，鹅，________，白毛浮绿水，________。
3. 锄禾日当午，________。谁知盘中餐，________。
4. 床前明月光，________。举头望明月，________。
5. 远看山有色，________。春去花还在，________。

## 答案

1. 莲叶何田田
2. 曲项向天歌；红掌拨清波
3. 汗滴禾下土；粒粒皆辛苦
4. 疑是地上霜；低头思故乡
5. 近听水无声；人来鸟不惊
''']
open(os.path.join(root,'chinese/poem-fill.md'),'w').write(poems[0])
print('done')
