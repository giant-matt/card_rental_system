@echo off
echo ====================================
echo  카드 대여 시스템 v2.0 실행
echo ====================================
echo.

REM 가상환경 활성화
call venv\Scripts\activate

REM 프로그램 실행
python main_v2.py

REM 종료 시 일시정지
pause
