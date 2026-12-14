"""Calendar-year personal numbers. Display arithmetic traces without storing inputs."""
from datetime import date
import argparse
import json


def trace(n, keep=False):
    result=[n]
    while n>9 and not (keep and n in {11,22,33}):
        n=sum(map(int,str(n)))
        result.append(n)
    return result


def numbers(birth,target):
    if target<birth:
        raise ValueError("대상일이 출생일보다 이릅니다.")
    parts=[trace(n,True) for n in (birth.year,birth.month,birth.day)]
    year=trace(birth.month+birth.day+target.year)
    month=trace(year[-1]+target.month)
    return {"생명수_연월일_분리":parts,"생명수":trace(sum(v[-1] for v in parts),True),
            "개인연":year,"개인월":month,"개인일":trace(month[-1]+target.day)}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("birth",type=date.fromisoformat)
    p.add_argument("target",type=date.fromisoformat)
    try:
        print(json.dumps(numbers(**vars(p.parse_args())),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
