# 점술의 계산과 해석

**분야별 스킬 25개 · 통합점술 1개 · Python 도구 18개**

같은 동전 여섯 줄에서 주역과 육효는 무엇을 다르게 읽을까? 출생 시각을 모르면 만세력의 어느 부분까지 알 수 있을까? 한국어로 질문을 받아 계산 근거와 전통적 풀이, 아직 모르는 조건을 구별하는 스킬 모음이다.

[통합점술](skills/combine-divination/SKILL.md) · [실제 출력 예시](examples/walkthrough.md) · [검사 항목](tests/test_suite.py) · [참고 자료와 범위](SOURCES.md)

## 바로 실행하기

Python 3.10 이상과 IANA 시간대 자료가 있는 환경에서 저장소 최상위 폴더로 이동한다. 기본 실행에는 계정, API 키, 개인 정보, 별도 온라인 서비스가 필요 없다.

~~~sh
python3 demo.py
python3 -m unittest discover -s tests -v
~~~

| 시연 | 실행 명령 | 눈여겨볼 부분 |
|---|---|---|
| 입춘과 생시 | `python3 demo.py calendar` | 절입 부근에서 후보가 두 개 남는 이유 |
| 두 공방의 공동 전시 | `python3 demo.py exhibition` | 하나의 동전 기록을 주역과 육효로 읽고 타로 배열과 비교 |
| 각도의 경계 | `python3 demo.py boundary` | 황경 0도 순환과 낙샤트라 경계에서 달라지는 값 |

시간대 데이터가 없는 운영체제에서는 시스템의 IANA 시간대 자료 또는 Python의 `tzdata` 패키지가 필요하다. 카드 및 괘 시연은 고정 기록을 다시 읽으므로 실행할 때마다 같은 결과가 나온다.

## 스킬로 사용하는 방법

1. 아래 목록에서 원하는 분야를 고른다. 개별 폴더 안의 `SKILL.md`, `references`, `agents`, 그리고 있는 경우 `scripts`를 함께 유지한다.
2. 로컬 스킬을 지원하는 환경에서는 선택한 폴더를 통째로 등록한다. 통합판으로 계산까지 하려면 사용할 분야의 폴더도 함께 등록한다. 동명 폴더가 이미 있다면 내용을 비교하고 보존한다.
3. “통합점술로 다음 달 흐름을 봐 줘”처럼 말하거나 `$combine-divination`을 명시한다. 이미 뽑은 카드나 동전 기록이 있으면 함께 적는다. 단독 사용도 가능하다.

> **한 번의 기록은 한 번의 근거로 센다.** 주역과 육효를 같은 동전으로 읽었다면 해석 두 개가 같은 출처에서 나왔다고 밝힌다. 생시가 없을 때 정오로 채우지 않으며, 실제 추첨과 설명용 기록을 구별한다.

## 분야별 사용 안내

### 사주와 동양 명술

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [만세력과 사주 산출](skills/calculate-saju/SKILL.md) | 절입과 시각 경계를 검토해 사주의 네 기둥을 산출한다 | 양력 날짜로 만세력을 뽑고 시간 경계에 따른 차이를 보여 줘. |
| [사주명리 원국 풀이](skills/read-myeongri/SKILL.md) | 월령과 지장간부터 십신·격국·용신 후보까지 근거를 따진다 | 이 원국의 강약과 용신을 두 관점에서 검토해 줘. |
| [대운과 세운](skills/trace-daewoon/SKILL.md) | 순역과 기운 시점을 계산하고 대운·세운·월운·일진을 겹쳐 읽는다 | 두 대운의 전환 구간에서 세운 해석이 어떻게 바뀌는지 봐 줘. |
| [자미두수](skills/map-ziwei/SKILL.md) | 음력 자료로 명궁·신궁과 열네 주성을 놓고 삼방사정을 읽는다 | 이 명반에서 관록궁과 재백궁이 어떻게 이어지는지 봐 줘. |

### 천체와 수

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [서양 점성술](skills/read-western-astrology/SKILL.md) | 출생 차트와 트랜짓의 각도·오브·하우스 근거를 검토한다 | 출생 차트와 트랜짓 사이에서 오브가 좁은 각부터 짚어 줘. |
| [인도 점성술](skills/read-jyotish/SKILL.md) | 항성황도 달의 위치로 낙샤트라와 비므쇼타리 다샤를 계산한다 | 달의 항성황경으로 첫 다샤 잔여 기간과 소운을 계산해 줘. |
| [수비학](skills/calculate-numerology/SKILL.md) | 생명경로수와 개인 연·월·일수를 계산하고 환원 방식을 비교한다 | 달력연도 기준으로 개인 연수와 월수를 계산해 줘. |

