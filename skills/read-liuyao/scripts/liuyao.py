"""Eight palaces and Na Jia. Display lines in casting order, lowest first."""
import argparse
import json

B="子丑寅卯辰巳午未申酉戌亥"
S="甲乙丙丁戊己庚辛壬癸"
T="坤震坎兌艮離巽乾"
E="목화토금수"
TE="토목수금토화목금"
BE="수토목목토화화토금금토수"
BR=["未巳卯丑亥酉","子寅辰午申戌","寅辰午申戌子","巳卯丑亥酉未",
    "辰午申戌子寅","卯丑亥酉未巳","丑亥酉未巳卯","子寅辰午申戌"]
ST=["乙癸","庚庚","戊戊","丁丁","丙丙","己己","辛辛","甲壬"]
KIN="형제 자손 처재 관귀 부모".split()


def palace(value):
    for tri in range(8):
        for change,mask in enumerate((0,1,3,7,15,31,23,16)):
            if (tri*9)^mask==value:
                return tri,change,(6,1,2,3,4,5,4,3)[change]
    raise ValueError("팔궁 배정 오류")


def layout(lines,day=None,month=None):
    if len(lines)!=6 or any(v not in (6,7,8,9) for v in lines):
        raise ValueError("초효부터 차례대로 6~9의 합계 여섯 개가 필요합니다.")
    base=sum((x%2)<<i for i,x in enumerate(lines))
    other=base ^ sum(1<<i for i,x in enumerate(lines) if x in (6,9))
    tri,change,world=palace(base)
    response=(world+2)%6+1
    void=None
    if day is not None:
        cycle=[S[i%10]+B[i%12] for i in range(60)]
        idx=cycle.index(day)//10
        void=[B[(10-2*idx+i)%12] for i in range(2)]
    if month is not None and month not in list(B):
        raise ValueError("절월의 지지 한 자가 필요합니다.")
    def entry(value,i):
        t=(value>>(3*(i//3)))&7
        b=BR[t][i]
        element=BE[B.index(b)]
        return [ST[t][i//3]+b,element,KIN[(E.index(element)-E.index(TE[tri]))%5]]
    rows=[]
    for i,x in enumerate(lines):
        item=entry(base,i)
        b=item[0][1]
        rows.append({"효":i+1,"세응":"세" if i+1==world else "응" if i+1==response else "",
                     "본":item,"동변":entry(other,i) if x in (6,9) else None,
                     "순공":b in void if void else None,
                     "월파":(B.index(b)-B.index(month))%12==6 if month else None})
    return {"궁":T[tri],"궁오행":TE[tri],"단계":("본궁","일세","이세","삼세","사세","오세","유혼","귀혼")[change],
            "공망":void,"아래부터":rows}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lines",type=int,nargs=6)
    p.add_argument("--day")
    p.add_argument("--month")
    try:
        print(json.dumps(layout(**vars(p.parse_args())),ensure_ascii=False,indent=2))
    except ValueError as e:
        p.error(str(e))
