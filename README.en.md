![Minseup Kim · Software developer · abcdJus](assets/profile.svg)

[한국어](README.md) · **English** · [Portfolio](https://minseupkimportfolio.netlify.app/)

# I build scheduling tools for students and teams

Which deadlines move when a meeting slips by a day? Can you take a winter class if the lab it requires runs in summer? I build web apps that let people see how one change affects the rest of their plans.

## Try a demo

These examples use fictional data. No sign-in is required. Reload the page to start over.

| Project | Try it |
| --- | --- |
| [UTKOS](https://github.com/abcdJus/utkos-showcase/blob/main/README.en.md) | [Move a meeting and compare three deadlines](https://minseupkimportfolio.netlify.app/demos/utkos/?lang=en) |
| [UTPlanner](https://github.com/abcdJus/utplanner-showcase/blob/main/README.en.md) | [Fit four courses into a plan within the credit limit](https://minseupkimportfolio.netlify.app/demos/utplanner/?lang=en) |
| [TimeTodo](https://github.com/abcdJus/timetodo-showcase/blob/main/README.en.md) | [Skip Friday and check your streak on Saturday](https://minseupkimportfolio.netlify.app/demos/timetodo/?lang=en) |

## Implementation notes

### UTKOS · Meetings and deadlines

When a meeting moves, only deadlines tied to that meeting follow it. Custom deadlines and completed tasks stay in place. The calendar and deadline logic share a date rule so events ending at midnight stay on the correct day.

[Calendar design](https://github.com/abcdJus/utkos-showcase/blob/main/docs/calendar.en.md) · Next.js, TypeScript, PostgreSQL

### UTPlanner · Multi-term course plans

Completed courses stay fixed while the planner checks prerequisites, corequisites, term availability and credit limits. It flags requirements that need a student’s judgment.

[Planning constraints](https://github.com/abcdJus/utplanner-showcase/blob/main/README.en.md) · React, TypeScript, Vitest

### UTable · Weekly schedules

I built on our team project **Timetable-Generator** to support course lists by school and timetable comparisons by term. The scheduler rejects overlaps as it selects sections. A lecture ending at 10 a.m. rules out a 9:30 tutorial and leaves the 10 a.m. option open.

[Open UTable](https://utable.netlify.app/) · [Source](https://github.com/abcdJus/UTable/blob/main/README.en.md) · [Scheduler tests](https://github.com/abcdJus/UTable/blob/main/tests/scheduler.test.cjs) · JavaScript, Flask, PostgreSQL

### CampusTalk · Course lists and weekly meetings

I rebuilt the [original static prototype](https://github.com/abcdJus/campusTalk/blob/main/README.en.md) with Next.js and Express. The course list and timetable read the same data, so a single course can appear on multiple days of the week.

[Sample site](https://campusut.netlify.app/) · [campusUT source](https://github.com/abcdJus/campusUT/blob/main/README.en.md) · Next.js, Express, TypeScript

### TimeTodo · Focus and routines

If you practise on Monday, Wednesday and Friday, taking Tuesday off preserves your streak. The timer and completion record are independent, so even a short practice session can count.

[Time and date handling](https://github.com/abcdJus/timetodo-showcase/blob/main/docs/decisions.en.md) · React, TypeScript, Supabase
