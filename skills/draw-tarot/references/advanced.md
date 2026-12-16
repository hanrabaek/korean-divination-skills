# 고급 판독 실무

## 질문을 자리로 바꾸기

이 폴더를 기준으로 Python 3.10 이상의 환경에서 실행한다. 읽기와 웨이트의 새 추첨에는 lookup-tarot-cards와 map-tarot-spreads가 필요하다. 명령의 ID는 인쇄된 번호와 다르다. 1은 바보, 9는 힘, 12는 정의다. 슈트 순은 완드·컵·소드·펜타클이고 각각 에이스부터 왕까지다. 음수는 역방향이다. 사진에서 방향이 분명하지 않으면 방향을 먼저 확인하거나 두 가설만 제시한다.

~~~sh
python3 scripts/advanced.py read --topic 재회 --layout bond --replay 42 17 18
python3 scripts/advanced.py read --topic 결혼 --layout bond --replay 42 17 18
python3 scripts/advanced.py read --topic 연간 --layout 72 --reverse
python3 scripts/advanced.py read --topic 사업 --layout block --deck Marseille --replay 24 38 52
python3 scripts/advanced.py read --topic 연애 --deck Thoth --layout time --replay 30 44 58 --dignity
python3 scripts/advanced.py read --topic 종합 --layout waite --sign 2 --face left
python3 scripts/advanced.py follow --file record.json --at 2 --count 1
python3 scripts/advanced.py follow --file record.json --at 2 --replay -37
~~~

read의 --topic은 29개 주제에서 기본 배치와 확인 기준을 고른다. --layout을 지정하면 그 위치를 유지한다. 월간은 네 구간, 연간은 기본 13장이다. 연간의 72장은 매월 초점·자원·장애·행동·반례·점검, 78장은 결산 여섯 자리를 더한다. 정수 배열은 창작이다. 출력의 read_order를 따른다. links는 비교할 자리 번호, repeated는 같은 숫자나 계급이 있는 자리다. 선택지끼리는 손익을 비교하고 시간 흐름으로 읽지 않는다. 소수 카드에서 빠진 슈트와 전 덱 총량에 의미를 부여하지 않는다.

재회와 결혼에 같은 컵 6·탑·별을 놓아 보자. 재회에서는 예전 관계에서 좋았던 일과 현재 상대가 보인 태도를 나누고 둘 사이에서 무엇이 깨졌는지 묻는다. 결혼에서는 각자 떠올리는 가정의 모습과 앞으로 살고 싶은 방식 사이에서 기존의 약속을 고쳐야 할 부분을 확인한다. 두 해석 모두 상대가 실제로 한 말이 없다면 상대의 동의를 추정할 수 없다.

기존 결과 JSON을 follow에 넘긴다. 한 번 더 보충하려면 가장 최근의 결과 전체를 써야 한다. 새 보조 카드는 기본 정방향이다. 이미 뽑은 보조 카드는 --replay로 추가한다. 프로그램은 기록을 자동 저장하지 않는다. 시기 질문은 필요한 조건과 관찰 신호로 좁히고 예아니오는 지지·반례·확인법을 모두 본다. 의료·투자·법률·안전 문제는 전문가에게 물을 항목과 실제 자료만 정리한다.

## 덱 변환과 조합

- RWS는 현대 해석 사전과 그림을 사용한다. 마르세유는 마이너의 수와 문양을 보며 서사 그림을 제거한다. 마르세유와 토트에서 VIII는 정의 계열, XI는 힘 계열이다.
- 토트의 궁정은 이 프로그램에서 시종·기사·여왕·왕 슬롯에 Princess·Prince·Queen·Knight를 배정했다. 동일한 그림이나 의미라는 주장이 아니다. 숫자 카드의 표제는 한국어 풀이이며 메이저의 공통 단서는 실제 판본과 대조한다. 별도 토트 원문 사전으로 취급하지 않는다.
- --dignity는 선택한 연결선에서 같은 원소는 강조, 불·물과 공기·흙은 마찰로 표시한다. 나머지 조합은 협력 가능성으로만 본다. 메이저의 원소는 보류한다. 가운데 양쪽이 충돌하면 두 가설을 남긴다. 역방향과 중복 점수를 매기지 않는다. 사건 확률을 산출하지 않는다.

