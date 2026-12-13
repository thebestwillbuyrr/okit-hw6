#!/usr/bin/env bash
set -euo pipefail

echo '# ДЗ 6. Результаты проверок' > report.md
if [[ -n "${GITHUB_RUN_ID:-}" ]]; then
    echo "[GitHub Actions]($GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID) · $GITHUB_SHA" >> report.md
else
    echo "Локальный запуск" >> report.md
fi

check() {
    printf '\n## %s\n\n```text\n$ %s\n' "$1" "$*" >> report.md
    if "$@" 2>&1 | tee -a report.md; then
        status=0
    else
        status=$?
    fi
    printf '\n```\n\nКод возврата — %s\n' "$status" >> report.md
    return "$status"
}

check black --check --diff -W 1 src tests vulture_whitelist.py
check flake8 src --extend-ignore=CCR001
check flake8 src --max-cognitive-complexity=7 --select=CCR001
check pyrefly check
check vulture src tests vulture_whitelist.py
check bandit -r src
check bandit -r tests -c bandit-tests.yaml
check pytest -q
