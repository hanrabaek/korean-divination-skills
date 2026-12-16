"""Historical deals and contextual analysis. Use positive IDs for historical deals."""
import argparse
import json
import secrets
import sys
from collections import Counter
from pathlib import Path
from reading import deal, DECK

RNG = secrets.SystemRandom()
FULL = list(range(1,79))
SUITS = ['완드','컵','소드','펜타클']
ELEMENTS = ['불','물','공기','흙']
THEMES = {
'오늘':'focus 주의할일','주간':'week 일정과여유','월간':'season 시기별조정','연간':'year 반복되는조건',
'종합':'houses 생활영역의연결','솔로':'block 만날접점','썸':'bond 표현의상호성','속마음':'bond 관찰한신호와추측',
'연애':'love 약속과행동','연락':'test 동의와연락경로','재회':'return 이별원인의변화',
'결혼':'marry 생활비와돌봄합의','이혼':'cross 안전과생활기반','인간관계':'bond 관계의경계',
'취업':'act 역량의증거','이직':'choice 잔류와이동비용','사업':'work 수요와운영비',
'재물':'block 실제수입과지출','학업':'block 반복되는실수','이사':'decision 주거비와이동시간',
'창작':'act 원고의약점과재독반응','자기성찰':'test 가설을뒤집는경험','영성':'pair 일상에서실천할가치',
'선택':'decision 두대안의동일한기준','시기':'time 먼저충족할조건','예아니오':'test 지지와반례',
'건강':'pair 검사와상담준비','법률':'pair 문서와상담준비','투자':'pair 손실위험과과신'}
FOCUS = {
'연애':['누가 먼저 시간을 내는가','표현에 응답이 있는가','서로의 말을 어떻게 이해했나','약속을 실제로 지키는가'],
'재회':['접촉을 허락했나','추억과 현재 의사를 구분했나','갈등을 어떻게 풀었나','변화가 반복 행동으로 확인되나'],
'결혼':['누가 준비를 맡는가','둘이 원하는 가족상은 같은가','합의에 빠진 조건은 무엇인가','주거와 돌봄 비용을 어떻게 나누나'],
'사업':['시험할 시장은 어디인가','고객이 재방문하는가','결정 권한이 명확한가','운영비를 감당할 수 있는가'],
'이직':['새 역할에서 해 볼 일은 무엇인가','팀의 지원은 충분한가','계약에서 확인할 점은 무엇인가','보상과 이동 비용은 어떻게 달라지나'],
'학업':['어떻게 시작할까','어떤 도움을 구할까','오답 원인은 무엇인가','연습을 지속할 여건이 있는가'],
'창작':['무엇이 사건을 일으키나','인물은 무엇을 기대하나','선택의 논리가 맞나','완성까지 필요한 작업은 무엇인가']}
THOTH = {9:'Lust',12:'Adjustment',15:'Art',21:'Aeon',22:'Universe',11:'Fortune',6:'The Hierophant'}
RANKS = ['발생','짝과대립','확장','안정','균열','조율','시험','반복','축적','결산','탐색','접근','유지','결정']
THOTH_PIPS = [
'지배 덕 완성 투쟁 승리 용기 신속 힘 억압',
'사랑 풍요 사치 실망 즐거움 방탕 무기력 행복 포만',
'평화 슬픔 휴전 패배 과학 무익 간섭 잔혹 파멸',
'변화 작업 권력 걱정 성공 실패 신중 이득 부']
RISK={'건강','법률','투자','이혼','재물'}

def check(ids,n):
    if len(ids)!=n or any(type(i) is not int or i not in FULL for i in ids) or len(set(ids))!=n:
        raise ValueError('양의 ID와 중복, 장수를 확인하세요.')

