"""Sample without replacement or replay signed card numbers from 1 through 78."""
import argparse
import json
import secrets

MAJOR="바보 마법사 여사제 여황제 황제 교황 연인 전차 힘 은둔자 운명의수레바퀴 정의 매달린사람 죽음 절제 악마 탑 별 달 태양 심판 세계".split()
RANKS="에이스 2 3 4 5 6 7 8 9 10 시종 기사 여왕 왕".split()
DECK=MAJOR+[s+" "+r for s in ["완드","컵","소드","펜타클"] for r in RANKS]


def spread(count=None, reverse=False, replay=None):
    if replay is None:
        if count is None or not 1<=count<=78:
            raise ValueError("카드 수는 1~78입니다.")
        rng=secrets.SystemRandom()
        cards=[-i if reverse and rng.getrandbits(1) else i for i in rng.sample(range(1,79),count)]
    else:
        cards=replay
        if count is not None or reverse or not cards or len({abs(i) for i in cards})!=len(cards) or any(not 1<=abs(i)<=78 for i in cards):
            raise ValueError("다시 읽을 때는 중복 없는 부호 있는 번호만 사용하세요.")
    return [[i,DECK[abs(i)-1],"정" if i>0 else "역"] for i in cards]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count",type=int)
    p.add_argument("--reverse",action="store_true")
    p.add_argument("--replay",nargs="+",type=int)
    try:
        print(json.dumps(spread(**vars(p.parse_args())),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
