# Lab 6 — Code & Branch Coverage

**Student:** Shreesh Shashidhar Athreya (PES1UG24CS441, 5H)  
**Assigned repo:** https://github.com/SETAPESU26/L6_L7_18_atm_withdrawal  
**My fork (with commit history):** https://github.com/cswizard7/L6_L7_18_atm_withdrawal (folder `Lab 6/`)

## Deliverables

| Deliverable | File |
|---|---|
| Code-coverage test cases | `CodeCoverageTest_atm_withdrawal_application.py` |
| Branch-coverage test cases | `BranchCoverageTest_atm_withdrawal_application.py` |
| Code-coverage terminal output | `code_coverage_report.png` — 100% statement coverage of `atm_withdrawal.py` |
| Branch-coverage terminal output | `branch_coverage_report.png` — 100% branch coverage (22/22 branches) |
| Application under test | `atm_withdrawal.py`, starter test `test_atm_withdrawal.py` |

To reproduce:

```
coverage run -m pytest CodeCoverageTest_atm_withdrawal_application.py
coverage report -m
coverage run --branch -m pytest BranchCoverageTest_atm_withdrawal_application.py
coverage report -m
```
