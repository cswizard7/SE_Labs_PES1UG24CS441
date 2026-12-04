\# Static Code Analysis — Issues and Fixes



| Issue | Type | Line(s) | Description | Fix Approach |

|---|---|---|---|---|

| Unsafe shell command (B605) | Security — High | Original line 21 | `os.system()` invoked a shell command using supplier input, creating a potential command-injection risk. | Replaced the shell command with Python's `print()` function. |

| SQL query construction (B608) | Security — Medium | Original line 11 | SQL was constructed using string formatting, creating a potential SQL injection vulnerability. | Used parameterized SQL with `?` placeholders and passed values separately. |

| Silently ignored exception (B110) | Security / Error handling — Low | Original lines 26–28 | A broad exception handler used `pass`, hiding database errors. | Removed the exception handler so unexpected database errors are not silently suppressed. |

| Missing module and function docstrings | Code quality | Multiple lines | The module and functions lacked documentation, reducing readability and maintainability. | Added a module docstring and descriptive function docstrings. |

| Non-standard function names | Code quality | Multiple lines | CamelCase function names did not follow Python's `snake\_case` convention. | Renamed functions to `place\_order`, `mark\_received`, `notify\_warehouse`, and `pending\_count`. |

| Global state and global statement | Code quality | Original lines 4, 6, 10 | A global database connection and global order total made the code harder to maintain and test. | Created the database connection inside `main()` and passed the order total explicitly. |

| Long lines and missing whitespace | Style | Original lines 5, 11, 12, 32 | Lines exceeded style limits, and an arithmetic operator lacked surrounding whitespace. | Reformatted SQL and split long statements across multiple lines. |

| Unused import | Code quality | Original line 1 | The `os` import was no longer necessary after removing `os.system()`. | Removed the unused import. |

| Unused parameter | Code quality | Original line 16 | The `remarks` argument was accepted but not used. | Kept the argument and returned it from `mark\_received()`. |

| Missing documentation and final newline | Code quality | Multiple lines | Missing docstrings and the final newline lowered the Pylint score. | Added documentation and ensured the source ends with a newline. |



\## Final Verification



\- \*\*Pylint:\*\* 10.00/10

\- \*\*Flake8:\*\* No violations

\- \*\*Bandit:\*\* No issues identified

\- \*\*Runtime test:\*\* Passed; output remained `notifying warehouse about Acme` and `1 540`.



