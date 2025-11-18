@echo off
chcp 65001 > nul
echo ====================================
echo  캡스톤디자인 카드 관리자 안내 프로그램
echo  GUI 버전 실행
echo ====================================
echo.

REM 가상환경 활성화
call venv\Scripts\activate

REM 프로그램 실행
python main_gui.py

REM 종료 시 일시정지
pause
