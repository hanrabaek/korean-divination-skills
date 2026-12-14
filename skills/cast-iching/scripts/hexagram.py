"""Six coin totals are entered bottom first. Bits use line 1 as least significant."""
import argparse
import json
import secrets

# Rows are upper trigrams, columns lower. Indexed by bottom-up binary value.
TRIGRAM="坤震坎兌艮離巽乾"
KING_WEN=(
    (2,24,7,19,15,36,46,11),
    (16,51,40,54,62,55,32,34),
    (8,3,29,60,39,63,48,5),
    (45,17,47,58,31,49,28,43),
    (23,27,4,41,52,22,18,26),
    (35,21,64,38,56,30,50,14),
    (20,42,59,61,53,37,57,9),
    (12,25,6,10,33,13,44,1))
NAMES=("乾 坤 屯 蒙 需 訟 師 比 小畜 履 泰 否 同人 大有 謙 豫 隨 蠱 臨 觀 "
       "噬嗑 賁 剝 復 無妄 大畜 頤 大過 坎 離 咸 恆 遯 大壯 晉 明夷 家人 睽 蹇 解 "
       "損 益 夬 姤 萃 升 困 井 革 鼎 震 艮 漸 歸妹 豐 旅 巽 兌 渙 節 中孚 小過 既濟 未濟").split()


def identify(bits):
    upper,lower=divmod(bits,8)
    n=KING_WEN[upper][lower]
    return {"번호":n,"이름":NAMES[n-1],"상괘":TRIGRAM[upper],"하괘":TRIGRAM[lower]}


def cast(lines):
    if len(lines)!=6 or any(x not in (6,7,8,9) for x in lines):
        raise ValueError("초효부터 상효까지 6~9 사이 값 여섯 개가 필요합니다.")
    base=sum((x%2)<<i for i,x in enumerate(lines))
    moved=[i+1 for i,x in enumerate(lines) if x in (6,9)]
    changed=base ^ sum(1<<(i-1) for i in moved)
    return {"아래부터":lines,"본괘":identify(base),"동효":moved,"지괘":identify(changed) if moved else None}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lines",type=int,nargs="*")
    p.add_argument("--draw",action="store_true")
    a=p.parse_args()
    if a.draw and a.lines:
        p.error("추첨과 사용자 기록을 함께 쓸 수 없습니다.")
    lines=[6+sum(secrets.randbits(1) for _ in range(3)) for _ in range(6)] if a.draw else a.lines
    try:
        print(json.dumps(cast(lines),ensure_ascii=False))
    except ValueError as e:
        p.error(str(e))
