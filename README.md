![abcdJus · Software developer](assets/profile.svg)

**한국어** · [English](README.en.md)

# 학생과 팀을 위한 일정 도구를 만듭니다

회의가 하루 밀리면 어떤 업무의 마감일을 옮겨야 할까요? 원하는 강좌가 이번 학기에 열리지 않으면 다음 학기 계획은 어떻게 달라질까요? 저는 이런 질문을 화면에서 직접 확인할 수 있는 웹앱을 만듭니다.

## 대표 작업

### [UTKOS · 동아리 일정과 업무 관리](https://github.com/abcdJus/utkos-showcase)

팀원이 투표로 회의 시간을 정하고 담당 업무를 연결합니다. 회의가 이동해도 직접 정한 마감일과 완료 기록은 유지됩니다. 자정에 끝나는 일정이 다음 날까지 표시되지 않도록 달력과 기한 계산에 같은 기준을 적용했습니다.

[가상 팀의 일정 변경 사례](https://github.com/abcdJus/utkos-showcase#readme) · [날짜 처리 설계](https://github.com/abcdJus/utkos-showcase/blob/main/docs/calendar.md) · Next.js, TypeScript, PostgreSQL

### UTPlanner · 여러 학기에 걸친 수강 계획

학생이 이미 이수한 과목을 고정하고, 선수과목과 동시 수강 조건, 개설 학기, 학점 한도를 반영해 남은 과목의 배치를 탐색합니다. 확실히 판정할 수 없는 수강 조건은 학생이 다시 확인하도록 표시합니다.

예를 들어 가을에만 열리는 과목을 한 학기 미루면 졸업 계획에는 1년 차이가 날 수도 있습니다. 이처럼 한 번의 변경이 이후 학기에 미치는 영향을 검토할 수 있게 했습니다.

검증한 범위는 선수 조건, 계획 생성과 탐색, 학기별·연간 배치입니다. 관련 테스트 5개 파일에서 132개 검사를 통과했습니다. · React, TypeScript, Vitest

### [UTable · 한 학기의 시간표 만들기](https://github.com/abcdJus/UTable)

팀 프로젝트 **Timetable-Generator**에서 출발해 학기별 시간표를 만들고 학교별로 저장하는 UTable로 발전시켰습니다. 브라우저에서 강의와 튜토리얼 분반을 하나씩 고르며 시간이 겹치는 조합을 일찍 제외합니다.

월요일 10시에 강의가 끝난다면 9시 30분 튜토리얼은 제외하고 10시 튜토리얼은 남깁니다. 가능한 시간표가 여러 개라면 공강이 짧은 순서나 등교일이 적은 순서로 비교할 수 있습니다.

[분반 선택 예시](https://github.com/abcdJus/UTable#readme) · [시간표 생성 테스트](https://github.com/abcdJus/UTable/blob/main/tests/scheduler.test.cjs) · JavaScript, Flask, PostgreSQL

## 다른 프로젝트

| 프로젝트 | 구현한 내용 |
| --- | --- |
| [CampusTalk](https://github.com/abcdJus/campusUT) | 정적 커뮤니티를 Next.js와 Express로 재구성했습니다. 게시물·과목·거래 목록의 형식을 공통 TypeScript 타입으로 관리합니다. |
| TimeTodo | 할 일, 반복 루틴, 집중 타이머를 한 화면에서 관리합니다. 브라우저 데모와 Supabase 계정 모드를 분리했습니다. |

UTKOS는 설계 사례와 가상 데이터 데모를 공개합니다. 실제 팀 기록과 운영 코드는 비공개로 관리합니다.
