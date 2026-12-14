"""Compute the 8/6/3 index from an edition-specific lookup, never from a name."""
import argparse
import json


def index(age,year_value,days,month_value,day,day_value):
    if age<1 or days not in (29,30) or not 1<=day<=days or min(year_value,month_value,day_value)<0:
        raise ValueError("세는나이와 해당 음력 달의 대소·생일, 판본의 수표를 확인하세요.")
    numbers=[age+year_value,days+month_value,day+day_value]
    return {"더한값":numbers,"괘번호":"".join(str(a%b or b) for a,b in zip(numbers,(8,6,3)))}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("age","year_value","days","month_value","day","day_value"):
        p.add_argument(key,type=int)
    try:
        print(json.dumps(index(**vars(p.parse_args())),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
