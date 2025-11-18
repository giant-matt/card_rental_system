"""
카드 대여 시스템 v2.0
학생 정보, 수업 정보, 카드 정보를 관리하는 핵심 시스템
"""

import pandas as pd
from datetime import datetime
import os
import sys


class CardRentalSystem:
    def __init__(self, excel_file='수업정보_카드정보_매칭완료.xlsx'):
        """
        카드 대여 시스템 초기화

        Args:
            excel_file: 학생-수업-카드 매칭 정보가 담긴 엑셀 파일
        """
        # 실행 파일의 경로 확인 (PyInstaller로 패키징된 경우)
        if getattr(sys, 'frozen', False):
            # 실행 파일인 경우
            base_path = os.path.dirname(sys.executable)
        else:
            # 스크립트로 실행되는 경우
            base_path = os.path.dirname(os.path.abspath(__file__))

        # 엑셀 파일 전체 경로 생성
        self.excel_file = os.path.join(base_path, excel_file)
        self.data = None
        self.rental_history = []
        self.load_data()

    def load_data(self):
        """엑셀 파일에서 데이터 로드"""
        try:
            self.data = pd.read_excel(self.excel_file, engine='openpyxl')
            self._safe_print(f"데이터 로드 완료: {len(self.data)}개 레코드")

            # 필수 컬럼 확인
            required_columns = ['학번', '이름', '교과목', '팀명', '카드번호', '카드관리자', '지출담당자']
            missing_columns = [col for col in required_columns if col not in self.data.columns]

            if missing_columns:
                self._safe_print(f"경고: 다음 컬럼이 누락되었습니다: {missing_columns}")

            # 대여상태 컬럼이 없으면 추가
            if '대여상태' not in self.data.columns:
                self.data['대여상태'] = '반납'

            # 대여일시 컬럼이 없으면 추가
            if '대여일시' not in self.data.columns:
                self.data['대여일시'] = None

        except FileNotFoundError:
            self._safe_print(f"파일을 찾을 수 없습니다: {self.excel_file}")
            self._safe_print("샘플 데이터를 생성합니다...")
            self.create_sample_data()
        except Exception as e:
            self._safe_print(f"데이터 로드 중 오류 발생: {e}")

    def _safe_print(self, message):
        """안전한 출력 (인코딩 오류 방지)"""
        try:
            print(message)
        except UnicodeEncodeError:
            # 콘솔에서 출력 불가능한 경우 무시 (GUI 모드)
            pass

    def create_sample_data(self):
        """샘플 데이터 생성"""
        sample_data = {
            '학번': ['20220369', '20220370', '20220371'],
            '이름': ['박준환', '김철수', '이영희'],
            '교과목': ['기후위기와지역사회(캡스톤디자인)', '소프트웨어공학', '데이터베이스'],
            '팀명': ['ESG', 'Team A', 'Team B'],
            '카드번호': ['9430-3980-0211-6498', '9430-3980-0211-6499', '9430-3980-0211-6500'],
            '카드관리자': ['남주희', '홍길동', '김담당'],
            '지출담당자': ['남주희', '홍길동', '김담당'],
            '대여상태': ['반납', '반납', '반납'],
            '대여일시': [None, None, None]
        }
        self.data = pd.DataFrame(sample_data)
        self.save_data()
        self._safe_print("샘플 데이터가 생성되었습니다.")

    def save_data(self):
        """현재 데이터를 엑셀 파일로 저장"""
        try:
            self.data.to_excel(self.excel_file, index=False, engine='openpyxl')
            self._safe_print(f"데이터 저장 완료: {self.excel_file}")
        except Exception as e:
            self._safe_print(f"데이터 저장 중 오류 발생: {e}")

    def search_by_student_id(self, student_id):
        """
        학번으로 학생 정보 검색

        Args:
            student_id: 학생 학번

        Returns:
            dict: 학생 정보 딕셔너리 (없으면 None)
        """
        if self.data is None or len(self.data) == 0:
            return None

        # 학번을 문자열로 변환하여 검색
        student_id_str = str(student_id).strip()
        result = self.data[self.data['학번'].astype(str) == student_id_str]

        if len(result) == 0:
            return None

        # 첫 번째 결과를 딕셔너리로 반환
        student_info = result.iloc[0].to_dict()
        return student_info

    def rent_card(self, student_id):
        """
        카드 대여 처리

        Args:
            student_id: 학생 학번

        Returns:
            bool: 대여 성공 여부
        """
        student_id_str = str(student_id).strip()

        # 학생 정보 확인
        mask = self.data['학번'].astype(str) == student_id_str
        if not mask.any():
            self._safe_print(f"학번 {student_id}에 해당하는 학생을 찾을 수 없습니다.")
            return False

        # 이미 대여 중인지 확인
        student_data = self.data[mask].iloc[0]
        if student_data['대여상태'] == '대여중':
            self._safe_print(f"이미 대여 중인 카드입니다. (대여일시: {student_data['대여일시']})")
            return False

        # 대여 처리
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.data.loc[mask, '대여상태'] = '대여중'
        self.data.loc[mask, '대여일시'] = current_time

        # 대여 이력 추가
        self.rental_history.append({
            '학번': student_id_str,
            '이름': student_data['이름'],
            '카드번호': student_data['카드번호'],
            '대여일시': current_time,
            '상태': '대여'
        })

        # 데이터 저장
        self.save_data()

        return True

    def return_card(self, student_id):
        """
        카드 반납 처리

        Args:
            student_id: 학생 학번

        Returns:
            bool: 반납 성공 여부
        """
        student_id_str = str(student_id).strip()

        # 학생 정보 확인
        mask = self.data['학번'].astype(str) == student_id_str
        if not mask.any():
            self._safe_print(f"학번 {student_id}에 해당하는 학생을 찾을 수 없습니다.")
            return False

        # 대여 중인지 확인
        student_data = self.data[mask].iloc[0]
        if student_data['대여상태'] != '대여중':
            self._safe_print(f"대여 중인 카드가 아닙니다.")
            return False

        # 반납 처리
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.data.loc[mask, '대여상태'] = '반납'

        # 대여 이력 추가
        self.rental_history.append({
            '학번': student_id_str,
            '이름': student_data['이름'],
            '카드번호': student_data['카드번호'],
            '반납일시': current_time,
            '상태': '반납'
        })

        # 데이터 저장
        self.save_data()

        return True

    def get_rental_status(self):
        """
        전체 카드 대여 현황 조회

        Returns:
            tuple: (전체 카드 수, 대여 중인 카드 수, 반납된 카드 수)
        """
        if self.data is None or len(self.data) == 0:
            return 0, 0, 0

        total = len(self.data)
        rented = len(self.data[self.data['대여상태'] == '대여중'])
        returned = total - rented

        return total, rented, returned

    def get_rented_cards(self):
        """
        현재 대여 중인 카드 목록 조회

        Returns:
            DataFrame: 대여 중인 카드 정보
        """
        if self.data is None or len(self.data) == 0:
            return pd.DataFrame()

        return self.data[self.data['대여상태'] == '대여중']

    def display_student_info(self, student_info):
        """
        학생 정보를 보기 좋게 출력

        Args:
            student_info: 학생 정보 딕셔너리
        """
        if student_info is None:
            self._safe_print("학생 정보를 찾을 수 없습니다.")
            return

        self._safe_print("\n" + "=" * 50)
        self._safe_print(f"학번: {student_info.get('학번', 'N/A')}")
        self._safe_print(f"이름: {student_info.get('이름', 'N/A')}")
        self._safe_print(f"교과목: {student_info.get('교과목', 'N/A')}")
        self._safe_print(f"팀명: {student_info.get('팀명', 'N/A')}")
        self._safe_print(f"카드번호: {student_info.get('카드번호', 'N/A')}")
        self._safe_print(f"카드관리자: {student_info.get('카드관리자', 'N/A')}")
        self._safe_print(f"지출담당자: {student_info.get('지출담당자', 'N/A')}")
        self._safe_print(f"대여상태: {student_info.get('대여상태', 'N/A')}")

        if student_info.get('대여상태') == '대여중' and student_info.get('대여일시'):
            self._safe_print(f"대여일시: {student_info.get('대여일시')}")

        self._safe_print("=" * 50 + "\n")
