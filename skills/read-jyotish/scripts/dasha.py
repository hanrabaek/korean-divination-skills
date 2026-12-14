"""Vimshottari intervals in elapsed dasha years from sidereal lunar longitude."""
from fractions import Fraction as F
import argparse
import json

LORDS="케투 금성 태양 달 화성 라후 목성 토성 수성".split()
YEARS=[7,20,6,10,7,18,16,19,17]
NAK=("Ashwini Bharani Krittika Rohini Mrigashira Ardra Punarvasu Pushya Ashlesha "
     "Magha Purva-Phalguni Uttara-Phalguni Hasta Chitra Swati Vishakha Anuradha Jyeshtha "
     "Mula Purva-Ashadha Uttara-Ashadha Shravana Dhanishtha Shatabhisha Purva-Bhadrapada "
     "Uttara-Bhadrapada Revati").split()


def dasha(lon):
    x=F(str(lon))
    if not 0<=x<360:
        raise ValueError("항성황경은 0 이상 360 미만입니다.")
    index,fraction=divmod(x*3/40,1)
    start=-fraction*YEARS[index%9]
    rows=[]
    for i in range(10):
        k=(index+i)%9
        end=start+YEARS[k]
        sub=[]
        left=start
        for j in range(9):
            v=(k+j)%9
            right=left+F(YEARS[k]*YEARS[v],120)
            if right>0 and left<120:
                sub.append([LORDS[v],round(float(max(0,left)),7),round(float(min(120,right)),7)])
            left=right
        if sub:
            rows.append([LORDS[k],round(float(max(0,start)),7),round(float(min(120,end)),7),sub])
        start=end
    return {"낙샤트라":NAK[index],"파다":int(fraction*4)+1,"경과년_대운과소운":rows}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("sidereal_moon",help="십진수 또는 분수")
    try:
        print(json.dumps(dasha(p.parse_args().sidereal_moon),ensure_ascii=False))
    except (ValueError,ZeroDivisionError) as e:
        p.error(str(e))
