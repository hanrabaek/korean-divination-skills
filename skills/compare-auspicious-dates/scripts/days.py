"""Folk direction by verified lunar day. Not a solar-to-lunar converter."""
import argparse
import json


def direction(day,month_days):
    if month_days not in (29,30) or not 1<=day<=month_days:
        raise ValueError("유효한 음력 날짜와 대소를 확인하세요.")
    return ("동","남","서","북","손 없음")[(day-1)%10//2]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("length",type=int,choices=[29,30])
    p.add_argument("days",nargs="+",type=int)
    a=p.parse_args()
    try:
        print(json.dumps([[d,direction(d,a.length)] for d in a.days],ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
