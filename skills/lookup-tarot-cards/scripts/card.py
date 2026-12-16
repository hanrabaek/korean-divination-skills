"""Lookup RWS titles or signed internal IDs, without drawing."""
import json
import sys
from pathlib import Path

CARDS = json.loads((Path(__file__).resolve().parents[1]/'references/cards.json').read_text(encoding='utf-8'))

def lookup(key):
    key = str(key).strip()
    if key.lstrip('+-').isdigit():
        number = int(key)
        if 1 <= abs(number) <= 78:
            return dict(CARDS[abs(number)-1], direction='역' if number < 0 else '정')
    for c in CARDS:
        if any(''.join(key.lower().split()) == ''.join(c[k].lower().split()) for k in ('ko','en')):
            return dict(c, direction='미지정')
    raise ValueError('카드명 또는 추첨 ID 확인 필요 '+key)

if __name__ == '__main__':
    if len(sys.argv)<2:
        sys.exit('카드명 또는 부호 있는 ID를 입력하세요.')
    try:
        print(json.dumps([lookup(k) for k in sys.argv[1:]],ensure_ascii=False))
    except ValueError as error:
        sys.exit(str(error))
