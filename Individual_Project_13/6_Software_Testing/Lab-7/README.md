# Lab 7 — Fuzz Testing with Hypothesis

**Student:** Shreesh Shashidhar Athreya (PES1UG24CS441, 5H)  
**Assigned repo:** https://github.com/SETAPESU26/L6_L7_18_atm_withdrawal  
**My fork (with commit history):** https://github.com/cswizard7/L6_L7_18_atm_withdrawal (folder `Lab 7/`)

## Deliverables

| Deliverable | File |
|---|---|
| PDF document with screenshots | `Lab7_FuzzTesting_PES1UG24CS441.pdf` (Word version: `.docx`) |
| Fixed application | `atm_withdrawal.py` |
| Updated fuzz tests | `test_atm_withdrawal.py` (6 Hypothesis tests covering `notes_needed`, `mask_card`, `average_withdrawal`) |
| Screenshots | `ss1_buggy_run.png`, `ss2_tests_failing.png`, `ss3_fixed_run.png`, `ss4_tests_passing.png` |

To reproduce: `pytest test_atm_withdrawal.py`
