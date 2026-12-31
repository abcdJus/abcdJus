![abcdJus · Software developer](assets/profile.svg)

[한국어](README.md) · **English**

# I build scheduling tools for students and teams

Which deadlines should move when a meeting slips by a day? What happens to a degree plan when a required course is only offered next fall? I build web apps that help people see the consequences of a change before committing to it.

## Selected work

### [UTKOS · Team calendar and tasks](https://github.com/abcdJus/utkos-showcase/blob/main/README.en.md)

A team votes on a meeting time and links tasks to the confirmed date. When the meeting moves, manual deadlines and completed tasks stay intact. The calendar and task list share a rule for meetings that end at midnight, so neither adds an extra day.

[Rescheduling example](https://github.com/abcdJus/utkos-showcase/blob/main/README.en.md) · [Calendar design notes](https://github.com/abcdJus/utkos-showcase/blob/main/docs/calendar.en.md) · Next.js, TypeScript, PostgreSQL

### [UTPlanner · Multi-term degree planning](https://github.com/abcdJus/utplanner-showcase/blob/main/README.en.md)

The planner keeps completed courses fixed and searches for placements that respect prerequisites, corequisites, availability and credit limits. It flags requirements that need a student's judgment.

Moving a fall-only course by one term can mean waiting an entire year. Students can explore the effect on later terms while keeping completed work in place.

[Compare plans for four fictional courses](https://github.com/abcdJus/utplanner-showcase/blob/main/README.en.md) · 132 passing planner checks · React, TypeScript, Vitest

### [UTable · Building a weekly timetable](https://github.com/abcdJus/UTable/blob/main/README.en.md)

UTable grew out of **Timetable-Generator**, a team project. It builds a separate timetable for each term and saves course lists by school. As the browser selects lectures and tutorials, it discards overlapping options early.

If a Monday lecture ends at 10, a 9:30 tutorial drops out while a 10 o’clock tutorial stays. Students can compare the remaining schedules by gaps between classes or days on campus.

[Worked example](https://github.com/abcdJus/UTable/blob/main/README.en.md) · [Scheduler tests](https://github.com/abcdJus/UTable/blob/main/tests/scheduler.test.cjs) · JavaScript, Flask, PostgreSQL

## Other projects

| Project | Engineering focus |
| --- | --- |
| [CampusTalk](https://github.com/abcdJus/campusUT) | Rebuilding a static community site with Next.js and Express, using shared TypeScript types for posts, courses and listings. |
| [TimeTodo](https://github.com/abcdJus/timetodo-showcase/blob/main/README.en.md) | A Monday, Wednesday and Friday routine keeps its streak on Tuesday. Try skipping Friday and see where the streak stands on Saturday. |

The UTKOS, UTPlanner and TimeTodo demos use fictional data. Download **demo/index.html** from each showcase and open it in your browser.
