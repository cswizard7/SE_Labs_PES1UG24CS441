# Software Engineering Labs — Shreesh Shashidhar Athreya

| | |
|---|---|
| **Name** | Shreesh Shashidhar Athreya |
| **SRN** | PES1UG24CS441 |
| **Section** | 5H |
| **Course** | UE24CS341A — Software Engineering |
| **Individual project** | Problem Statement #13 — Patient Health Record Consent Management System |

This repository contains my seven individual lab submissions. Labs 1–3 build the individual
project; Labs 4–7 were done in the repositories assigned to me, and their final deliverables are
copied here so every lab can be checked from one place. The assigned repositories keep the full
commit history those labs ask for.

## Lab index

| Lab | Topic | Folder | Assigned repository |
|---|---|---|---|
| [Lab 1](#lab-1--requirements-engineering--uml-use-case-modelling) | Requirements Engineering & UML Use-Case Modelling | [`1_RE`](Individual_Project_13/1_RE) | — |
| [Lab 2](#lab-2--agile-backlog--sprint-simulation-in-jira) | Agile Backlog & Sprint Simulation in Jira | [`3_Project_Creation`](Individual_Project_13/3_Project_Creation) | — |
| [Lab 3](#lab-3--software-architecture) | Software Architecture | [`2_Architecture`](Individual_Project_13/2_Architecture) | — |
| [Lab 4](#lab-4--vibe-coding-minesweeper) | Vibe Coding — Minesweeper | [`6_Software_Testing/Lab-4`](Individual_Project_13/6_Software_Testing/Lab-4) | [cswizard7/13_minesweeper](https://github.com/cswizard7/13_minesweeper) |
| [Lab 5](#lab-5--static-code-analysis) | Static Code Analysis | [`6_Software_Testing/Lab-5`](Individual_Project_13/6_Software_Testing/Lab-5) | [cswizard7/L5_18_supplier_orders](https://github.com/cswizard7/L5_18_supplier_orders) |
| [Lab 6](#lab-6--code--branch-coverage) | Code & Branch Coverage | [`6_Software_Testing/Lab-6`](Individual_Project_13/6_Software_Testing/Lab-6) | [cswizard7/L6_L7_18_atm_withdrawal](https://github.com/cswizard7/L6_L7_18_atm_withdrawal) |
| [Lab 7](#lab-7--fuzz-testing) | Fuzz Testing with Hypothesis | [`6_Software_Testing/Lab-7`](Individual_Project_13/6_Software_Testing/Lab-7) | [cswizard7/L6_L7_18_atm_withdrawal](https://github.com/cswizard7/L6_L7_18_atm_withdrawal) |

**Mini project (team H14):** ResiTrack — [PES-SE-TeamH14/MiniProject_TeamH14_ResiTrack](https://github.com/PES-SE-TeamH14/MiniProject_TeamH14_ResiTrack)

---

## Lab 1 — Requirements Engineering & UML Use-Case Modelling

- [Requirements Table](Individual_Project_13/1_RE/Requirements_Table.docx) — 5 functional (FR-001–FR-005) and 2 non-functional (NFR-001, NFR-002) requirements with priority, acceptance criteria and rationale
- [UML Use-Case Diagram](Individual_Project_13/1_RE/Use_Case_Diagram.pdf) — 2 actors, 7 use cases, «include» and «extend» relationships
- [Use-Case Flow](Individual_Project_13/1_RE/Use_Case_Flow.docx) — UC-01 Grant Consent: preconditions, postconditions, main success scenario and alternate flow
- Home activity: [Alternate-Flow Use-Case Diagram](Individual_Project_13/1_RE/Alternate_Flow_UseCase_Diagram.pdf) and [Exception Flow](Individual_Project_13/1_RE/Exception_Flow.docx)
- Also: [Requirements Traceability Matrix](Individual_Project_13/1_RE/RTM_Table.docx), [Problem Statement #13](Individual_Project_13/1_RE/Problem_Statement_13.pdf)

## Lab 2 — Agile Backlog & Sprint Simulation in Jira

- [Kanban project](Individual_Project_13/3_Project_Creation/Lab2_Kanban.pdf) — board, epics, user stories, story points and priority, tasks and subtasks, active and completed board
- [Scrum project](Individual_Project_13/3_Project_Creation/Lab2_Scrum.pdf) — backlog, story points, Sprint 1 (7 stories, 37 points) and Sprint 2 (3 stories, 16 points) from planning to completion, sprint insight charts
- [Bug Tracker project](Individual_Project_13/3_Project_Creation/Lab2_BugReport.pdf) — 5 bugs reported, tracked and closed
- [Reflection answers](Individual_Project_13/3_Project_Creation/Lab2_Reflection.pdf)

Every screenshot has a one-line description. The burndown-chart screenshot is not included; see Q4 in the reflection.

## Lab 3 — Software Architecture

- [UML Component Diagram](Individual_Project_13/2_Architecture/Component_Diagram_Layered_Architecture_Final.png) ([PDF](Individual_Project_13/2_Architecture/Component_Diagram_Layered_Architecture_Final.pdf)) — layered architecture with provided/required interfaces
- [Architecture Selection Justification](Individual_Project_13/2_Architecture/Architecture_Selection_Justification_Final.pdf) ([Word](Individual_Project_13/2_Architecture/Architecture_Selection_Justification_Final.docx)) — one page

## Lab 4 — Vibe Coding: Minesweeper

- Videos: [before changes](Individual_Project_13/6_Software_Testing/Lab-4/before.mp4), [after changes](Individual_Project_13/6_Software_Testing/Lab-4/after.mp4)
- Updated code: [`main.py`](Individual_Project_13/6_Software_Testing/Lab-4/main.py), [`game.py`](Individual_Project_13/6_Software_Testing/Lab-4/game.py), [`board.py`](Individual_Project_13/6_Software_Testing/Lab-4/board.py) (also in [my fork](https://github.com/cswizard7/13_minesweeper))
- Chat history: [full conversation (PDF)](Individual_Project_13/6_Software_Testing/Lab-4/Lab4_Chat_History_Full.pdf), [share link](https://chatgpt.com/share/6acc7387-c810-83ec-a017-617482234f2f), [Lab 4 summary](Individual_Project_13/6_Software_Testing/Lab-4/Lab4_VibeCoding_Chat_Extract.pdf)

## Lab 5 — Static Code Analysis

- [Cleaned code](Individual_Project_13/6_Software_Testing/Lab-5/supplier_orders.py) — Pylint 10.00/10, Flake8 clean, Bandit 0 issues
- [Issue table](Individual_Project_13/6_Software_Testing/Lab-5/issues.md) and [reflection answers](Individual_Project_13/6_Software_Testing/Lab-5/reflection.md)
- Reports before and after — listed in the [Lab 5 README](Individual_Project_13/6_Software_Testing/Lab-5)

## Lab 6 — Code & Branch Coverage

- [Code-coverage tests](Individual_Project_13/6_Software_Testing/Lab-6/CodeCoverageTest_atm_withdrawal_application.py) and [screenshot](Individual_Project_13/6_Software_Testing/Lab-6/code_coverage_report.png) — 100% statement coverage
- [Branch-coverage tests](Individual_Project_13/6_Software_Testing/Lab-6/BranchCoverageTest_atm_withdrawal_application.py) and [screenshot](Individual_Project_13/6_Software_Testing/Lab-6/branch_coverage_report.png) — 100% branch coverage

## Lab 7 — Fuzz Testing

- [Report with screenshots (PDF)](Individual_Project_13/6_Software_Testing/Lab-7/Lab7_FuzzTesting_PES1UG24CS441.pdf)
- [Fixed application](Individual_Project_13/6_Software_Testing/Lab-7/atm_withdrawal.py) and [Hypothesis fuzz tests](Individual_Project_13/6_Software_Testing/Lab-7/test_atm_withdrawal.py)

---

## Folder structure

Folders follow the individual-project layout in the course's GitHub submission guidelines.

```
Individual_Project_13/
├── 1_RE/                 Lab 1: requirements, RTM, use-case diagram and flows
├── 2_Architecture/       Lab 3: component diagram and justification
├── 3_Project_Creation/   Lab 2: Jira Kanban, Scrum and Bug Tracker reports; GitHub repo screenshot
├── 4_SRS_WBS/            SRS and Work Breakdown Structure
├── 5_GitHub_Copilot/     Copilot-generated code and screenshots
└── 6_Software_Testing/
    ├── Lab-4/            Vibe coding (Minesweeper)
    ├── Lab-5/            Static code analysis
    ├── Lab-6/            Code and branch coverage
    └── Lab-7/            Fuzz testing
```
