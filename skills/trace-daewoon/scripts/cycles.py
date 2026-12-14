"""Compute a directional cycle given an independently verified adjacent jie."""
from datetime import datetime
import argparse
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [STEMS[i%10]+BRANCHES[i%12] for i in range(60)]


def cycles(month, direction, born, boundary, count=8):
    if month not in CYCLE or direction not in ("forward","reverse") or not 1<=count<=12:
        raise ValueError("월주·방향·개수를 확인하세요.")
    if any(t.tzinfo is None for t in (born,boundary)):
        raise ValueError("두 시각 모두 UTC 오프셋이 필요합니다.")
    sign=1 if direction=="forward" else -1
    gap=(boundary-born).total_seconds()*sign/86400
    if not 0<=gap<33:
        raise ValueError("방향에 맞는 직전 또는 직후 절입을 지정하세요.")
    start=gap/3
    return [{"대운":CYCLE[(CYCLE.index(month)+sign*(i+1))%60],
             "시작_경과년":round(start+i*10,6),"종료미포함_경과년":round(start+(i+1)*10,6)}
            for i in range(count)]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("month")
    p.add_argument("direction",choices=["forward","reverse"])
    p.add_argument("born",type=datetime.fromisoformat)
    p.add_argument("boundary",type=datetime.fromisoformat)
    p.add_argument("--count",type=int,default=8)
    try:
        print(json.dumps(cycles(**vars(p.parse_args())),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
