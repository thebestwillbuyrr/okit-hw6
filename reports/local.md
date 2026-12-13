# ДЗ 6. Результаты проверок
Локальный запуск

## black

```text
$ black --check --diff -W 1 src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.

```

Код возврата — 0

## flake8

```text
$ flake8 src --extend-ignore=CCR001

```

Код возврата — 0

## flake8

```text
$ flake8 src --max-cognitive-complexity=7 --select=CCR001

```

Код возврата — 0

## pyrefly

```text
$ pyrefly check
 WARN PYTHONPATH environment variable is set to `./../pkg-xstevedore:./../pkg-xpytokens:./../pkg-xpathspec:./../pkg-xmypy_extensions:./../pkg-xclick:./../pkg-xblack==24.10.0:./../pkg-vulture:./../pkg-pyrefly:./../pkg-flake8-cognitive-complexity:./../pkg-flake8:./../pkg-altwheel:./../pkg-altsetuptools:./../pkg-altflake8-cognitive-complexity:./../pkg-altcognitive-complexity:./../pkg-altblack==25.1.0:./../pkg-altbandit==1.8.6:./../deps6:./../tools6`. Checks in other environments may not include these paths.
 INFO Checking project configured at `./pyrefly.toml`
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src/ru/hse/client/ApiClient.py:4:8
  |
4 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
 INFO 0 errors (1 warning)

```

Код возврата — 0

## vulture

```text
$ vulture src tests vulture_whitelist.py

```

Код возврата — 0

## bandit

```text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.3
Run started:2026-12-13 19:19:38.057645

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 423
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата — 0

## bandit

```text
$ bandit -r tests -c bandit-tests.yaml
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	using config: bandit-tests.yaml
[main]	INFO	running on Python 3.12.3
Run started:2026-12-13 19:19:38.238812

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1314
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата — 0

## pytest

```text
$ pytest -q
........................................................................ [ 93%]
.....                                                                    [100%]
77 passed in 6.18s

```

Код возврата — 0
