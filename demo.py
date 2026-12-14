"""Run worked examples without requesting birth details or connecting to a service."""
import argparse
from datetime import datetime as dt
from pathlib import Path
from runpy import run_path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent / "skills"


def tool(skill, file, function):
    return run_path(str(HERE / skill / "scripts" / (file + ".py")))[function]


def calendar():
    chart = tool("calculate-saju", "pillars", "chart")
    read = tool("read-myeongri", "relations", "read")
    cycles = tool("trace-daewoon", "cycles", "cycles")
    zone = ZoneInfo("Asia/Seoul")
    spring = dt(2024, 2, 4, 17, 27)
    reference = dt(2024, 2, 10, 12)
    print("01   입춘을 지나는 달력")
    print("한국표준시          연주·월주 후보          판정")
    for t in (dt(2024,2,4,10), spring, dt(2024,2,4,23)):
        result = chart(t, zone)
        choices = " / ".join(" ".join(pair) for pair in result["연월_근사후보"])
        status = "공표 시각 대조" if result["절입대조필요"] else "근사값"
        print(t.strftime("%m-%d %H:%M"),"     ",choices,"    ",status)
    value = chart(reference,zone)
    pillars = value["연월_근사후보"][0] + [value["일"],value["시"]]
    print("2월 10일 정오    ", " ".join(pillars))
    for place,(stem,role,branch,hidden) in read(pillars)["위치"].items():
        print("  ",place+"주",stem+branch,role,"· 지장간",", ".join(k+" "+v for k,v in hidden.items()))
    row = cycles(pillars[1],"reverse",reference.replace(tzinfo=zone),spring.replace(tzinfo=zone))[0]
    print(f"역행 예시에서 첫 대운은 {row['대운']}, 시작은 출생 후 약 {row['시작_경과년']:.4f}년입니다.")
    print("절입은 한국천문연구원의 2024년 월력요항을 대조했습니다.")


def exhibition():
    cast = tool("cast-iching","hexagram","cast")
    layout = tool("read-liuyao","liuyao","layout")
    deal = tool("draw-tarot","tarot","spread")
    values = [6,8,8,8,8,8]
    cards = [2,-17,78]
    print("02   두 공방의 공동 전시")
    print("공간은 정했지만 한 팀이 빠질 때 보증금을 어떻게 나눌지 합의하지 못했습니다.")
    print("입력한 고정 기록  ",values,cards)
    hexagram = cast(values)
    for kind in ("본괘","지괘"):
        item=hexagram[kind]
        print(f"{kind}  {item['번호']} {item['이름']}   상괘 {item['상괘']} · 하괘 {item['하괘']}")
    print("동효 ",hexagram["동효"])
    reading = layout(values)
    print("같은 기록의 육효  ",reading["궁"],"궁",reading["궁오행"])
    for row in reversed(reading["아래부터"]):
        print("  ",row["효"],"효",row["세응"] or "  "," ".join(row["본"]),
              "→ "+" ".join(row["동변"]) if row["동변"] else "")
    print("점친 시각이 없으므로 순공과 월파는 보류합니다.")
    for label,(_,card,orientation) in zip(("준비","장애","다음 행동"),deal(replay=cards)):
        print("  ",label,"·",card,orientation+"방향")
    print("두 팀이 같은 취소 사례로 반환액을 따로 계산해 보세요. 두 답이 다르면 조건을 먼저 맞출 때입니다.")


def boundary():
    angles = tool("read-western-astrology","aspects","angles")
    dasha = tool("read-jyotish","dasha","dasha")
    print("03   서로 다른 황경의 경계")
    result = angles({"A":359,"B":1})[0]
    print("열대황경 359°와 1° 사이의 짧은 각도는",result["거리"],"도입니다.")
    for lon in ("13.33","40/3","20"):
        value=dasha(lon)
        lord,_,end,_=value["경과년_대운과소운"][0]
        print("항성황경",lon,"도 ·",value["낙샤트라"],value["파다"],"파다 ·",lord,"잔여",end,"년")
    print("서로 다른 입력으로 계산한 예입니다. 한 사람의 두 차트로 합치지 않습니다.")


if __name__=="__main__":
    demos={"calendar":calendar,"exhibition":exhibition,"boundary":boundary}
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case",nargs="?",choices=["all",*demos],default="all")
    case=parser.parse_args().case
    for key, fn in demos.items():
        if case in ("all",key):
            fn()
            print()
