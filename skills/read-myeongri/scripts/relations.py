"""Ten gods and branch contacts, without assigning strength or outcomes."""
import argparse
import itertools
import json

S = "甲乙丙丁戊己庚辛壬癸"
B = "子丑寅卯辰巳午未申酉戌亥"
HIDDEN = "癸 己癸辛 甲丙戊 乙 戊乙癸 丙戊庚 丁己 己丁乙 庚壬戊 辛 戊辛丁 壬甲".split()
GODS = "비견 겁재 식신 상관 편재 정재 편관 정관 편인 정인".split()
CONTACTS = {"천간합":"甲己 乙庚 丙辛 丁壬 戊癸","육합":"子丑 寅亥 卯戌 辰酉 巳申 午未",
            "충":"子午 丑未 寅申 卯酉 辰戌 巳亥", "해":"子未 丑午 寅巳 卯辰 申亥 酉戌",
            "파":"子酉 丑辰 寅亥 卯午 巳申 未戌"}


def god(day,other):
    a,b = S.index(day),S.index(other)
    return GODS[((b//2-a//2)%5)*2 + (b-a)%2]


def read(pillars):
    if len(pillars) not in (3,4) or any(len(x)!=2 or x[0] not in S or x[1] not in B or
        S.index(x[0])%2!=B.index(x[1])%2 for x in pillars):
        raise ValueError("음양이 맞는 한자 간지를 연 월 일 [시] 순으로 입력하세요.")
    dm = pillars[2][0]
    names = "연월일시"
    rows, pairs = {}, []
    for i,(stem,branch) in enumerate(pillars):
        rows[names[i]] = [stem,"일간" if i==2 else god(dm,stem),branch,
                          {x:god(dm,x) for x in HIDDEN[B.index(branch)]}]
    for i,j in itertools.combinations(range(len(pillars)),2):
        for label,table in CONTACTS.items():
            k = 0 if label=="천간합" else 1
            combo = pillars[i][k]+pillars[j][k]
            if combo in table.split() or combo[::-1] in table.split():
                pairs.append([names[i]+names[j],label,combo])
    branches = {v[1] for v in pillars}
    triples = [g for g in "申子辰 亥卯未 寅午戌 巳酉丑".split() if set(g)<=branches]
    noble = "丑未 子申 亥酉 亥酉 丑未 子申 丑未 寅午 卯巳 卯巳".split()[S.index(dm)]
    return {"위치":rows,"접점":pairs,"삼합_세글자":triples,"일간_천을귀인_대조":noble,
            "해당지지":sorted(branches.intersection(noble))}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pillars",nargs="+")
    try:
        print(json.dumps(read(p.parse_args().pillars),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