### 괘와 카드

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [주역점](skills/cast-iching/SKILL.md) | 동전 여섯 번의 기록을 본괘와 지괘로 바꾸고 효사를 해석한다 | 아래에서 위로 얻은 여섯 값을 바탕으로 본괘와 변효를 풀이해 줘. |
| [육효점](skills/read-liuyao/SKILL.md) | 팔궁과 납지를 배치하고 세응·육친·동효를 따라 용신을 살핀다 | 육효 기록에서 세응과 육친을 구하고 용신을 골라 줘. |
| [타로](skills/draw-tarot/SKILL.md) | 중복 없이 카드를 뽑고 배열 위치와 그림을 근거로 해석한다 | 두 선택지의 이득과 부담을 다섯 장으로 비교해 줘. |
| [오라클 카드](skills/draw-oracle/SKILL.md) | 사용자가 정한 덱이나 독자적인 상징 카드로 질문을 구체화한다 | 오라클 카드 두 장으로 내가 놓친 점과 확인할 행동을 짚어 줘. |

### 관찰과 민속

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [관상과 인상](skills/read-face-traditions/SKILL.md) | 얼굴에서 관찰되는 요소와 전통 관상 용어의 의미를 구분한다 | 이 초상에서 삼정과 오관이 무엇을 가리키는지 짚어 줘. |
| [수상과 손금](skills/read-palm-traditions/SKILL.md) | 손바닥 주름을 식별하고 좌우 차이와 전통 해석을 구별한다 | 손금 사진에서 확인할 수 있는 선과 가려진 부분을 나눠 줘. |
| [해몽과 꿈풀이](skills/interpret-dreams/SKILL.md) | 꿈속 사건과 감정을 복원하고 민속 풀이와 개인의 연상을 비교한다 | 반복되는 꿈에서 달라진 행동을 중심으로 두 해석을 비교해 줘. |
| [풍수와 양택](skills/read-fengshui/SKILL.md) | 방위와 동선을 검토하고 공간별로 되돌릴 수 있는 배치를 제안한다 | 방위가 없는 평면도로 책상 위치 두 곳을 비교해 줘. |
| [민속점과 점복](skills/interpret-folk-divination/SKILL.md) | 한국의 점법을 구별하고 전해 들은 점괘와 신점의 맥락을 읽는다 | 두 사람이 다르게 전한 점괘를 말의 출처에 따라 구분해 줘. |

### 연간 비결과 생활 상담

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [토정비결](skills/read-tojeong/SKILL.md) | 판본과 수표를 확인해 상중하괘를 산출하고 월별 비결을 읽는다 | 주어진 수표로 괘 번호를 검산하고 연간 총운과 월별 풀이를 나눠 줘. |
| [택일과 길일](skills/compare-auspicious-dates/SKILL.md) | 후보일의 현실 조건과 음력·손 없는 날·간지 기준을 구분해 비교한다 | 이사 후보일의 손 없는 날 여부와 비용 차이를 비교해 줘. |
| [궁합과 인연](skills/read-compatibility/SKILL.md) | 생시가 빠진 경우까지 고려해 두 사람의 궁합과 관계 선택을 살핀다 | 한쪽 생시를 모르는 두 사람의 궁합을 확인할 수 있는 범위에서 봐 줘. |
| [기간별 운세](skills/plan-fortune/SKILL.md) | 오늘부터 장기 흐름까지 기회와 부담을 나눠 보고 시기별로 비교한다 | 다음 분기 운세를 월별 기회와 부담, 주목할 날로 정리해 줘. |

### 통합

| 스킬 | 하는 일 | 예시 요청 |
|---|---|---|
| [통합점술](skills/combine-divination/SKILL.md) | 질문에 맞는 여러 점법을 선택하고 공통점·차이·미확인 항목을 종합한다 | 통합점술로 다음 달 흐름을 보고 서로 다른 해석까지 알려 줘. |

## 같은 카드로 다른 질문 읽기

[타로 통합](skills/draw-tarot/SKILL.md) · [78장 사전](skills/lookup-tarot-cards/SKILL.md) · [배치](skills/map-tarot-spreads/SKILL.md) · [조합](skills/connect-tarot-cards/SKILL.md) · [질문별 풀이](skills/guide-tarot-questions/SKILL.md)

~~~sh
python3 skills/draw-tarot/scripts/reading.py time --replay 42 17 18
python3 skills/draw-tarot/scripts/reading.py bond --replay 42 17 18
python3 skills/map-tarot-spreads/scripts/layout.py list
python3 skills/draw-tarot/scripts/reading.py 72 --reverse
python3 -m unittest discover -s tests -p 'test_tarot.py' -v
~~~

