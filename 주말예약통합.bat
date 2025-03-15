@echo off
@chcp 65001 1>NUL 2>NUL
echo.
set /p input_value="언제를 탐색할지 선택하세요: (이번달: 1, 다음달: 2)"
echo.
start "sunday" r_sunday.bat "%input_value%"
start "saturday" r_saturday.bat "%input_value%"
start "weekend" r_weekend.bat "%input_value%"
exit