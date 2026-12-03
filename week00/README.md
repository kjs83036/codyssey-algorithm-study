# 0주차 예시

가상 스터디원 5명이 같은 Python 문제를 풀고 제출·리뷰하는 과정을 재현했습니다. 이름과 폴더명은 예시이며, GitHub에 남는 PR 활동은 운영자 계정으로 시연합니다.

## 백준 제출 예습

[1000 A+B](https://acmicpc.net/problem/1000)에서 한 줄에 주어진 두 정수를 읽고 합을 출력하는 Python 프로그램을 작성합니다. 예제 입력으로 실행해 출력이 예제와 일치하는지 확인한 뒤, 백준 제출 화면에서 `Python 3`를 골라 제출합니다. 출력에는 문제에서 요구한 값만 넣습니다.

백준 제출을 연습한 뒤 아래 예시에서 GitHub 풀이 기록과 리뷰 방법을 확인합니다.

## 공통 문제

**리스트에서 짝수 개수 세기**

정수 리스트를 받아 짝수 원소의 개수를 반환합니다. 0과 음수도 들어올 수 있고, 같은 값이 여러 번 나오면 각각 셉니다. 빈 리스트의 결과는 0입니다.

Python 3.9 이상이 준비되어 있다면 저장소 루트에서 기준 예제를 실행합니다.

```text
python week00/example/count-even.py
```

입력 `[1, 2, 3, 4, 6]`의 결과는 `3`입니다. [기준 풀이 기록](example/count-even.md)

## D-2 · 풀이 제출

각자 한 폴더에 풀이 기록과 작성한 Python 파일을 둔 모습입니다. 기록을 읽으면 같은 문제를 푸는 방법과 확인한 입력이 사람마다 어떻게 다른지 볼 수 있습니다.

| 가상 스터디원 | 풀이 기록 | 상태 |
|---|---|---|
| 정가온 | [반복문으로 개수 누적](sample-gaon/count-even.md) | 풀이 완료 |
| 한나래 | [생성식과 `sum`으로 집계](sample-narae/count-even.md) | 풀이 완료 |
| 김도윤 | [짝수 목록을 만든 뒤 길이 계산](sample-doyun/count-even.md) | 풀이 완료 |
| 박서윤 | [홀수를 먼저 건너뛰기](sample-seoyun/count-even.md) | 풀이 완료 |
| 이하늘 | [시도한 조건과 막힌 지점](sample-haneul/count-even.md) | 시도 기록 제출 |

## D-1 · PR에 질문 남기기

먼저 이하늘의 제출 요약을 읽고, 정가온의 질문과 이하늘의 답변을 확인합니다. 리뷰 뒤에는 `[0, -2, -1]`을 검증 표에 추가했습니다. [실제 예시 PR](https://github.com/kjs83036/codyssey-algorithm-study/pull/1) · [코드 줄에 달린 질문과 답변](https://github.com/kjs83036/codyssey-algorithm-study/pull/1/files#discussion_r4754366686)

PR의 **Conversation**에서 제출 요약을 확인하고, **Files changed**에서 질문할 코드 줄 옆의 `+`를 누릅니다. 질문을 입력한 뒤 **Start a review → Submit review → Comment**로 게시합니다. 답변할 때는 해당 질문 아래에 댓글을 답니다. [GitHub 리뷰 안내](https://docs.github.com/en/pull-requests/get-started/reviewing-pull-requests-quickstart)

## 1주차에 적용하기

[풀이 템플릿](../templates/solution.md)을 복사해 자기 GitHub 아이디 폴더에 기록합니다. 공통 2문제와 각자 고른 발표 1문제를 PR 하나로 제출합니다. [1주차 제출 안내](../week01/README.md)
