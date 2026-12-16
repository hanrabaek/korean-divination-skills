"""Dependency-free checks of arithmetic, conventions and package boundaries."""
import itertools
import json
import pathlib
import runpy
import subprocess
import sys
import unittest
from datetime import datetime as DT, timedelta
from fractions import Fraction
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def source(folder, module):
    return SKILLS / folder / "scripts" / (module + ".py")


def load(folder, module):
    return runpy.run_path(str(source(folder, module)))


class Calendar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = load("calculate-saju", "pillars")
        cls.kr = ZoneInfo("Asia/Seoul")

    def test_public_almanac_anchor(self):
        result = self.p["chart"](DT(2024, 2, 10, 12), self.kr)
        self.assertEqual(result["연월_근사후보"], [["甲辰", "丙寅"]])
        self.assertEqual((result["일"], result["시"]), ("甲辰", "庚午"))
        self.assertEqual(self.p["chart"](DT(2024, 2, 1), self.kr)["일"], "乙未")

    def test_twelve_jie_2024(self):
        # KASI annual almanac, Korea Standard Time, minute precision.
        terms = [(1,6,5,49),(2,4,17,27),(3,5,11,23),(4,4,16,2),
                 (5,5,9,10),(6,5,13,10),(7,6,23,20),(8,7,9,9),
                 (9,7,12,11),(10,8,4,0),(11,7,7,20),(12,7,0,17)]
        for month, day, hour, minute in terms:
            at = DT(2024, month, day, hour, minute)
            result = self.p["chart"](at, self.kr)
            self.assertTrue(result["절입대조필요"], at)
            before, after = (self.p["chart"](at + timedelta(hours=h), self.kr)
                             ["연월_근사후보"][0] for h in (-6, 6))
            self.assertCountEqual(result["연월_근사후보"], [before, after])
            self.assertEqual(after[1][1], "子丑寅卯辰巳午未申酉戌亥"[month % 12])

    def test_rollover(self):
        t = DT(2024,2,10,23)
        self.assertEqual(self.p["chart"](t,self.kr)["일"],"甲辰")
        self.assertEqual(self.p["chart"](t,self.kr,23)["일"],"乙巳")

    def test_noon_not_imputed(self):
        cmd=[sys.executable,str(source("calculate-saju","pillars")),"2024-02-04","Asia/Seoul"]
        out=json.loads(subprocess.check_output(cmd,encoding="utf8"))
        self.assertIsNone(out["시"])
        self.assertEqual(len(out["연월_근사후보"]),2)

    def test_dst(self):
        us=ZoneInfo("America/New_York")
        with self.assertRaises(ValueError):
            self.p["localize"](DT(2024,3,10,2,30),us)
        t=DT(2024,11,3,1,30)
        with self.assertRaises(ValueError):
            self.p["localize"](t,us)
        self.assertEqual(self.p["localize"](t,us,1)-self.p["localize"](t,us,0),timedelta(hours=1))

    def test_ten_gods(self):
        m=load("read-myeongri","relations")
        for stem in m["S"]:
            self.assertEqual({m["god"](stem,x) for x in m["S"]},set(m["GODS"]))
        self.assertEqual(m["god"]("甲","庚"),"편관")
        self.assertEqual(m["god"]("丙","甲"),"편인")
        with self.assertRaises(ValueError):
            m["read"](["甲丑","丙寅","甲辰"])

    def test_cycles(self):
        cycle=load("trace-daewoon","cycles")["cycles"]
        t=DT.fromisoformat("2024-02-10T12:00+09:00")
        prev=DT.fromisoformat("2024-02-04T17:27+09:00")
        rows=cycle("丙寅","reverse",t,prev)
        self.assertEqual([x["대운"] for x in rows[:2]],["乙丑","甲子"])
        self.assertAlmostEqual(rows[0]["시작_경과년"],1.924306,places=5)
        self.assertEqual(cycle("癸亥","forward",t,t+timedelta(days=3))[0]["대운"],"甲子")
        with self.assertRaises(ValueError):
            cycle("丙寅","forward",t,prev)


