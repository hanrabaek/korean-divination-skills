"""Bind one signed RWS record to named positions and reference meanings."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import secrets
import sys
from tarot import DECK, spread

root=Path(__file__).resolve().parents[2]
def locate(name, env):
    if os.getenv(env):
        return Path(os.environ[env]).resolve()
    if (root/name/'SKILL.md').is_file():
        return root/name
    for path in root.glob('skill-*/SKILL.md'):
        if ('name: '+name) in path.read_text(encoding='utf8').splitlines()[:6]:
            return path.parent
    raise ValueError(name+' 설치 경로를 확인하세요.')

def deal(key, reverse=False, replay=None, sign=None, clarify=None):
    sys.path.insert(0,str(locate('map-tarot-spreads','TAROT_LAYOUT_DIR')/'scripts'))
    from layout import layout, plans
    if key=='list':
        return {k:len(v['positions']) for k,v in plans.items()}
    path=locate('lookup-tarot-cards','TAROT_CARD_DIR')/'references/cards.json'
    cards=json.loads(path.read_text(encoding='utf8'))
    if [c['ko'] for c in cards]!=DECK:
        raise ValueError('카드 사전과 추첨 ID 불일치')
    plan=layout(key)
    n=len(plan['positions'])
    if (key in ['waite','waite42']) != (sign is not None) or (sign is not None and sign not in range(1,79)):
        raise ValueError('waite와 waite42에만 지시 카드 ID 1~78이 필요합니다.')
    rng=secrets.SystemRandom()
    def signed(i):
        return -i if reverse and rng.getrandbits(1) else i
    if replay is not None:
        if len(replay)!=n or reverse or sign in map(abs,replay):
            raise ValueError('재현 장수·방향·지시 카드를 확인하세요.')
        rows=spread(replay=replay)
    elif key=='waite42':
        deck=rng.sample(range(1,79),78)
        # The top layer is the last block of seven after redealing.
        groups=[deck[35:42],deck[21:35],deck[:21]]
        for group in groups:
            rng.shuffle(group)
        ids=sum(groups,[])
        if sign in ids:
            ids[ids.index(sign)]=rng.choice(deck[42:])
        rows=spread(replay=[signed(i) for i in ids])
    elif sign:
        rows=spread(replay=[signed(i) for i in rng.sample([j for j in range(1,79) if j!=sign],n)])
    else:
        rows=spread(n,reverse)
    positions=[]
    for slot,(i,name,direction) in zip(plan['positions'],rows,strict=True):
        card=cards[abs(i)-1]
        positions.append(dict(slot,id=i,card=name,direction=direction,suit=card['suit'] or 'Major',
                              image=card['image'],hint=card['upright' if i>0 else 'reversed']))
    extra=[]
    if clarify:
        at,count=clarify
        pool=sorted(set(range(1,79))-{abs(row[0]) for row in rows}-{sign})
        if not 1<=at<=n or not 1<=count<=min(2,len(pool)):
            raise ValueError('보조 위치, 최대 두 장, 잔여 덱을 확인하세요.')
        extra=[dict(parent=at,id=signed(i),name=DECK[i-1]) for i in rng.sample(pool,count)]
    return dict(deck='RWS',mode='replay' if replay is not None else 'draw',spread=key,
                source=plan['source'],lens=plan['lens'],sign=sign,positions=positions,
                read_order=[p['deal'] for p in sorted(positions,key=lambda x:x['read'])],
                counts=Counter(p['suit'] for p in positions),new_clarifiers=extra)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key')
    parser.add_argument('--reverse',action='store_true')
    parser.add_argument('--sign',type=int)
    parser.add_argument('--replay',type=int,nargs='+')
    parser.add_argument('--clarify',type=int,nargs=2)
    try:
        print(json.dumps(deal(**vars(parser.parse_args())),ensure_ascii=False))
    except (ValueError,OSError,ImportError) as error:
        parser.error(str(error))
