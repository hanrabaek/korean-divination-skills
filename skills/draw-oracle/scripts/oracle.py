"""Draw from the companion deck or a size-only custom deck, indexed from one."""
import argparse
import secrets
import json

CARDS="열쇠 문턱 우산 우표 실타래 저울 거울 의자 다리 씨앗 빈컵 닻 창문 지도 초인종 모래시계 바늘 매듭 등대 배낭 사다리 밑줄 여백 영수증".split()


def draw(count,size=None):
    n=len(CARDS) if size is None else size
    if not 1<=count<=n<=10000:
        raise ValueError("덱의 크기와 뽑을 장수를 확인하세요.")
    return [[x,CARDS[x-1] if size is None else None] for x in secrets.SystemRandom().sample(range(1,n+1),count)]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("count",type=int)
    p.add_argument("--size",type=int)
    try:
        print(json.dumps(draw(**vars(p.parse_args())),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
