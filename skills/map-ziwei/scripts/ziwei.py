"""Build a basic Zi Wei map from an already resolved lunar month, day and hour."""
import argparse
import json

S,B="甲乙丙丁戊己庚辛壬癸","子丑寅卯辰巳午未申酉戌亥"
PALACES="명 형제 부처 자녀 재백 질액 천이 교우 관록 전택 복덕 부모".split()
BUREAU="금화목토금화수토금목수토화목수금화목토금화수토금목수토화목수"
TRANSFORMS=["염정 파군 무곡 태양","천기 천량 자미 태음","천동 천기 문창 염정",
            "태음 천동 천기 거문","탐랑 태음 우필 천기","무곡 탐랑 천량 문곡",
            "태양 무곡 태음 천동","거문 태양 문곡 문창","천량 자미 천부 무곡","파군 거문 태음 탐랑"]


def map_stars(stem, month, day, hour):
    if stem not in list(S) or hour not in list(B) or not 1<=month<=12 or not 1<=day<=30:
        raise ValueError("연간·확정 음력 월일·시지를 확인하세요.")
    y,h=S.index(stem),B.index(hour)
    life,body=(month+1-h)%12,(month+1+h)%12
    palace_stem=(2*(y%5)+2+(life-2)%12)%10
    cycle=next(i for i in range(60) if i%12==life and i%10==palace_stem)
    element=BUREAU[cycle//2]
    n="__수목금토화".index(element)
    gap=(-day)%n
    zi=(2+(day+gap)//n-1+(-gap if gap%2 else gap))%12
    fu=(4-zi)%12
    stars={name:(zi-offset)%12 for name,offset in zip("자미 천기 태양 무곡 천동 염정".split(),(0,1,3,4,5,8))}
    stars.update({name:(fu+offset)%12 for name,offset in zip("천부 태음 탐랑 거문 천상 천량 칠살 파군".split(),(0,1,2,3,4,5,6,10))})
    extra={"문창":(10-h)%12,"문곡":(4+h)%12,"좌보":(month+3)%12,"우필":(11-month)%12}
    changes=dict(zip(TRANSFORMS[y].split(),["록","권","과","기"]))
    palaces={}
    for i,name in enumerate(PALACES):
        b=(life-i)%12
        palaces[name]={"지지":B[b],"주성":[s for s,v in stars.items() if v==b],
                        "보조":[s for s,v in extra.items() if v==b],
                        "생년사화":{s:t for s,t in changes.items() if (stars|extra)[s]==b}}
    return {"명궁":S[palace_stem]+B[life],"신궁":B[body],"국":element+str(n),"궁":palaces}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name,typ in zip(("stem","month","day","hour"),(str,int,int,str)):
        p.add_argument(name,type=typ)
    try:
        print(json.dumps(map_stars(**vars(p.parse_args())),ensure_ascii=False,indent=2))
    except ValueError as e:
        p.error(str(e))
