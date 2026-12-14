"""Major aspects for one list or across two lists of known ecliptic longitudes."""
import argparse
import itertools
import json

SIGNS="양 황소 쌍둥이 게 사자 처녀 천칭 전갈 사수 염소 물병 물고기".split()


def points(values):
    result={}
    for token in values:
        key,sep,value=token.partition("=")
        if not sep or not key or key in result or not 0<=float(value)<360:
            raise ValueError("천체명=황경 형식으로 0 이상 360 미만의 값을 한 번씩 입력하세요.")
        result[key]=float(value)
    return result


def angles(a, b=None, orb=3):
    if not 0<=orb<=14:
        raise ValueError("허용 오브 범위는 0~14도입니다.")
    pairs=itertools.product(a.items(),b.items()) if b else itertools.combinations(a.items(),2)
    rows=[]
    for (left,x),(right,y) in pairs:
        sep=abs((x-y+180)%360-180)
        target=min((0,60,90,120,180),key=lambda t:abs(sep-t))
        delta=abs(target-sep)
        if delta<=orb+1e-10:
            rows.append({"A":left,"B":right,"각":target,"거리":round(sep,6),"오브":round(delta,6)})
    return sorted(rows,key=lambda row:row["오브"])


def locations(group):
    return {k:[SIGNS[int(x//30)],x%30] for k,x in group.items()}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("a",nargs="+")
    p.add_argument("--other",nargs="+")
    p.add_argument("--orb",type=float,default=3)
    args=p.parse_args()
    try:
        a,b=points(args.a),points(args.other or [])
        print(json.dumps({"A":locations(a),"B":locations(b),"각":angles(a,b,args.orb)},ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