def historical(method, sign=None, suit=None, record=None):
    total={'papus7':7,'papus19':19,'waite77':77,'major22':22,
           'etteilla1':78,'etteilla2':78,'etteilla3':78,'etteilla4':7}[method]
    if method in ('papus19','waite77'):
        check([sign],1)
        if method=='papus19' and sign>22:
            raise ValueError('파퓌스 지시 카드는 메이저로 지정하세요.')
    elif sign is not None:
        raise ValueError('이 방식은 별도 지시 카드를 받지 않습니다.')
    if method!='papus7' and suit is not None:
        raise ValueError('슈트는 papus7에만 지정합니다.')
    if method=='papus7':
        if suit not in SUITS:
            raise ValueError('질문에 맞는 슈트를 지정하세요.')
        start=23+14*SUITS.index(suit)
        pool=range(start,start+14)
    if record is not None:
        ids=list(record)
        if method=='waite77' and len(ids)==42:
            check(ids,42)
            if sign in ids:
                raise ValueError('지시 카드 중복')
            ids+=RNG.sample(sorted(set(FULL)-set(ids)-{sign}),35)
    elif method=='papus7':
        ids=RNG.sample(pool,4)+RNG.sample(RNG.sample(FULL[:22],7),3)
    elif method=='papus19':
        ids=RNG.sample(FULL[22:],12)+RNG.sample([i for i in FULL[:22] if i!=sign],7)
    elif method=='waite77':
        first=[abs(p['id']) for p in deal('waite42',sign=sign)['positions']]
        ids=first+RNG.sample(sorted(set(FULL)-set(first)-{sign}),35)
    elif method=='etteilla1':
        ids=[]
        pool=FULL[:]
        for n in (26,17,11):
            RNG.shuffle(pool)
            ids.extend(pool[n:2*n])
            pool=pool[:n]+pool[2*n:]
        ids.extend(pool)
    else:
        ids=RNG.sample(FULL[:22] if method=='major22' else FULL,total)
    check(ids,total)
    if sign in ids:
        raise ValueError('지시 카드 중복')
    if method=='papus7' and (not set(ids[:4])<=set(pool) or max(ids[4:])>22):
        raise ValueError('지정 슈트 4장 뒤에 메이저 3장을 놓으세요.')
    if method=='papus19' and (min(ids[:12])<=22 or max(ids[12:])>22):
        raise ValueError('마이너 12장 뒤에 메이저 7장을 놓으세요.')
    if method=='major22' and max(ids)>22:
        raise ValueError('메이저 카드만 사용하세요.')
    out=dict(method=method,sign=sign,suit=suit,record=ids,mode=('42장 유지·35장 추가 추첨' if method=='waite77' and record is not None and len(record)==42 else '재현' if record is not None else '추첨'),
             source='창작' if method=='major22' else '문헌 구조의 디지털 응용',
             cards=[DECK[i-1] for i in ids])
    def group(label,a,b):
        return dict(role=label,positions=list(range(a,b+1)))
    if method=='waite77':
        out['first42']=[group(f'{i+1}행 우→좌',7*i+1,7*i+7) for i in range(6)]
        out['follow35']=[]
        j=43
        for n,role in zip([7,6,5,4,2,11],['환경','당사자','외부 사건','뜻밖의 변수','위안','앞선 모호함만 해명']):
            out['follow35'].append(group(role,j,j+n-1))
            j+=n
    elif method=='papus7':
        out['roles']=['시작','정점','장애','마무리','과거','현재','전망']
        out['xy']=[(-3,0),(0,3),(3,0),(0,-3),(-1,-1),(1,-1),(0,1)]
    elif method=='papus19':
        out['xy']=[(-3,0),(-2,1),(-1,2),(0,3),(1,2),(2,1),(3,0),(2,-1),(1,-2),(0,-3),(-1,-2),(-2,-1),
                   (-5,0),(0,-5),(5,0),(0,5),(-1,-1),(1,-1),(0,1)]
        out['axes']={'시작':[13,1],'정점':[14,10],'장애':[15,7],'마무리':[16,4]}
        out['time']={'과거':[17,1,2,3,4],'현재':[18,4,5,6,7],'전망':[19,7,8,9,10,11,12]}
    elif method=='etteilla1':
        out['rows']=[group('영혼',1,26),group('생각',27,43),group('몸과 생활',44,54)]
        out['unused']=ids[54:]
    elif method=='etteilla2':
        out.update(line=group('우→좌',1,17),check_positions=[18,78],
                   pairs=[[i,18-i] for i in range(1,9)],center=9)
    elif method=='etteilla3':
        out['pairs']={'과거':[[i,33+i] for i in range(1,12)],
                      '현재':[[i,i+22] for i in range(23,34)],
                      '전망':[[i,78-i] for i in range(12,23)]}
        out['unused']=ids[66:]
    elif method=='etteilla4':
        out['line']=group('보충 질문 우→좌',1,7)
    else:
        out['groups']=[group('나의 전제',1,1),group('시작',2,8),group('변화',9,15),group('마무리',16,22)]
    return out

