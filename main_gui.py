"""
캡스톤디자인 카드 관리자 안내 프로그램
전체 GUI 버전
"""

import sys
import os

# Windows 콘솔 인코딩 설정 (GUI에서는 필요없지만 안전장치)
if sys.platform == 'win32':
    try:
        import locale
        locale.setlocale(locale.LC_ALL, '')
    except:
        pass

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from card_system_v2 import CardRentalSystem
from qr_decoder import decode_qr_code
import re
from datetime import datetime
import shutil


class CardManagementApp:
    """캡스톤디자인 카드 관리자 안내 프로그램 메인 클래스"""

    # 색상 테마
    COLORS = {
        'primary': '#4A90E2',
        'success': '#5CB85C',
        'danger': '#D9534F',
        'warning': '#F0AD4E',
        'dark': '#2C3E50',
        'light': '#ECF0F1',
        'white': '#FFFFFF',
        'text': '#34495E',
        'bg': '#F5F6FA',
    }

    def __init__(self, root):
        """초기화"""
        self.root = root
        self.root.title("캡스톤디자인 카드 관리자 안내 프로그램")
        self.root.geometry("900x700")
        self.root.configure(bg=self.COLORS['bg'])
        self.root.resizable(False, False)

        # 시스템 초기화
        self.system = CardRentalSystem()

        # UI 구성
        self.create_widgets()

        # 윈도우 중앙 배치
        self.center_window()

    def center_window(self):
        """윈도우를 화면 중앙에 배치"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def create_widgets(self):
        """모든 위젯 생성"""
        # 헤더
        self.create_header()

        # 메인 컨텐츠 프레임
        main_frame = tk.Frame(self.root, bg=self.COLORS['bg'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # 학번 입력 섹션
        self.create_input_section(main_frame)

        # 정보 표시 섹션
        self.create_info_section(main_frame)

        # 버튼 섹션
        self.create_button_section(main_frame)

        # 상태바
        self.create_statusbar()

    def create_header(self):
        """헤더 생성"""
        header_frame = tk.Frame(self.root, bg=self.COLORS['primary'], height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # 제목
        title_label = tk.Label(
            header_frame,
            text="🎴 캡스톤디자인 카드 관리자 안내 프로그램",
            font=('맑은 고딕', 20, 'bold'),
            bg=self.COLORS['primary'],
            fg=self.COLORS['white']
        )
        title_label.pack(pady=20)

        # DB 교체 버튼 (우측 상단)
        db_button = tk.Button(
            header_frame,
            text="📁 DB 교체",
            font=('맑은 고딕', 10),
            bg=self.COLORS['white'],
            fg=self.COLORS['primary'],
            cursor='hand2',
            bd=0,
            padx=15,
            pady=5,
            command=self.replace_database
        )
        db_button.place(relx=0.95, rely=0.5, anchor='e')

    def create_input_section(self, parent):
        """학번 입력 섹션 생성"""
        input_frame = tk.Frame(parent, bg=self.COLORS['white'], relief='raised', bd=1)
        input_frame.pack(fill='x', pady=10)

        # 패딩
        padding_frame = tk.Frame(input_frame, bg=self.COLORS['white'])
        padding_frame.pack(fill='both', padx=30, pady=25)

        # 제목
        title_label = tk.Label(
            padding_frame,
            text="학번 입력 (QR 코드 스캔 또는 직접 입력)",
            font=('맑은 고딕', 14, 'bold'),
            bg=self.COLORS['white'],
            fg=self.COLORS['text']
        )
        title_label.pack(anchor='w', pady=(0, 15))

        # 입력 필드 프레임
        entry_frame = tk.Frame(padding_frame, bg=self.COLORS['white'])
        entry_frame.pack(fill='x')

        # 학번 입력
        self.student_id_var = tk.StringVar()
        self.student_id_entry = tk.Entry(
            entry_frame,
            textvariable=self.student_id_var,
            font=('맑은 고딕', 16),
            bd=2,
            relief='solid',
            width=20
        )
        self.student_id_entry.pack(side='left', ipady=10)
        self.student_id_entry.focus()

        # Enter 키 바인딩
        self.student_id_entry.bind('<Return>', lambda e: self.search_student())

        # 검색 버튼
        search_button = tk.Button(
            entry_frame,
            text="🔍 조회",
            font=('맑은 고딕', 14, 'bold'),
            bg=self.COLORS['primary'],
            fg=self.COLORS['white'],
            activebackground='#357ABD',
            activeforeground=self.COLORS['white'],
            bd=0,
            padx=30,
            pady=12,
            cursor='hand2',
            command=self.search_student
        )
        search_button.pack(side='left', padx=(15, 0))

        # 초기화 버튼
        clear_button = tk.Button(
            entry_frame,
            text="🔄",
            font=('맑은 고딕', 14),
            bg=self.COLORS['light'],
            fg=self.COLORS['text'],
            activebackground='#D5D8DC',
            activeforeground=self.COLORS['text'],
            bd=0,
            padx=15,
            pady=12,
            cursor='hand2',
            command=self.clear_input
        )
        clear_button.pack(side='left', padx=(10, 0))

        # 안내 문구
        help_label = tk.Label(
            padding_frame,
            text="※ 학번은 20으로 시작하는 8자리 숫자입니다 (예: 20220369)",
            font=('맑은 고딕', 9),
            bg=self.COLORS['white'],
            fg=self.COLORS['text']
        )
        help_label.pack(anchor='w', pady=(10, 0))

    def create_info_section(self, parent):
        """정보 표시 섹션 생성"""
        info_frame = tk.Frame(parent, bg=self.COLORS['white'], relief='raised', bd=1)
        info_frame.pack(fill='both', expand=True, pady=10)

        # 패딩
        padding_frame = tk.Frame(info_frame, bg=self.COLORS['white'])
        padding_frame.pack(fill='both', expand=True, padx=30, pady=25)

        # 카드 관리자 표시 (크게)
        self.manager_frame = tk.Frame(padding_frame, bg=self.COLORS['light'], relief='solid', bd=2)
        self.manager_frame.pack(fill='x', pady=(0, 20))

        manager_title = tk.Label(
            self.manager_frame,
            text="카드 관리자",
            font=('맑은 고딕', 12),
            bg=self.COLORS['light'],
            fg=self.COLORS['text']
        )
        manager_title.pack(pady=(15, 5))

        self.manager_label = tk.Label(
            self.manager_frame,
            text="-",
            font=('맑은 고딕', 32, 'bold'),
            bg=self.COLORS['light'],
            fg=self.COLORS['primary']
        )
        self.manager_label.pack(pady=(0, 15))

        # 상세 정보 표시
        detail_frame = tk.Frame(padding_frame, bg=self.COLORS['white'])
        detail_frame.pack(fill='both', expand=True)

        # 정보 라벨들
        self.info_labels = {}
        info_items = [
            ('학번', 'student_id'),
            ('이름', 'name'),
            ('교과목', 'subject'),
            ('팀명', 'team'),
            ('카드번호', 'card_number'),
            ('지출담당자', 'expense_manager'),
            ('대여상태', 'status')
        ]

        for idx, (label_text, key) in enumerate(info_items):
            row_frame = tk.Frame(detail_frame, bg=self.COLORS['white'])
            row_frame.pack(fill='x', pady=5)

            label = tk.Label(
                row_frame,
                text=f"{label_text}:",
                font=('맑은 고딕', 11, 'bold'),
                bg=self.COLORS['white'],
                fg=self.COLORS['text'],
                width=12,
                anchor='w'
            )
            label.pack(side='left')

            value = tk.Label(
                row_frame,
                text="-",
                font=('맑은 고딕', 11),
                bg=self.COLORS['white'],
                fg=self.COLORS['dark'],
                anchor='w'
            )
            value.pack(side='left', fill='x', expand=True)

            self.info_labels[key] = value

    def create_button_section(self, parent):
        """버튼 섹션 생성"""
        button_frame = tk.Frame(parent, bg=self.COLORS['bg'])
        button_frame.pack(fill='x', pady=10)

        # 대여 버튼
        self.rent_button = tk.Button(
            button_frame,
            text="📤 카드 대여",
            font=('맑은 고딕', 14, 'bold'),
            bg=self.COLORS['success'],
            fg=self.COLORS['white'],
            activebackground='#4CAE4C',
            activeforeground=self.COLORS['white'],
            bd=0,
            padx=40,
            pady=15,
            cursor='hand2',
            state='disabled',
            command=self.rent_card
        )
        self.rent_button.pack(side='left', expand=True, fill='x', padx=(0, 5))

        # 반납 버튼
        self.return_button = tk.Button(
            button_frame,
            text="📥 카드 반납",
            font=('맑은 고딕', 14, 'bold'),
            bg=self.COLORS['warning'],
            fg=self.COLORS['white'],
            activebackground='#EC971F',
            activeforeground=self.COLORS['white'],
            bd=0,
            padx=40,
            pady=15,
            cursor='hand2',
            state='disabled',
            command=self.return_card
        )
        self.return_button.pack(side='left', expand=True, fill='x', padx=(5, 0))

    def create_statusbar(self):
        """상태바 생성"""
        statusbar_frame = tk.Frame(self.root, bg=self.COLORS['dark'], height=30)
        statusbar_frame.pack(side='bottom', fill='x')
        statusbar_frame.pack_propagate(False)

        self.status_label = tk.Label(
            statusbar_frame,
            text=f"준비 완료 | 총 {len(self.system.data) if self.system.data is not None else 0}명 등록됨",
            font=('맑은 고딕', 9),
            bg=self.COLORS['dark'],
            fg=self.COLORS['white'],
            anchor='w'
        )
        self.status_label.pack(side='left', padx=10, pady=5)

    def validate_student_id(self, student_id):
        """학번 유효성 검사"""
        if not student_id:
            return False
        pattern = r'^20\d{6}$'
        return bool(re.match(pattern, student_id))

    def search_student(self):
        """학생 조회 (QR 코드 디코딩 지원)"""
        raw_input = self.student_id_var.get().strip()

        if not raw_input:
            self.show_error_popup("입력 오류", "학번 또는 QR 코드를\n입력해주세요.")
            return

        # QR 코드 디코딩 (Base64 또는 직접 학번 입력)
        student_id = decode_qr_code(raw_input)

        # 디코딩 실패 또는 유효하지 않은 학번
        if not student_id or not self.validate_student_id(student_id):
            self.show_error_popup("입력 오류", "올바른 QR 코드가 아니거나\n학번 형식이 잘못되었습니다.\n\n학번은 20으로 시작하는 8자리 숫자입니다.")
            return

        # 학생 정보 조회
        student_info = self.system.search_by_student_id(student_id)

        if student_info is None:
            # 대여 대상자가 아님
            self.show_error_popup("대여 불가", "대여 대상자가 아니에요!!")
            self.clear_info()
            return

        # 정보 표시
        self.display_student_info(student_info)

        # 성공 팝업
        manager_name = student_info.get('카드관리자', '정보 없음')
        self.show_success_popup(
            "대여 대상자 확인",
            manager_name,
            student_info
        )

    def display_student_info(self, student_info):
        """학생 정보 표시"""
        # 카드 관리자 표시
        manager_name = student_info.get('카드관리자', '-')
        self.manager_label.config(text=manager_name)

        # 상세 정보 표시
        self.info_labels['student_id'].config(text=student_info.get('학번', '-'))
        self.info_labels['name'].config(text=student_info.get('이름', '-'))
        self.info_labels['subject'].config(text=student_info.get('교과목', '-'))
        self.info_labels['team'].config(text=student_info.get('팀명', '-'))
        self.info_labels['card_number'].config(text=student_info.get('카드번호', '-'))
        self.info_labels['expense_manager'].config(text=student_info.get('지출담당자', '-'))

        # 대여 상태에 따라 색상 변경
        status = student_info.get('대여상태', '-')
        if status == '대여중':
            self.info_labels['status'].config(text='대여중 🔴', fg=self.COLORS['danger'])
            self.rent_button.config(state='disabled')
            self.return_button.config(state='normal')
        else:
            self.info_labels['status'].config(text='반납 ⚪', fg=self.COLORS['success'])
            self.rent_button.config(state='normal')
            self.return_button.config(state='disabled')

        # 상태바 업데이트
        self.update_status(f"조회 완료: {student_info.get('이름', '')} ({student_info.get('학번', '')})")

    def clear_info(self):
        """정보 초기화"""
        self.manager_label.config(text="-")
        for label in self.info_labels.values():
            label.config(text="-", fg=self.COLORS['dark'])
        self.rent_button.config(state='disabled')
        self.return_button.config(state='disabled')

    def clear_input(self):
        """입력 초기화"""
        self.student_id_var.set("")
        self.clear_info()
        self.student_id_entry.focus()
        self.update_status("입력이 초기화되었습니다.")

    def rent_card(self):
        """카드 대여"""
        student_id = self.student_id_var.get().strip()

        if messagebox.askyesno("대여 확인", "이 카드를 대여 처리하시겠습니까?"):
            if self.system.rent_card(student_id):
                messagebox.showinfo("대여 완료", "카드 대여가 완료되었습니다!")
                self.update_status("대여 처리 완료")
                # 정보 새로고침
                self.search_student()
            else:
                messagebox.showerror("대여 실패", "카드 대여에 실패했습니다.")

    def return_card(self):
        """카드 반납"""
        student_id = self.student_id_var.get().strip()

        if messagebox.askyesno("반납 확인", "이 카드를 반납 처리하시겠습니까?"):
            if self.system.return_card(student_id):
                messagebox.showinfo("반납 완료", "카드 반납이 완료되었습니다!")
                self.update_status("반납 처리 완료")
                # 정보 새로고침
                self.search_student()
            else:
                messagebox.showerror("반납 실패", "카드 반납에 실패했습니다.")

    def replace_database(self):
        """데이터베이스 교체"""
        if messagebox.askyesno(
            "DB 교체 확인",
            "기존 데이터베이스를 백업하고\n새로운 엑셀 파일로 교체하시겠습니까?"
        ):
            # 파일 선택
            file_path = filedialog.askopenfilename(
                title="새 데이터베이스 파일 선택",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )

            if file_path:
                try:
                    # 기존 파일 백업
                    if os.path.exists(self.system.excel_file):
                        backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                        shutil.copy(self.system.excel_file, backup_name)
                        messagebox.showinfo("백업 완료", f"기존 DB가 백업되었습니다:\n{backup_name}")

                    # 새 파일 복사
                    shutil.copy(file_path, self.system.excel_file)

                    # 시스템 재로드
                    self.system.load_data()

                    # UI 초기화
                    self.clear_input()

                    # 상태바 업데이트
                    self.status_label.config(
                        text=f"DB 교체 완료 | 총 {len(self.system.data)}명 등록됨"
                    )

                    messagebox.showinfo("교체 완료", "데이터베이스가 성공적으로 교체되었습니다!")

                except Exception as e:
                    messagebox.showerror("교체 실패", f"데이터베이스 교체 중 오류 발생:\n{e}")

    def update_status(self, message):
        """상태바 업데이트"""
        total = len(self.system.data) if self.system.data is not None else 0
        self.status_label.config(text=f"{message} | 총 {total}명 등록됨")

    def show_error_popup(self, title, message):
        """에러 팝업 (모던한 스타일)"""
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.geometry("400x220")
        popup.resizable(False, False)
        popup.configure(bg=self.COLORS['white'])
        popup.transient(self.root)
        popup.grab_set()

        # 중앙 배치
        popup.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - 400) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - 220) // 2
        popup.geometry(f"400x220+{x}+{y}")

        # 헤더
        header = tk.Frame(popup, bg=self.COLORS['danger'], height=70)
        header.pack(fill='x')
        header.pack_propagate(False)

        icon = tk.Label(header, text="❌", font=('Segoe UI Emoji', 28),
                       bg=self.COLORS['danger'], fg=self.COLORS['white'])
        icon.pack(side='left', padx=20)

        title_label = tk.Label(header, text=title, font=('맑은 고딕', 16, 'bold'),
                              bg=self.COLORS['danger'], fg=self.COLORS['white'])
        title_label.pack(side='left', pady=20)

        # 메시지
        msg_frame = tk.Frame(popup, bg=self.COLORS['white'])
        msg_frame.pack(fill='both', expand=True, padx=30, pady=20)

        msg_label = tk.Label(msg_frame, text=message, font=('맑은 고딕', 14),
                            bg=self.COLORS['white'], fg=self.COLORS['text'], justify='center')
        msg_label.pack(expand=True)

        # 버튼
        btn_frame = tk.Frame(popup, bg=self.COLORS['white'])
        btn_frame.pack(fill='x', padx=30, pady=(0, 20))

        close_btn = tk.Button(btn_frame, text="확인", font=('맑은 고딕', 12, 'bold'),
                             bg=self.COLORS['danger'], fg=self.COLORS['white'],
                             bd=0, padx=40, pady=10, cursor='hand2',
                             command=popup.destroy)
        close_btn.pack()

        popup.bind('<Return>', lambda e: popup.destroy())
        popup.bind('<Escape>', lambda e: popup.destroy())

    def show_success_popup(self, title, manager_name, card_info):
        """성공 팝업 (모던한 스타일)"""
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.geometry("450x300")
        popup.resizable(False, False)
        popup.configure(bg=self.COLORS['white'])
        popup.transient(self.root)
        popup.grab_set()

        # 중앙 배치
        popup.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - 450) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - 300) // 2
        popup.geometry(f"450x300+{x}+{y}")

        # 헤더
        header = tk.Frame(popup, bg=self.COLORS['success'], height=70)
        header.pack(fill='x')
        header.pack_propagate(False)

        icon = tk.Label(header, text="✅", font=('Segoe UI Emoji', 28),
                       bg=self.COLORS['success'], fg=self.COLORS['white'])
        icon.pack(side='left', padx=20)

        title_label = tk.Label(header, text=title, font=('맑은 고딕', 16, 'bold'),
                              bg=self.COLORS['success'], fg=self.COLORS['white'])
        title_label.pack(side='left', pady=20)

        # 정보
        info_frame = tk.Frame(popup, bg=self.COLORS['white'])
        info_frame.pack(fill='both', expand=True, padx=30, pady=25)

        # 카드 관리자
        manager_container = tk.Frame(info_frame, bg=self.COLORS['light'])
        manager_container.pack(pady=10, fill='x')

        manager_title = tk.Label(manager_container, text="카드 관리자",
                                font=('맑은 고딕', 11),
                                bg=self.COLORS['light'], fg=self.COLORS['text'])
        manager_title.pack(pady=(10, 5))

        manager_label = tk.Label(manager_container, text=f"👤 {manager_name}",
                                font=('맑은 고딕', 18, 'bold'),
                                bg=self.COLORS['light'], fg=self.COLORS['primary'])
        manager_label.pack(pady=(0, 10))

        # 추가 정보
        info_text = f"{card_info.get('이름', '')} ({card_info.get('학번', '')})\n"
        info_text += f"교과목: {card_info.get('교과목', '')}\n"
        info_text += f"팀명: {card_info.get('팀명', '')}"

        info_label = tk.Label(info_frame, text=info_text, font=('맑은 고딕', 10),
                             bg=self.COLORS['white'], fg=self.COLORS['text'], justify='center')
        info_label.pack(pady=10)

        # 버튼
        btn_frame = tk.Frame(popup, bg=self.COLORS['white'])
        btn_frame.pack(fill='x', padx=30, pady=(0, 20))

        close_btn = tk.Button(btn_frame, text="확인", font=('맑은 고딕', 12, 'bold'),
                             bg=self.COLORS['success'], fg=self.COLORS['white'],
                             bd=0, padx=40, pady=10, cursor='hand2',
                             command=popup.destroy)
        close_btn.pack()

        popup.bind('<Return>', lambda e: popup.destroy())
        popup.bind('<Escape>', lambda e: popup.destroy())


def main():
    """메인 함수"""
    root = tk.Tk()
    app = CardManagementApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
