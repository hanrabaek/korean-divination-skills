"""Gregorian civil date and time to sexagenary pillars. No network access."""
import argparse
import json
import math
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
UTC = timezone.utc


def pair(i):
    return STEMS[i % 10] + BRANCHES[i % 12]


def longitude(t):
    # USNO low-precision apparent solar longitude. UTC approximates UT.
    d = (t - datetime(2000, 1, 1, 12, tzinfo=UTC)).total_seconds() / 86400
    g = math.radians(357.529 + 0.98560028 * d)
    return (280.459 + 0.98564736*d + 1.915*math.sin(g) + .020*math.sin(2*g)) % 360


def localize(t, zone, fold=None):
    if t.tzinfo or t.microsecond or not 1901 <= t.year <= 2099:
        raise ValueError("1901~2099년 현지 양력 시각을 초 단위까지 입력하세요. 시간대는 별도 지정합니다.")
    choices = {}
    for f in (0, 1):
        instant = t.replace(tzinfo=zone, fold=f).astimezone(UTC)
        back = instant.astimezone(zone)
        if back.replace(tzinfo=None) == t and back.fold == f:
            choices[f] = instant
    if not choices:
        raise ValueError("시계 변경으로 존재하지 않는 시각")
    if len(choices) > 1 and fold is None:
        raise ValueError("두 번 있는 시각입니다. --fold 0 또는 1로 구분하세요.")
    return choices[fold if len(choices) > 1 else 0]


def chart(t, zone, rollover=0, fold=None):
    utc = localize(t, zone, fold)
    angle = (longitude(utc) - 315) % 360
    k = int(angle // 30)
    # January and February before Lichun belong to the previous pillar year.
    y = t.year - int(t.month <= 2 and k >= 10)
    d = t.date() + timedelta(days=int(rollover == 23 and t.hour == 23))
    n = (d - date(2024, 2, 10)).days + 40
    h = ((t.hour+1)//2) % 12
    def ym(year, month):
        return [pair(year-4), STEMS[(2*((year-4) % 5)+2+month) % 10]+BRANCHES[(2+month) % 12]]
    candidates = [ym(y, k)]
    offset = 1 if angle % 30 > 15 else -1
    if min(angle % 30, 30-angle % 30) <= .08:
        change, index = divmod(k+offset, 12)
        candidates.append(ym(y+change, index))
    return {"연월_근사후보": candidates, "절입대조필요":len(candidates)>1, "일":pair(n),
            "시": STEMS[(2*(n % 5)+h) % 10]+BRANCHES[h], "교일":rollover,
            "태양황경_근사":round(longitude(utc), 4)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("local", help="YYYY-MM-DD 또는 YYYY-MM-DDTHH:MM")
    p.add_argument("zone", help="IANA time zone")
    p.add_argument("--rollover", type=int, choices=[0,23], default=0)
    p.add_argument("--fold", type=int, choices=[0,1])
    a = p.parse_args()
    try:
        z = ZoneInfo(a.zone)
        if len(a.local) == 10:
            day = date.fromisoformat(a.local)
            rows = []
            for hour in range(24):
                for minute in (0,59):
                    for fold in (0,1):
                        try:
                            r = chart(datetime(day.year,day.month,day.day,hour,minute), z, a.rollover,fold)
                        except ValueError:
                            continue
                        rows.append(r)
            if not rows:
                raise ValueError("지원 범위 또는 현지 달력에 없는 날짜입니다.")
            out = {"연월_근사후보":sorted({tuple(v) for r in rows for v in r["연월_근사후보"]}),
                   "일_후보":sorted({r["일"] for r in rows}),"시":None, "교일":a.rollover}
            out["절입대조필요"] = len(out["연월_근사후보"]) > 1
        else:
            if len(a.local) not in (16,19) or a.local[10] not in "T ":
                raise ValueError("현지 시각 입력 형식을 확인하세요.")
            out = chart(datetime.fromisoformat(a.local), z, a.rollover,a.fold)
        print(json.dumps(out, ensure_ascii=False))
    except (ValueError,ZoneInfoNotFoundError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
