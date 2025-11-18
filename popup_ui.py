"""
모던한 팝업 UI 모듈
tkinter를 사용한 이쁜 팝업창
"""

import tkinter as tk
from tkinter import ttk


class ModernPopup:
    """모던한 스타일의 팝업 클래스"""

    # 색상 테마
    COLORS = {
        'primary': '#4A90E2',      # 메인 블루
        'success': '#5CB85C',      # 성공 그린
        'danger': '#D9534F',       # 에러 레드
        'warning': '#F0AD4E',      # 경고 오렌지
        'dark': '#2C3E50',         # 다크 그레이
        'light': '#ECF0F1',        # 라이트 그레이
        'white': '#FFFFFF',        # 화이트
        'text': '#34495E',         # 텍스트 컬러
    }

    @staticmethod
    def show_error(title, message):
        """
        에러 팝업 표시

        Args:
            title: 팝업 제목
            message: 에러 메시지
        """
        root = tk.Tk()
        root.withdraw()  # 메인 윈도우 숨기기

        popup = tk.Toplevel(root)
        popup.title(title)

        # 윈도우 크기 및 위치 설정
        window_width = 400
        window_height = 200
        screen_width = popup.winfo_screenwidth()
        screen_height = popup.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        popup.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # 윈도우 설정
        popup.resizable(False, False)
        popup.configure(bg=ModernPopup.COLORS['white'])
        popup.attributes('-topmost', True)  # 항상 위에 표시

        # 헤더 프레임 (빨간색)
        header_frame = tk.Frame(popup, bg=ModernPopup.COLORS['danger'], height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # 아이콘 및 제목
        icon_label = tk.Label(
            header_frame,
            text="❌",
            font=('Segoe UI Emoji', 24),
            bg=ModernPopup.COLORS['danger'],
            fg=ModernPopup.COLORS['white']
        )
        icon_label.pack(side='left', padx=20)

        title_label = tk.Label(
            header_frame,
            text=title,
            font=('맑은 고딕', 16, 'bold'),
            bg=ModernPopup.COLORS['danger'],
            fg=ModernPopup.COLORS['white']
        )
        title_label.pack(side='left', pady=15)

        # 메시지 프레임
        message_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        message_frame.pack(fill='both', expand=True, padx=30, pady=20)

        message_label = tk.Label(
            message_frame,
            text=message,
            font=('맑은 고딕', 14),
            bg=ModernPopup.COLORS['white'],
            fg=ModernPopup.COLORS['text'],
            wraplength=340,
            justify='center'
        )
        message_label.pack(expand=True)

        # 버튼 프레임
        button_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        button_frame.pack(fill='x', padx=30, pady=(0, 20))

        def close_popup():
            popup.destroy()
            root.destroy()

        close_button = tk.Button(
            button_frame,
            text="확인",
            font=('맑은 고딕', 12, 'bold'),
            bg=ModernPopup.COLORS['danger'],
            fg=ModernPopup.COLORS['white'],
            activebackground='#C9302C',
            activeforeground=ModernPopup.COLORS['white'],
            bd=0,
            padx=40,
            pady=10,
            cursor='hand2',
            command=close_popup
        )
        close_button.pack()

        # 호버 효과
        def on_enter(e):
            close_button.config(bg='#C9302C')

        def on_leave(e):
            close_button.config(bg=ModernPopup.COLORS['danger'])

        close_button.bind('<Enter>', on_enter)
        close_button.bind('<Leave>', on_leave)

        # Enter 키로 닫기
        popup.bind('<Return>', lambda e: close_popup())
        popup.bind('<Escape>', lambda e: close_popup())

        popup.focus_force()
        popup.mainloop()

    @staticmethod
    def show_success(title, manager_name, card_info=None):
        """
        성공 팝업 표시 (카드 관리자 정보)

        Args:
            title: 팝업 제목
            manager_name: 카드 관리자 이름
            card_info: 추가 카드 정보 (선택사항)
        """
        root = tk.Tk()
        root.withdraw()

        popup = tk.Toplevel(root)
        popup.title(title)

        # 윈도우 크기 및 위치 설정
        window_width = 450
        window_height = 280
        screen_width = popup.winfo_screenwidth()
        screen_height = popup.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        popup.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # 윈도우 설정
        popup.resizable(False, False)
        popup.configure(bg=ModernPopup.COLORS['white'])
        popup.attributes('-topmost', True)

        # 헤더 프레임 (초록색)
        header_frame = tk.Frame(popup, bg=ModernPopup.COLORS['success'], height=70)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # 아이콘 및 제목
        icon_label = tk.Label(
            header_frame,
            text="✅",
            font=('Segoe UI Emoji', 28),
            bg=ModernPopup.COLORS['success'],
            fg=ModernPopup.COLORS['white']
        )
        icon_label.pack(side='left', padx=20)

        title_label = tk.Label(
            header_frame,
            text=title,
            font=('맑은 고딕', 16, 'bold'),
            bg=ModernPopup.COLORS['success'],
            fg=ModernPopup.COLORS['white']
        )
        title_label.pack(side='left', pady=20)

        # 정보 프레임
        info_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        info_frame.pack(fill='both', expand=True, padx=30, pady=25)

        # 카드 관리자 정보 (강조)
        manager_container = tk.Frame(info_frame, bg=ModernPopup.COLORS['light'], bd=0)
        manager_container.pack(pady=10, fill='x')

        manager_title = tk.Label(
            manager_container,
            text="카드 관리자",
            font=('맑은 고딕', 11),
            bg=ModernPopup.COLORS['light'],
            fg=ModernPopup.COLORS['text']
        )
        manager_title.pack(pady=(10, 5))

        manager_label = tk.Label(
            manager_container,
            text=f"👤 {manager_name}",
            font=('맑은 고딕', 18, 'bold'),
            bg=ModernPopup.COLORS['light'],
            fg=ModernPopup.COLORS['primary']
        )
        manager_label.pack(pady=(0, 10))

        # 추가 정보 (있는 경우)
        if card_info:
            info_text = f"{card_info.get('이름', '')} ({card_info.get('학번', '')})\n"
            info_text += f"교과목: {card_info.get('교과목', '')}\n"
            info_text += f"팀명: {card_info.get('팀명', '')}"

            info_label = tk.Label(
                info_frame,
                text=info_text,
                font=('맑은 고딕', 10),
                bg=ModernPopup.COLORS['white'],
                fg=ModernPopup.COLORS['text'],
                justify='center'
            )
            info_label.pack(pady=10)

        # 버튼 프레임
        button_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        button_frame.pack(fill='x', padx=30, pady=(0, 20))

        def close_popup():
            popup.destroy()
            root.destroy()

        close_button = tk.Button(
            button_frame,
            text="확인",
            font=('맑은 고딕', 12, 'bold'),
            bg=ModernPopup.COLORS['success'],
            fg=ModernPopup.COLORS['white'],
            activebackground='#4CAE4C',
            activeforeground=ModernPopup.COLORS['white'],
            bd=0,
            padx=40,
            pady=10,
            cursor='hand2',
            command=close_popup
        )
        close_button.pack()

        # 호버 효과
        def on_enter(e):
            close_button.config(bg='#4CAE4C')

        def on_leave(e):
            close_button.config(bg=ModernPopup.COLORS['success'])

        close_button.bind('<Enter>', on_enter)
        close_button.bind('<Leave>', on_leave)

        # Enter 키로 닫기
        popup.bind('<Return>', lambda e: close_popup())
        popup.bind('<Escape>', lambda e: close_popup())

        popup.focus_force()
        popup.mainloop()

    @staticmethod
    def show_info(title, message, color='primary'):
        """
        일반 정보 팝업 표시

        Args:
            title: 팝업 제목
            message: 메시지
            color: 색상 테마 ('primary', 'warning', 'info')
        """
        root = tk.Tk()
        root.withdraw()

        popup = tk.Toplevel(root)
        popup.title(title)

        # 윈도우 크기 및 위치 설정
        window_width = 400
        window_height = 200
        screen_width = popup.winfo_screenwidth()
        screen_height = popup.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        popup.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # 윈도우 설정
        popup.resizable(False, False)
        bg_color = ModernPopup.COLORS.get(color, ModernPopup.COLORS['primary'])
        popup.configure(bg=ModernPopup.COLORS['white'])
        popup.attributes('-topmost', True)

        # 헤더 프레임
        header_frame = tk.Frame(popup, bg=bg_color, height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # 아이콘 및 제목
        icon_label = tk.Label(
            header_frame,
            text="ℹ️",
            font=('Segoe UI Emoji', 24),
            bg=bg_color,
            fg=ModernPopup.COLORS['white']
        )
        icon_label.pack(side='left', padx=20)

        title_label = tk.Label(
            header_frame,
            text=title,
            font=('맑은 고딕', 16, 'bold'),
            bg=bg_color,
            fg=ModernPopup.COLORS['white']
        )
        title_label.pack(side='left', pady=15)

        # 메시지 프레임
        message_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        message_frame.pack(fill='both', expand=True, padx=30, pady=20)

        message_label = tk.Label(
            message_frame,
            text=message,
            font=('맑은 고딕', 12),
            bg=ModernPopup.COLORS['white'],
            fg=ModernPopup.COLORS['text'],
            wraplength=340,
            justify='center'
        )
        message_label.pack(expand=True)

        # 버튼 프레임
        button_frame = tk.Frame(popup, bg=ModernPopup.COLORS['white'])
        button_frame.pack(fill='x', padx=30, pady=(0, 20))

        def close_popup():
            popup.destroy()
            root.destroy()

        close_button = tk.Button(
            button_frame,
            text="확인",
            font=('맑은 고딕', 12, 'bold'),
            bg=bg_color,
            fg=ModernPopup.COLORS['white'],
            activebackground=bg_color,
            activeforeground=ModernPopup.COLORS['white'],
            bd=0,
            padx=40,
            pady=10,
            cursor='hand2',
            command=close_popup
        )
        close_button.pack()

        # Enter 키로 닫기
        popup.bind('<Return>', lambda e: close_popup())
        popup.bind('<Escape>', lambda e: close_popup())

        popup.focus_force()
        popup.mainloop()


# 테스트용 코드
if __name__ == "__main__":
    # 에러 팝업 테스트
    ModernPopup.show_error("대여 불가", "대여 대상자가 아니에요!!")

    # 성공 팝업 테스트
    ModernPopup.show_success(
        "대여 가능",
        "남주희",
        {
            '학번': '20220369',
            '이름': '박준환',
            '교과목': '기후위기와지역사회(캡스톤디자인)',
            '팀명': 'ESG'
        }
    )