def interpret(topic, key=None, deck='RWS', replay=None, reverse=False, sign=None, face='right', policy='plain'):
    if deck not in ('RWS','Marseille','Thoth') or policy not in ('plain','dignity'):
        raise ValueError('덱이나 방향 규칙 오류')
    if replay is not None and any(type(i) is not int for i in replay):
        raise ValueError('정수 ID만 허용합니다.')
    if (policy=='dignity' or deck=='Thoth') and (reverse or (replay and min(replay)<0)):
        raise ValueError('원소 강약법과 이 토트 모드에서는 역방향을 병용하지 않습니다.')
    default,criterion=THEMES[topic].split()
    key=key or default
    if key=='list':
        raise ValueError('목록 조회는 reading.py list를 사용하세요.')
    if face=='left' and key!='waite':
        raise ValueError('좌우 반전은 waite 전용입니다.')
    if deck!='RWS' and key in ('waite','waite42'):
        raise ValueError('웨이트 원전은 RWS 모드에서 사용하세요.')
    base=deal(key,reverse,replay,sign)
    base.update(deck=deck,topic=topic,criterion=criterion,policy=policy,face=face,
                scope='현실 자료와 상담 준비만' if topic in RISK else '상징 해석')
    positions=base['positions']
    ranks={}
    counts=Counter()
    for p in positions:
        i=abs(p['id'])
        n=p['deal']
        if key=='waite' and face=='left' and n in (5,6):
            p['x']=-p['x']
        if topic=='월간' and key=='season':
            p['role']=['월초','중순 전반','중순 후반','월말'][n-1]
            base['source']='D'
        if key in ('72','78') and topic=='연간':
            p['role']=(str((n-1)//6+1)+'월' if n<=72 else '연간 결산')+'·'+p['role'].split('-')[-1]
        if deck!='RWS':
            p.pop('image')
        if i<=22:
            p['number']=({9:11,12:8}.get(i,i-1) if deck!='RWS' else i-1)
            if deck=='Thoth':
                p['card']=THOTH.get(i,p['card'])
            if deck!='RWS':
                p['hint']='판본의 제목·그림 확인 후 적용할 공통 주제 · '+p['hint']
            p['prompt']=criterion
        else:
            s,r=divmod(i-23,14)
            ranks.setdefault(r+1,[]).append(n)
            counts[s]+=1
            p['element']=ELEMENTS[s]
            p['prompt']=FOCUS[topic][s] if topic in FOCUS else criterion+' · '+['추진','감정','판단','생활 조건'][s]
            if deck!='RWS':
                title=['봉','잔','검','동전'][s] if deck=='Marseille' else ['Wands','Cups','Swords','Disks'][s]
                roles=['Valet','Cavalier','Reine','Roi'] if deck=='Marseille' else ['Princess','Prince','Queen','Knight']
                label=str(r+1) if r<10 else roles[r-10]
                p['card']=title+' '+label
                p['hint']=RANKS[r] if deck=='Marseille' or r==0 else (
                    THOTH_PIPS[s].split()[r-1] if r<10 else ['현실화','사고와 조정','수용과 숙성','추진력'][r-10])
                if i!=p['id']:
                    p['hint']+=' · 막힘과 과잉을 대조'
    base['absent']=[SUITS[s] for s in range(4) if not counts[s]]
    base['repeated']={r:ns for r,ns in ranks.items() if len(ns)>1}
    if len(positions)==78:
        base['repeated']={}
        base['distribution_note']='전 덱 합계는 고정. 각 여섯 자리 안에서 비교'
    groups={'bond':[[1,3],[1,2],[3,2]],'choice':[[2,4],[3,5]],'decision':[[2,4],[3,5],[1,7]],
            'nine':[[5,j] for j in [2,8,4,6,1,9,3,7]],'year':[[i,i+6] for i in range(2,8)],
            'waite':[[1,2],[3,4],[5,6],[7,8],[9,10]],'modern':[[1,2],[3,5],[4,6],[7,8],[9,10]],
            'ab':[[1,2]],'marry':[[1,2],[3,4],[5,6]],'work':[[i,i+4] for i in range(1,5)],
            'romany':[[i,i+7] for i in range(1,15)]}
    if key.isdecimal() or key=='waite42':
        width=7 if key=='waite42' else 6
        pairs=[[i,i+1] for i in range(1,len(positions)) if i%width]
        pairs+=[[i,i+width] for i in range(1,len(positions)-width+1)]
    else:
        pairs=groups.get(key,[list(pair) for pair in zip(base['read_order'],base['read_order'][1:])])
    base['links']=[]
    for a,b in pairs:
        left,right=positions[a-1],positions[b-1]
        x,y=left.get('element'),right.get('element')
        link=dict(pair=[a,b],roles=[left['role'],right['role']])
        if policy=='dignity':
            link['relation']=('대응 보류' if not x or not y else '강조' if x==y else
                '마찰' if {x,y} in ({'불','물'},{'공기','흙'}) else '협력 가설')
        base['links'].append(link)
    if topic in ('시기','예아니오'):
        base['limit']='확정 날짜와 확률 제외. 관찰 가능한 선행 조건과 반례를 함께 제시'
    return base

def follow(data,at,extra=None,count=1):
    if not isinstance(data,dict) or not isinstance(data.get('positions'),list) or any(
            type(x.get('id')) is not int for x in data['positions']+data.get('new_clarifiers',[])):
        raise ValueError('원래 배열의 기록 형식을 확인하세요.')
    if data.get('deck')!='RWS' or data.get('spread')=='waite42':
        raise ValueError('일반 RWS 기록만 가능. 42장은 waite77로 연결하세요.')
    previous=data.get('new_clarifiers',[])
    size=len(data['positions'])
    seen=[abs(p['id']) for p in data['positions']+previous]
    if data.get('sign') is not None:
        seen.append(data['sign'])
    check(seen,len(seen))
    parents=Counter(p['parent'] for p in previous)
    if any(k not in range(1,size+1) or v>2 for k,v in parents.items()):
        raise ValueError('기존 보조 기록 오류')
    if extra is not None:
        count=len(extra)
    pool=sorted(set(FULL)-set(seen))
    if not 1<=at<=size or not 1<=count<=min(len(pool),2-parents[at]):
        raise ValueError('자리당 누적 두 장과 남은 카드 수를 확인하세요.')
    provided=extra is not None
    if extra is None:
        extra=RNG.sample(pool,count)
    check(seen+[abs(i) for i in extra],len(seen)+len(extra))
    if data.get('policy')=='dignity' and min(extra)<0:
        raise ValueError('원소 모드는 역방향을 쓰지 않습니다.')
    return dict(data,new_clarifiers=previous+[dict(parent=at,id=i,name=DECK[abs(i)-1],
               mode='기록' if provided else '추첨') for i in extra])

def test():
    for key,sign,suit in [('papus7',None,'컵'),('papus19',2,None),('waite77',2,None),
                          ('major22',None,None)]+[('etteilla'+str(i),None,None) for i in range(1,5)]:
        o=historical(key,sign,suit)
        assert historical(key,sign,suit,o['record'])==dict(o,mode='재현')
        if key=='waite77':
            assert sorted(o['record']+[sign])==FULL
            assert historical(key,sign,record=o['record'][:42])['record'][:42]==o['record'][:42]
            assert [len(g['positions']) for g in o['follow35']]==[7,6,5,4,2,11]
        if key=='etteilla3':
            assert sorted(j for pairs in o['pairs'].values() for p in pairs for j in p)==list(range(1,67))
    for topic in THEMES:
        for deck in ['RWS','Marseille','Thoth']:
            out=interpret(topic,deck=deck)
            assert out['positions']
    for deck in ['RWS','Marseille','Thoth']:
        p=interpret('연간','78',deck,FULL)['positions']
        assert p[8]['number']==(8 if deck=='RWS' else 11)
        assert p[-1]['role']=='연간 결산·점검'
        if deck!='RWS':
            assert not any('image' in x for x in p)
    assert interpret('연애','time',replay=[23,37,51],policy='dignity')['links'][0]['relation']=='마찰'
    d=interpret('결혼','bond',replay=[1,2,3])
    e=follow(follow(d,2,[-4]),2,[5])
    assert len(e['new_clarifiers'])==2
    for fn in [lambda:follow(e,2),lambda:follow(e,1,[4]),lambda:historical('papus7',suit='컵',record=list(range(1,8))),
               lambda:interpret('재회','time','Thoth',[-2,1,3]),lambda:interpret('사업','time',replay=[1,2,-1])]:
        try:
            fn()
        except ValueError:
            continue
        raise AssertionError('예외가 필요한 입력')
    print('OK',len(THEMES),'topics, 3 decks, 8 historical/custom modes, replay and exclusions')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['test','read','follow','papus7','papus19','waite77','major22']+['etteilla'+str(i) for i in range(1,5)])
    p.add_argument('--topic',choices=THEMES,default='종합')
    p.add_argument('--layout')
    p.add_argument('--deck',choices=['RWS','Marseille','Thoth'],default='RWS')
    p.add_argument('--sign',type=int)
    p.add_argument('--suit',choices=SUITS)
    p.add_argument('--replay',type=int,nargs='+')
    p.add_argument('--face',choices=['left','right'],default='right')
    p.add_argument('--reverse',action='store_true')
    p.add_argument('--dignity',action='store_true')
    p.add_argument('--file',type=Path)
    p.add_argument('--at',type=int)
    p.add_argument('--count',type=int,default=1)
    a=p.parse_args()
    try:
        if a.mode=='test':
            test()
            sys.exit()
        if a.mode!='follow' and (a.file or a.at is not None or a.count!=1):
            p.error('보조 기록은 follow에서만 사용하세요.')
        if a.mode!='read' and (a.reverse or a.deck!='RWS' or a.layout or a.dignity or a.face!='right' or a.topic!='종합'):
            p.error('읽기 설정은 read에서만 사용하세요.')
        if a.mode=='read' and a.suit is not None:
            p.error('슈트는 papus7 전용입니다.')
        if a.mode=='follow':
            if not a.file or not a.at:
                p.error('기록과 보충할 위치가 필요합니다.')
            out=follow(json.loads(a.file.read_text(encoding='utf8')),a.at,a.replay,a.count)
        elif a.mode=='read':
            out=interpret(a.topic,a.layout,a.deck,a.replay,a.reverse,a.sign,a.face,'dignity' if a.dignity else 'plain')
        else:
            if a.reverse or a.deck!='RWS' or a.layout or a.dignity:
                p.error('전용 배열은 양의 RWS 호환 ID로 실행하세요.')
            out=historical(a.mode,a.sign,a.suit,a.replay)
        print(json.dumps(out,ensure_ascii=False))
    except (KeyError,ValueError,TypeError,OSError,AttributeError,ImportError) as err:
        p.error(str(err))

