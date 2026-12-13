# ОКИТ · ДЗ 6. Статический анализ и CI

[Запуски GitHub Actions](https://github.com/thebestwillbuyrr/okit-hw6/actions/workflows/static-analysis.yml) · [Аналитическая часть](ANALYSIS.md) · [Локальная проверка](reports/local.md)

Для запуска нужны Python 3.12 и Java 21. Команды для macOS и Linux выполняются в каталоге проекта.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
bash checks.sh
```

Команда `pytest -q` запускает только тесты. Фикстура сама выбирает свободный порт, создаёт временную базу и останавливает Java после тестов. Если задана переменная `SERVER_URL`, системные тесты используют указанный учебный сервер.

После push или pull request откройте нужный запуск в Actions. В Summary виден вывод команд. В Artifacts доступен архив static-analysis с фактической частью report.md. Успешный запуск содержит восемь нулевых кодов возврата, включая две области Bandit и pytest.