## 원전별 배열

~~~sh
python3 scripts/advanced.py waite77 --sign 2
python3 scripts/advanced.py papus7 --suit 컵
python3 scripts/advanced.py papus19 --sign 2
python3 scripts/advanced.py etteilla1
python3 scripts/advanced.py etteilla2
python3 scripts/advanced.py etteilla3
python3 scripts/advanced.py etteilla4
python3 scripts/advanced.py major22
python3 scripts/advanced.py test
~~~

모든 전용 배열은 양의 ID로 계산한다. record는 재현용으로 정리한 최종 카드 순서이며 선별 이전 덱의 셔플 이력은 포함하지 않는다. --replay 뒤에 record를 공백으로 구분해 넣는다. 그룹·쌍의 숫자는 1부터 세는 위치다. unused는 판독하지 않는 카드의 ID다.

### 웨이트

[The Pictorial Key to the Tarot III.9](https://theemeraldtablet.com/books/waite-pictorial-key-tarot-1910/part-3-section-9/). 첫 42장을 오른쪽에서 왼쪽으로 읽은 뒤 불명확한 점이 있을 때만 follow35를 펼친다. 이미 42장을 뽑았다면 waite77에 같은 --sign과 --replay 42개를 제공한다. 부호가 있다면 기존 방향을 따로 보존하고 ID 절댓값으로 잔여 카드를 구한다. 77개를 주면 모두 복원한다. 후속 여섯 줄은 위에서부터 왼쪽에서 오른쪽으로 읽는다. 환경 7, 당사자 6, 외부 5, 뜻밖의 변수 4, 위안 2, 보충 11장이다. 마지막 줄은 앞에서 풀리지 않은 자리만 해명한다.

### 파퓌스와 에테이야

[Papus, The Tarot of the Bohemians, XX장 5·6강](https://tianmu.org/good-work-library/aquarian/occult-revival-and-neo-hermeticism/the-tarot-of-the-bohemians-papus-a-p-morton-translation). 디지털 추첨은 섞기와 자르기를 무작위 배열로 대신한다. 에테이야는 파퓌스가 소개한 절차이며 독자적인 에테이야 덱 카드 뜻은 별도다.

- papus7은 일·애정·갈등·재물에 각각 완드·컵·소드·펜타클을 택한다. 마이너 네 장은 왼쪽·아래·오른쪽·위, 메이저 세 장은 안쪽 삼각형이다. 바깥의 진행 단계와 안쪽 시간별 영향을 대조한다.
- papus19는 마이너 12장과 메이저 7장 외에 지시 카드가 중앙에 따로 있다. 지시 카드를 미리 제외한다. 과거와 현재가 4번을, 현재와 전망이 7번을 공유한다. 중복 증거로 세지 않는다.
- 에테이야는 각 회차에 78장을 새로 섞는다. 1회는 세 번 나눌 때마다 가운데 묶음을 남겨 26·17·11장을 우측부터 펼친다. 원문에 남은 카드가 21장이라는 문장이 있으나 도표와 산술에 맞게 24장으로 처리했다. 2회는 17장을 우측부터 읽고 중앙 9번을 남긴 채 양끝을 짝짓는다. 18·78번은 문헌의 보조 위치로만 기록한다.
- 3회는 그림이 빠진 판본의 문장으로 확인되는 33쌍만 계산한다. 과거 1~11과 34~44, 현재 23~33과 45~55, 전망 12~22와 66~56이다. 확인되지 않은 좌표는 지정하지 않는다. 4회는 추가 질문이 있을 때에만 7장을 오른쪽에서 왼쪽으로 읽는다.
- major22는 자체 설계다. 첫 장을 질문자의 전제로 두고 이어지는 세 묶음의 같은 열을 비교한다. 메이저만 뽑았다는 사실로 사건의 중대성을 추정하지 않는다.