컵 6·탑·별을 시간순으로 읽으면 별은 회복 전망에 놓인다. 관계 배열에서는 컵 6과 별을 먼저 비교한 다음 탑을 읽는다. 이때 별은 상대가 보인 표현을 살피는 자리여서 재회가 성사된다고 해석할 근거가 되지 않는다.

프로그램은 카드와 해석 단서, 배치 및 읽기 순서를 JSON으로 출력한다. 실제 풀이에는 질문과 자리의 맥락이 필요하다. 통합 프로그램은 사전과 배치 폴더가 필요하다. 27개 이름이 있는 배열 중 웨이트의 두 방식은 III.7과 III.8을 참고했다. [배열 안내](skills/map-tarot-spreads/references/guide.md)에서 출처와 변형을 구분한다. 정수로 지정하는 1~78장 배열은 모두 자체 설계다. 72장은 열두 달에 각 여섯 자리, 78장은 여기에 결산 여섯 자리를 더한다. 황금새벽회 계열의 카운팅에는 별도의 [전 덱 판독](skills/open-tarot-key/SKILL.md)을 사용한다.

### 전통 배열과 질문별 판독

[고급 판독 안내](skills/draw-tarot/references/advanced.md)에서 기존 카드를 유지하는 방법과 원전별 차이를 확인할 수 있다. 다음 도구는 29개 질문 유형, RWS·마르세유·토트의 판본별 단서, 원소 비교와 누적 보조 카드 처리를 지원한다.

~~~sh
python3 skills/draw-tarot/scripts/advanced.py read --topic 결혼 --layout bond --replay 42 17 18
python3 skills/draw-tarot/scripts/advanced.py read --topic 연간 --layout 72
python3 skills/draw-tarot/scripts/advanced.py waite77 --sign 2
python3 skills/draw-tarot/scripts/advanced.py papus7 --suit 컵
python3 skills/draw-tarot/scripts/advanced.py papus19 --sign 2
python3 skills/draw-tarot/scripts/advanced.py etteilla3
python3 skills/draw-tarot/scripts/advanced.py test
~~~

웨이트의 후속 35장은 첫 42장과 지시 카드를 제외한다. 에테이야의 네 차례 배열은 파퓌스가 소개한 절차를 사용한다. 세 번째 배열은 원문에 명시된 짝만 복원했다. 메이저만 쓰는 major22는 창작 배열이다.

### 지시 카드로 전 덱 읽기

~~~sh
python3 skills/open-tarot-key/scripts/key.py --sign 2 --face right
python3 skills/open-tarot-key/scripts/key.py --test
~~~

첫 명령은 마법사를 기준으로 다섯 번 배열한다. 네 번째 배열은 중앙 한 장과 둘레 36장으로 구성한다. [판독법과 출처](skills/open-tarot-key/references/guide.md)에서 사전 후보 지정, 중단 및 재현 방법을 확인할 수 있다. 두 번째 명령은 78장 각각을 양방향으로 검사한다.

## 검증 범위

- 공개 역서의 일진과 2024년 열두 절의 경계, 일광절약시간으로 사라지거나 반복되는 현지 시각을 대조한다.
- 여섯 효의 합계 4,096개 조합, 육효 64개 본괘, 자미두수 5,760개 입력 조합, 비므쇼타리 108개 파다 경계, 토정비결 144개 번호 조합을 검사한다.
- 무작위 카드 추첨의 중복과 기록 복원, 잘못된 날짜 및 입력 처리, 스킬 이름과 통합판 연결을 검사한다.

검사는 산식과 분류 규칙의 일관성을 다룬다. 상징 풀이의 예측력을 검증하지 않는다. 절입 근사치는 경계에서 공표 시각과 대조한다. 천체 위치, 음양력 변환, 판본별 수표 등 외부 근거가 필요한 부분은 [적용 범위](SOURCES.md)에 정리했다.

## 개인정보와 해석 원칙

예시는 공개된 달력 자료, 고전의 계산 예, 가상 수치와 상황으로 구성했다. 포함된 Python 도구는 네트워크로 값을 전송하거나 상담 기록을 파일에 쓰지 않는다. 실제 값을 명령행에 입력하면 셸 기록에 남을 수 있으므로 민감한 정보는 넣지 않는다. 얼굴과 손은 보이는 특징과 전통 용어까지만 다룬다. 중요한 결정은 당사자 의사와 검증 가능한 사실을 바탕으로 내린다.