class Charts(unittest.TestCase):
    def test_ziwei_traditional_example(self):
        chart=load("map-ziwei","ziwei")["map_stars"]("甲",1,1,"子")
        self.assertEqual([chart["명궁"],chart["신궁"],chart["국"]],["丙寅","寅","화6"])
        self.assertIn("자미",chart["궁"]["질액"]["주성"])
        self.assertEqual(chart["궁"]["질액"]["지지"],"酉")

    def test_ziwei_structural_grid(self):
        z=load("map-ziwei","ziwei")
        for args in itertools.product(z["S"],range(1,13),(1,15,29,30),z["B"]):
            houses=list(z["map_stars"](*args)["궁"].values())
            self.assertEqual(len({h["지지"] for h in houses}),12)
            stars=[x for h in houses for x in h["주성"]]
            self.assertEqual((len(stars),len(set(stars))),(14,14))
            self.assertCountEqual([x for h in houses for x in h["생년사화"].values()],"록권과기")

    def test_angles(self):
        a=load("read-western-astrology","aspects")
        self.assertEqual(a["angles"]({"a":359,"b":1})[0]["거리"],2)
        self.assertEqual(a["angles"]({"a":15},{"b":105},0)[0]["각"],90)
        self.assertEqual(a["angles"]({"a":1,"b":5}),[])
        for token in ("a=nan","b=-1","b=360","c=inf"):
            with self.assertRaises(ValueError):
                a["points"]([token])

    def test_nakshatras_and_subperiods(self):
        d=load("read-jyotish","dasha")
        for i in range(108):
            result=d["dasha"](Fraction(i*10,3))
            self.assertEqual(result["낙샤트라"],d["NAK"][i//4])
            self.assertEqual(result["파다"],i%4+1)
            rows=result["경과년_대운과소운"]
            self.assertEqual(rows[0][1],0)
            self.assertEqual(rows[-1][2],120)
            for _,a,b,subs in rows:
                self.assertEqual(subs[0][1],a)
                self.assertEqual(subs[-1][2],b)
                self.assertEqual([x[2] for x in subs[:-1]],[x[1] for x in subs[1:]])
        self.assertEqual(d["dasha"](20)["경과년_대운과소운"][0][2],10)

    def test_numbers(self):
        n=load("calculate-numerology","numbers_ko")
        self.assertEqual(n["trace"](29,True),[29,11])
        self.assertEqual(n["trace"](29),[29,11,2])
        v=n["numbers"](DT(2000,1,1).date(),DT(2030,5,5).date())
        self.assertEqual([v[k][-1] for k in ("생명수","개인연","개인월","개인일")],[4,7,3,8])


class Draws(unittest.TestCase):
    def test_coin_space(self):
        cast=load("cast-iching","hexagram")["cast"]
        observed=set()
        for values in itertools.product((6,7,8,9), repeat=6):
            v=cast(values)
            observed.add(v["본괘"]["번호"])
            alt=cast([15-x if x in (6,9) else x for x in values])
            self.assertEqual(v["지괘"] or v["본괘"],alt["본괘"])
            self.assertEqual(v["동효"],[i+1 for i,x in enumerate(values) if x in (6,9)])
        self.assertEqual(observed,set(range(1,65)))
        for face,expected in [(6,24),(9,44)]:
            result=cast([face]+[8 if face==6 else 7]*5)
            self.assertEqual(result["지괘"]["번호"],expected)

    def test_liuyao_palaces(self):
        liu=load("read-liuyao","liuyao")
        found=set()
        for values in itertools.product((7,8),repeat=6):
            v=liu["layout"](values)
            found.add((v["궁"],v["단계"]))
            rows=v["아래부터"]
            locations=[r["효"] for r in rows if r["세응"]]
            self.assertEqual(len(locations),2)
            self.assertEqual(locations[1]-locations[0],3)
        self.assertEqual(len(found),64)
        v=liu["layout"]([9,7,7,7,7,7],"甲子","午")
        self.assertTrue(v["아래부터"][0]["월파"])
        self.assertEqual(v["공망"],["戌","亥"])
        self.assertEqual(v["아래부터"][0]["동변"],["辛丑","토","부모"])

    def test_tarot_replay(self):
        tarot=load("draw-tarot","tarot")["spread"]
        all_cards=tarot(78,True)
        self.assertEqual(len(set(r[1] for r in all_cards)),78)
        self.assertEqual(tarot(replay=[r[0] for r in all_cards]),all_cards)
        self.assertEqual(tarot(replay=[-17]),[[-17,"탑","역"]])
        with self.assertRaises(ValueError):
            tarot(replay=[1,-1])

    def test_oracle(self):
        draw=load("draw-oracle","oracle")["draw"]
        self.assertEqual(len(set(x[1] for x in draw(24))),24)
        self.assertIsNone(draw(1,1)[0][1])
        with self.assertRaises(ValueError):
            draw(25)

    def test_tojeong(self):
        idx=load("read-tojeong","index_863")["index"]
        self.assertEqual(idx(24,16,30,12,9,6)["괘번호"],"863")
        keys={idx(24,y,30,m,9,d)["괘번호"] for y,m,d in itertools.product(range(8),range(6),range(3))}
        self.assertEqual(len(keys),144)
        with self.assertRaises(ValueError):
            idx(24,16,29,12,30,6)

    def test_lunar_days(self):
        f=load("compare-auspicious-dates","days")["direction"]
        self.assertEqual([n for n in range(1,31) if f(n,30)=="손 없음"],[9,10,19,20,29,30])
        with self.assertRaises(ValueError):
            f(30,29)


class Contents(unittest.TestCase):
    def test_catalog(self):
        skills=sorted(SKILLS.glob("*/SKILL.md"))
        self.assertEqual(len(skills),25)
        routes=(SKILLS/"combine-divination/references/guide.md").read_text(encoding="utf8")
        for main in skills:
            name=main.parent.name
            body=main.read_text(encoding="utf8")
            self.assertIn("name: "+name+"\n",body)
            self.assertNotIn("TODO",body)
            self.assertTrue((main.parent/"references/guide.md").is_file())
            self.assertIn("$"+name,(main.parent/"agents/openai.yaml").read_text(encoding="utf8"))
            if name!="combine-divination":
                self.assertIn("| "+name+" |",routes)


if __name__=="__main__":
    unittest.main()
