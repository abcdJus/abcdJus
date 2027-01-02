![Minseup Kim · 소프트웨어 개발자 · abcdJus](assets/profile.svg)

**한국어** · [English](README.en.md) · [포트폴리오](https://minseupkimportfolio.netlify.app/)

# 학생과 팀을 위한 일정 도구를 만듭니다

회의를 하루 미루면 어떤 업무의 마감일이 바뀔까요? 선수과목을 여름에 들으면 겨울 수강 계획은 어떻게 될까요? 저는 한 가지 선택이 다른 일정에 미치는 영향을 직접 비교할 수 있는 웹앱을 만듭니다.

## 바로 체험하기

세 데모는 가상 데이터로 동작합니다. 로그인 없이 사용하고 새로고침하면 처음 상태로 돌아갑니다.

| 프로젝트 | 해볼 일 |
| --- | --- |
| [UTKOS](https://github.com/abcdJus/utkos-showcase) | [회의를 하루 옮겨서 업무 세 건의 마감일 비교하기](https://minseupkimportfolio.netlify.app/demos/utkos/) |
| [UTPlanner](https://github.com/abcdJus/utplanner-showcase) | [네 과목을 배치하고 학점 한도를 지키는 계획 찾기](https://minseupkimportfolio.netlify.app/demos/utplanner/) |
| [TimeTodo](https://github.com/abcdJus/timetodo-showcase) | [금요일을 건너뛴 뒤 토요일의 연속 기록 확인하기](https://minseupkimportfolio.netlify.app/demos/timetodo/) |

## 구현 이야기

### UTKOS · 회의와 업무 마감

회의 날짜를 따라가는 마감일만 새 일정에 맞춥니다. 담당자가 직접 정한 기한과 이미 마친 업무는 그대로 둡니다. 자정에 끝나는 일정이 다음 날까지 표시되지 않도록 달력과 마감일 계산에 같은 날짜 기준을 적용했습니다.

[날짜 처리 설계](https://github.com/abcdJus/utkos-showcase/blob/main/docs/calendar.md) · Next.js, TypeScript, PostgreSQL

### UTPlanner · 여러 학기에 걸친 수강 계획

이수한 과목을 고정하고 선수과목, 동시 수강, 개설 학기와 학점 한도를 함께 확인합니다. 자동으로 판정하기 어려운 조건은 학생이 따로 검토할 수 있게 표시했습니다.

[수강 계획의 제약 조건](https://github.com/abcdJus/utplanner-showcase#readme) · React, TypeScript, Vitest

### UTable · 한 학기의 시간표

팀 프로젝트 **Timetable-Generator**를 발전시켜 학교별로 과목을 저장하고 시간표를 비교할 수 있게 했습니다. 분반을 하나씩 고르면서 겹치는 조합은 바로 제외합니다. 10시에 강의가 끝나면 9시 30분 튜토리얼은 제외하고 10시 튜토리얼은 남깁니다.

[UTable 열기](https://utable.netlify.app/) · [소스](https://github.com/abcdJus/UTable) · [시간표 생성 테스트](https://github.com/abcdJus/UTable/blob/main/tests/scheduler.test.cjs) · JavaScript, Flask, PostgreSQL

### CampusTalk · 강좌 목록과 주간 시간표

[초기 정적 버전](https://github.com/abcdJus/campusTalk)을 Next.js와 Express로 다시 만들었습니다. 강좌 목록과 시간표가 같은 데이터를 읽어 한 과목의 여러 수업을 요일별로 표시합니다.

[예시 화면](https://campusut.netlify.app/) · [campusUT 소스](https://github.com/abcdJus/campusUT) · Next.js, Express, TypeScript

### TimeTodo · 집중 시간과 반복 루틴

월·수·금에만 연습한다면 화요일에 쉬어도 연속 기록이 이어집니다. 타이머의 경과 시간과 루틴 완료 여부를 따로 관리해 짧은 연습도 기록할 수 있습니다.

[시간과 날짜 처리 설계](https://github.com/abcdJus/timetodo-showcase/blob/main/docs/decisions.md) · React, TypeScript, Supabase
