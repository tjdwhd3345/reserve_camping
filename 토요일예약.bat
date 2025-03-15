@echo off
@chcp 65001 1>NUL 2>NUL
echo.
set /p input_value="언제를 탐색할지 선택하세요: (이번달: 1, 다음달: 2)"
echo.
python reserve_saturday.py "%input_value%"
