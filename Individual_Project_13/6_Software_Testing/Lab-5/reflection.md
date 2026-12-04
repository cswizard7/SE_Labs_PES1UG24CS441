\# Lab 5: Static Code Analysis — Reflection



\## 1. What is the purpose of static code analysis?



Static code analysis examines source code without executing it to identify potential bugs, security vulnerabilities, and coding-style problems. In this lab, Pylint helped identify code-quality issues, Flake8 detected formatting violations, and Bandit identified potentially unsafe coding patterns.



\## 2. Which issues did you find, and which were the most important to fix?



The most important findings were the potential SQL injection vulnerability caused by string-formatted SQL queries and the unsafe use of `os.system()` with supplier input. Bandit also identified a broad exception handler that silently ignored errors. I fixed these by using parameterized SQL, replacing the shell command with Python's `print()` function, and removing the unnecessary exception handler.



\## 3. How did the tools improve your code quality and maintainability?



Pylint highlighted missing docstrings, inconsistent function naming, global state, an unused import, and other code-quality issues. Flake8 identified long lines and formatting problems. Addressing these findings made the program more readable and maintainable. The final Pylint score improved from 2.41/10 to 10.00/10, and Flake8 reported no violations.



\## 4. What did you learn about the limitations of static analysis?



Static analysis tools can identify suspicious code patterns, but their findings still require interpretation. A clean report does not guarantee that a program is completely free of bugs or vulnerabilities. Therefore, I also ran the program after making changes and checked that its expected output remained unchanged. Using static analysis alongside runtime testing provides greater confidence in the result.



