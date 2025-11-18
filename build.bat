@echo off
chcp 65001 > nul
echo ========================================
echo  캡스톤디자인 카드 관리자 안내 프로그램
echo  EXE 빌드 스크립트
echo ========================================
echo.

REM 가상환경 활성화
echo [1/4] 가상환경 활성화 중...
call venv\Scripts\activate
if %errorlevel% neq 0 (
    echo ❌ 가상환경 활성화 실패!
    pause
    exit /b 1
)
echo ✅ 가상환경 활성화 완료
echo.

REM PyInstaller 설치 확인
echo [2/4] PyInstaller 설치 확인 중...
pip show pyinstaller > nul 2>&1
if %errorlevel% neq 0 (
    echo PyInstaller가 설치되어 있지 않습니다. 설치 중...
    pip install pyinstaller
)
echo ✅ PyInstaller 준비 완료
echo.

REM 이전 빌드 결과물 삭제
echo [3/4] 이전 빌드 결과물 삭제 중...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo ✅ 정리 완료
echo.

REM EXE 빌드
echo [4/4] EXE 빌드 시작...
echo 잠시만 기다려주세요 (약 1-2분 소요)...
echo.
pyinstaller build_exe.spec --clean

if %errorlevel% neq 0 (
    echo.
    echo ❌ 빌드 실패!
    pause
    exit /b 1
)

echo.
echo ========================================
echo  ✅ 빌드 완료!
echo ========================================
echo.
echo 📁 실행 파일 위치: dist\캡스톤디자인_카드_관리자_안내_프로그램.exe
echo.
echo 💡 사용 방법:
echo    1. dist 폴더의 .exe 파일을 원하는 위치에 복사
echo    2. 같은 폴더에 '수업정보_카드정보_매칭완료.xlsx' 파일 배치
echo    3. .exe 파일 실행
echo.
echo    ※ 매 학기 DB 교체 방법:
echo       - 프로그램 내 우측 상단 '📁 DB 교체' 버튼 클릭
echo       - 또는 .exe와 같은 폴더의 엑셀 파일을 직접 교체
echo.
pause
