"""Generate position plans only. No card draw occurs."""
import json
import math
import sys

plans = {}
def add(name, labels, xy=None, order=None, source='D', lens='순서대로'):
    labels = labels.split()
    n = len(labels)
    xy = xy if xy is not None else [(i,0) for i in range(n)]
    order = order or list(range(1,n+1))
    assert len(xy)==n and sorted(order)==list(range(1,n+1))
    slots = [dict(deal=i,read=order.index(i)+1,x=x,y=y,role=label)
             for i,((x,y),label) in enumerate(zip(xy,labels),1)]
    plans[name]=dict(name=name,source=source,lens=lens,positions=slots)
    return plans[name]

def ring(n):
    return [(round(math.sin(math.tau*i/n),4), round(-math.cos(math.tau*i/n),4)) for i in range(n)]

def grid(n,w):
    return [(i%w,i//w) for i in range(n)]

add('focus','오늘의초점',source='C')
add('pause','멈출습관')
add('pair','상황 대응',source='C')
add('ab','A의조건 B의조건',source='C',lens='같은 기준으로 비교')
add('time','과거 현재 현상유지시전망',source='C')
add('act','상황 행동 예상여파',source='C')
add('block','현황 장애 대응')
add('bond','나 관계 상대의표현',[(-1,1),(0,0),(1,1)],[1,3,2],'C','양쪽의 표현을 비교한 뒤 관계로 종합')
add('test','가설 반례 확인법',[(0,0),(0,1),(1,0)])
add('cross','지지 방해 배경 다음행동',[(-1,0),(1,0),(0,-1),(0,1)],[3,1,2,4])
add('season','봄 여름 가을 겨울',ring(4))
add('choice','공통목표 A이득 A비용 B이득 B비용',[(0,0),(-1,1),(-1,2),(1,1),(1,2)],[1,2,4,3,5],lens='이득끼리, 비용끼리')
add('return','남은감정 이별원인 접촉동의 반복위험 바뀐조건',[(0,0),(-1,1),(1,1),(-1,2),(1,2)],[1,2,4,3,5])
add('love','내기대 관찰한표현 감정가설 의도가설 행동가능성 관계방향',grid(6,2),[1,2,5,3,4,6])
add('marry','상호의향 가족기대 주거 비용분담 돌봄 합의할일',grid(6,3),[1,2,3,4,5,6])
add('horse','과거 현재 숨은영향 장애 환경 조언 전망',[(i,(i-3)**2) for i in range(7)],source='C')
add('week','월 화 수 목 금 토 일')
add('decision','욕구 A장점 A부담 B장점 B부담 맹점 판단기준',[(0,0),(-1,1),(-1,2),(1,1),(1,2),(0,3),(0,4)],[1,7,2,4,3,5,6])
add('work','목표 역량 협력 권한 보상 비용 대안 첫실험',grid(8,4),[1,5,2,6,3,7,4,8])
add('nine','과거생각 현재생각 다음생각 과거감정 핵심감정 다음감정 과거행동 현재행동 다음행동',grid(9,3),[5,2,8,4,6,1,9,3,7],lens='중앙→현재 열→감정 행→두 대각선')
cross=[(0,0),(0,0),(0,-1),(0,1),(-1,0),(1,0),(2,2),(2,1),(2,0),(2,-1)]
for key,labels,coords,src in [
 ('waite','현재 교차 목표 기반 지나가는영향 다가오는영향 태도 환경 기대와두려움 귀결',cross,'A-III.7'),
 ('modern','현재 장애 기반 과거 목표 가까운변화 태도 환경 기대와두려움 귀결',[cross[i] for i in (0,1,3,4,2,5,6,7,8,9)],'C')]:
    p=add(key,labels,coords,source=src)
    p['positions'][1].update(layer=1,angle=90)
months=' '.join(f'{i}월' for i in range(1,13))
add('months',months,ring(12))
add('houses','자기 자원 대화 가정 창작 일상 동반자 공동자원 탐구 사회역할 공동체 내면',ring(12))
add('year','연간주제 '+months,[(0,0)]+ring(12),[1]+[j for i in range(2,8) for j in (i,i+6)],'D','반년 간격의 쌍')
add('romany',' '.join(f'{t}{i+1}' for t in ['과거','현재','전망'] for i in range(7)),grid(21,7),[j for i in range(1,8) for j in (i,i+7,i+14)],lens='7개 주제별 세로 비교')
add('waite42',' '.join(f'{i//7+1}행{i%7+1}번' for i in range(42)),[(6-i%7,i//7) for i in range(42)],source='A-III.8',lens='최종 배치 순번 기준, 전체 조망 후 우측부터 행별 연결')

def layout(key):
    if key in plans:
        return plans[key]
    if not key.isdecimal() or not 1<=int(key)<=78:
        raise ValueError('등록 키 또는 1~78이 필요합니다.')
    n=int(key)
    cols=min(n,6)
    roles='초점 자원 장애 행동 반례 점검'.split()
    labels=' '.join(f'{i//cols+1}부-{roles[i%cols]}' for i in range(n))
    return add(key,labels,grid(n,cols),[j for i in range(1,cols+1) for j in range(i,n+1,cols)],lens='같은 역할끼리 비교 후 각 부를 가로로 종합')

if __name__=='__main__':
    key=sys.argv[1] if len(sys.argv)>1 else 'list'
    try:
        print(json.dumps({k:len(v['positions']) for k,v in plans.items()} if key=='list' else layout(key),ensure_ascii=False))
    except ValueError as e:
        sys.exit(str(e))
