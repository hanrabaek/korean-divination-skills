"""Opening of the Key. IDs match draw-tarot, without reversals."""
import argparse
import json
from pathlib import Path
from secrets import SystemRandom

MAJOR = "바보 마법사 여사제 여황제 황제 교황 연인 전차 힘 은둔자 운명의수레바퀴 정의 매달린사람 죽음 절제 악마 탑 별 달 태양 심판 세계".split()
SUITS = "완드 컵 소드 펜타클".split()
RANKS = "에이스 2 3 4 5 6 7 8 9 10 시종 기사 여왕 왕".split()
NAMES = [''] + MAJOR + [s+' '+r for s in SUITS for r in RANKS]
SIGNS = "양 황소 쌍둥이 게 사자 처녀 천칭 전갈 사수 염소 물병 물고기".split()
LABELS = {1:"추진과일 사랑과기쁨 갈등과손실 재화와생활".split(),
          2:"자기 자원 소통 가정 창작 일상 동반자 공유재산 탐구 사회역할 모임 내면".split(),
          3:SIGNS, 5:"케테르 호크마 비나 헤세드 게부라 티페레트 네차흐 호드 예소드 말쿠트".split()}
ALL = list(range(1,79))

def weight(card):
    if type(card) is not int or card not in ALL:
        raise ValueError('도구 ID는 정수 1~78입니다.')
    if card<=22:
        if card in (1,13,21):
            return 3
        return 9 if card in (2,3,4,11,17,20,22) else 12
    rank=(card-23)%14+1
    return 11 if rank==1 else 7 if rank==11 else 4 if rank>11 else rank

def count(cards,start,direction):
    steps=[]
    seen=set()
    i=start
    while i not in seen:
        seen.add(i)
        step=weight(cards[i])
        j=(i+direction*(step-1))%len(cards)
        steps.append(dict(position=i+1,id=cards[i],card=NAMES[cards[i]],count=step,next=j+1))
        i=j
    return steps

def pair(cards,center):
    if center is None:
        return [[cards[i],cards[-1-i]] for i in range(len(cards)//2)]
    left=cards[:center][::-1]
    right=cards[center+1:]
    pairs=[list(p) for p in zip(left,right)]
    rest=(left if len(left)>len(right) else right)[len(pairs):]
    return pairs+[rest[i:i+2] for i in range(0,len(rest),2)]

def split(deck,op,sign,cuts):
    if op==4:
        i=deck.index(sign)
        return 1,(deck+deck)[i+1:i+37]
    if op==1:
        a,b,c=cuts
        piles=[deck[c:],deck[b:c],deck[a:b],deck[:a]]
    else:
        n=len(LABELS[op])
        piles=[deck[j::n] for j in range(n)]
    return next((j,p) for j,p in enumerate(piles,1) if sign in p)

def reading(sign,direction,decks,cuts=(19,39,58),targets=None):
    weight(sign)
    if type(direction) is not int or direction not in (-1,1) or len(cuts)!=3 or any(type(i) is not int for i in cuts) or not 0<cuts[0]<cuts[1]<cuts[2]<78:
        raise ValueError('시선 방향이나 세 절단점을 확인하세요.')
    if len(decks)!=5 or any(not isinstance(d,list) or any(type(i) is not int for i in d)
                            or sorted(d)!=ALL for d in decks):
        raise ValueError('각 회차에 중복 없는 1~78 전체 배열이 필요합니다.')
    if targets is not None:
        if len(targets)!=6 or any(type(v) is not int or not 1<=v<=m for v,m in zip(targets,[4,12,12,12,12,10])):
            raise ValueError('예상 묶음 범위 오류')
        if targets[1]==targets[2] or targets[3]==targets[4]:
            raise ValueError('본 후보와 대안은 달라야 합니다.')
        expected={1:targets[:1],2:targets[1:3],3:targets[3:5],5:targets[5:]}
    else:
        expected={}
    stages=[]
    for op,deck in enumerate(decks,1):
        k,pile=split(deck,op,sign,cuts)
        stage=dict(stage=op,stack=k,label=LABELS[op][k-1] if op!=4 else '36데칸',
                   pile=pile,expected=expected.get(op))
        stages.append(stage)
        if op in expected and k not in expected[op]:
            if op!=5:
                stage['stop']='사전 지정한 범위 밖'
                break
            stage['note']='예상과 다름. 해석을 재검토할 것'
        center=None if op==4 else pile.index(sign)
        stage['steps']=count(pile,0 if op==4 else center,1 if op==4 else direction)
        stage['pairs']=pair(pile,center)
        if op==4:
            stage['decans']=[dict(position=i+1,sign=SIGNS[i//3],part=i%3+1,
                                  reference=SUITS[(0,3,2,1)[(i//3)%4]]+' '+str(2+i%3+3*((i//3)%3)))
                             for i in range(36)]
    return dict(sign=sign,subject=NAMES[sign],direction=direction,cuts=cuts,
                targets=targets,decks=decks,stages=stages,
                legend={i:NAMES[i] for i in ALL})

def tests():
    from collections import Counter
    assert Counter(map(weight,ALL))==Counter([3]*3+[9]*7+[12]*12+([11]+list(range(2,11))+[7,4,4,4])*4)
    assert [p['position'] for p in count([24,25,26,27],0,1)]==[1,2,4]
    assert count([24,25,26],0,-1)[0]['next']==3
    for sign in ALL:
        for direction in (-1,1):
            out=reading(sign,direction,[ALL]*5)
            for stage in out['stages']:
                pile=stage['pile']
                steps=stage['steps']
                assert steps[-1]['next'] in {p['position'] for p in steps}
                assert sorted(sum(stage['pairs'],[]))==sorted(x for x in pile if x!=sign)
                if stage['stage']==4:
                    assert sign not in pile and len(set(pile))==36 and len(stage['pairs'])==18
                    assert len({p['reference'] for p in stage['decans']})==36
    assert len(reading(1,1,[ALL]*5,targets=[1,1,2,1,2,1])['stages'])==1
    assert 'note' in reading(1,1,[ALL]*5,targets=[4,1,2,1,2,3])['stages'][-1]
    for bad in [[ALL]*4,[[1]*78]*5,[[True]+ALL[1:]]*5]:
        try:
            reading(1,1,bad)
        except ValueError:
            continue
        raise AssertionError('invalid deck accepted')
    print('OK: 156 scenarios, 780 stages, stops and invalid inputs')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--test',action='store_true')
    p.add_argument('--sign',type=int)
    p.add_argument('--face',choices=['left','right'])
    p.add_argument('--cuts',type=int,nargs=3)
    p.add_argument('--targets',type=int,nargs=6)
    p.add_argument('--replay',type=Path)
    a=p.parse_args()
    if a.test:
        tests()
    else:
        try:
            if a.replay:
                if any((a.sign is not None,a.face,a.cuts,a.targets)):
                    p.error('재현은 원래 설정을 사용합니다.')
                data=json.loads(a.replay.read_text(encoding='utf-8'))
                if not isinstance(data,dict):
                    p.error('JSON 객체가 필요합니다.')
                out=reading(**{k:data[k] for k in ['sign','direction','cuts','targets','decks']})
            else:
                if not a.face or a.sign is None:
                    p.error('지시 카드와 방향을 지정하세요.')
                rng=SystemRandom()
                out=reading(a.sign,1 if a.face=='right' else -1,
                            [rng.sample(ALL,78) for _ in range(5)],a.cuts or [19,39,58],a.targets)
            print(json.dumps(out,ensure_ascii=False))
        except (KeyError,TypeError,ValueError,OSError) as error:
            p.error(str(error))
