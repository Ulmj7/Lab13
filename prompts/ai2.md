# AI 2 — Claude Code (`claude-sonnet-5-5`)

Огноо: 2026-12-15

Хүссэн загварын ID `claude-sonnet-4-6` байсан. Worker ажиллаж байх үеийн бүртгэлд `claude-sonnet-5-5` гэж гарсан.

## Эхний prompt

```text
Write an initial pytest suite for the Python module at /home/jmlu/MySecretBase/SWE_t&q/Lab13/starter/calc.py. Read that file in full, including its module docstring. Use the docstring as the specification for expected behavior and the source to identify useful paths. Cover the public functions, including representative boundaries and invalid arguments. Use parametrize where it makes the tests clearer. If an expectation from the specification conflicts with behavior, retain the test as a normal failing test. Save only your assigned test file, do not change calc.py or add xfail markers, do not run tests or read any other method's tests/results, and stop after the initial draft. The lead will run the independent baseline and then send you coverage feedback.
Your file: /home/jmlu/MySecretBase/SWE_t&q/Lab13/starter/tests_ai2/test_calc.py
```

Хоёр туслахад ижил `Starter` commit-ийн `calc.py` файлыг толгой docstring-ийн хамт уншуулсан.

## Хамралтын дараах prompt

```text
The baseline pytest-cov report for your suite had an empty Missing column for calc.py: 39/39 lines and 30/30 branches covered. Add a focused coverage-feedback iteration anyway: add a few pytest cases for specification-defined boundary combinations or arithmetic scenarios that the initial suite did not already cover. Append to your own starter/tests_ai2/test_calc.py only, leave the baseline tests untouched for our separate triage, and do not add xfail marks, read the other suites, or run tests.
```
