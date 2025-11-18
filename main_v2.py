"""
카드 대여 시스템 v2.0 - 메인 프로그램
QR 코드 스캔 또는 학번 입력을 통해 카드 대여/반납을 관리합니다.
"""

from card_system_v2 import CardRentalSystem
from popup_ui import ModernPopup
import sys
import re


def print_banner():
    """프로그램 시작 배너 출력"""
    print("\n" + "=" * 50)
    print("     🎴 카드 대여 시스템 v2.0 🎴")
    print("=" * 50 + "\n")


def print_menu():
    """메인 메뉴 출력"""
    print("\n┌─────────────────────────────────────┐")
    print("│         📋 메뉴 선택                │")
    print("├─────────────────────────────────────┤")
    print("│  1. 🔍 QR 코드 스캔 (카드 대여)     │")
    print("│  2. 📦 카드 반납                    │")
    print("│  3. 📊 대여 현황 조회               │")
    print("│  4. 📋 대여 중인 카드 목록          │")
    print("│  5. 🔄 데이터 새로고침              │")
    print("│  0. ❌ 종료                         │")
    print("└─────────────────────────────────────┘")


def validate_student_id(student_id):
    """
    학번 유효성 검사
    - 20으로 시작
    - 총 8자리 숫자

    Args:
        student_id: 검사할 학번

    Returns:
        bool: 유효하면 True, 아니면 False
    """
    if not student_id:
        return False

    # 정규식: 20으로 시작하는 8자리 숫자
    pattern = r'^20\d{6}$'
    return bool(re.match(pattern, student_id))


def scan_qr_code():
    """
    QR 코드 스캔 또는 학번 직접 입력
    QR 코드가 없으면 학번 직접 입력 모드로 자동 전환

    Returns:
        str: 학번 (없으면 None)
    """
    print("\n" + "=" * 50)
    print("🔍 학번 입력 (QR 코드 또는 직접 입력)")
    print("=" * 50)

    try:
        # 학번 입력 (QR 스캔이나 직접 입력 모두 받음)
        student_id = input("\n학번 입력 (8자리): ").strip()

        if not student_id:
            print("\n⚠️ 입력이 취소되었습니다.")
            return None

        # 학번 유효성 검사
        if not validate_student_id(student_id):
            print(f"\n❌ 잘못된 학번 형식입니다.")
            print("학번은 20으로 시작하는 8자리 숫자여야 합니다.")
            print(f"입력된 값: {student_id}")
            return None

        return student_id

    except Exception as e:
        print(f"❌ 입력 오류: {e}")
        return None


def rent_card_process(system):
    """카드 대여 프로세스 (팝업 UI 포함)"""
    student_id = scan_qr_code()

    if not student_id:
        print("\n⚠️ 대여 프로세스가 취소되었습니다.")
        return

    # 학생 정보 조회
    student_info = system.search_by_student_id(student_id)

    # 학생을 찾을 수 없는 경우 - 에러 팝업
    if student_info is None:
        print(f"\n❌ 학번 '{student_id}'에 해당하는 학생을 찾을 수 없습니다.")
        ModernPopup.show_error(
            "대여 불가",
            "대여 대상자가 아니에요!!"
        )
        return

    # 학생을 찾은 경우 - 성공 팝업 (카드 관리자 표시)
    manager_name = student_info.get('카드관리자', '정보 없음')
    print(f"\n✅ 대여 대상자를 찾았습니다!")

    ModernPopup.show_success(
        "대여 대상자 확인",
        manager_name,
        student_info
    )

    # 학생 정보 콘솔 출력
    system.display_student_info(student_info)

    # 이미 대여 중인 경우
    if student_info.get('대여상태') == '대여중':
        print("⚠️ 이미 대여 중인 카드입니다.")
        confirm = input("\n반납 처리하시겠습니까? (y/n): ").strip().lower()
        if confirm == 'y':
            return_card_process(system, student_id)
        return

    # 대여 확인
    confirm = input("\n이 카드를 대여 처리하시겠습니까? (y/n): ").strip().lower()

    if confirm == 'y':
        if system.rent_card(student_id):
            print("\n✅ 대여 처리가 완료되었습니다!")
        else:
            print("\n❌ 대여 처리에 실패했습니다.")
    else:
        print("\n⚠️ 대여 처리가 취소되었습니다.")


def return_card_process(system, student_id=None):
    """카드 반납 프로세스"""
    if student_id is None:
        print("\n" + "=" * 50)
        print("📦 카드 반납")
        print("=" * 50)
        student_id = input("\n반납할 학생의 학번 입력: ").strip()

    if not student_id:
        print("\n⚠️ 반납 프로세스가 취소되었습니다.")
        return

    # 학생 정보 조회
    student_info = system.search_by_student_id(student_id)

    if student_info is None:
        print(f"\n❌ 학번 '{student_id}'에 해당하는 학생을 찾을 수 없습니다.")
        return

    # 학생 정보 출력
    system.display_student_info(student_info)

    # 대여 중이 아닌 경우
    if student_info.get('대여상태') != '대여중':
        print("⚠️ 대여 중인 카드가 아닙니다.")
        return

    # 반납 확인
    confirm = input("이 카드를 반납 처리하시겠습니까? (y/n): ").strip().lower()

    if confirm == 'y':
        if system.return_card(student_id):
            print("\n✅ 반납 처리가 완료되었습니다!")
        else:
            print("\n❌ 반납 처리에 실패했습니다.")
    else:
        print("\n⚠️ 반납 처리가 취소되었습니다.")


def show_rental_status(system):
    """대여 현황 조회"""
    print("\n" + "=" * 50)
    print("📊 카드 대여 현황")
    print("=" * 50)

    total, rented, returned = system.get_rental_status()

    print(f"\n전체 카드 수: {total}개")
    print(f"대여 중: {rented}개")
    print(f"반납 완료: {returned}개")

    if total > 0:
        rental_rate = (rented / total) * 100
        print(f"대여율: {rental_rate:.1f}%")

    print("=" * 50)


def show_rented_cards(system):
    """대여 중인 카드 목록 조회"""
    print("\n" + "=" * 50)
    print("📋 대여 중인 카드 목록")
    print("=" * 50)

    rented_cards = system.get_rented_cards()

    if len(rented_cards) == 0:
        print("\n현재 대여 중인 카드가 없습니다.")
        print("=" * 50)
        return

    print(f"\n총 {len(rented_cards)}개의 카드가 대여 중입니다.\n")

    for idx, row in rented_cards.iterrows():
        print(f"─────────────────────────────────────")
        print(f"학번: {row['학번']}")
        print(f"이름: {row['이름']}")
        print(f"카드번호: {row['카드번호']}")
        print(f"교과목: {row['교과목']}")
        print(f"대여일시: {row['대여일시']}")

    print("=" * 50)


def main():
    """메인 함수"""
    print_banner()

    # 시스템 초기화
    print("시스템을 초기화하는 중...")
    system = CardRentalSystem()

    if system.data is None:
        print("\n❌ 시스템 초기화에 실패했습니다.")
        print("프로그램을 종료합니다.")
        return

    # 메인 루프
    while True:
        print_menu()

        try:
            choice = input("\n메뉴 선택: ").strip()

            if choice == '1':
                rent_card_process(system)
            elif choice == '2':
                return_card_process(system)
            elif choice == '3':
                show_rental_status(system)
            elif choice == '4':
                show_rented_cards(system)
            elif choice == '5':
                print("\n🔄 데이터를 새로고침합니다...")
                system.load_data()
                print("✅ 새로고침 완료!")
            elif choice == '0':
                print("\n👋 프로그램을 종료합니다.")
                break
            else:
                print("\n❌ 잘못된 메뉴 선택입니다. 다시 선택해주세요.")

        except KeyboardInterrupt:
            print("\n\n👋 프로그램을 종료합니다.")
            break
        except Exception as e:
            print(f"\n❌ 오류 발생: {e}")
            print("계속 진행하려면 Enter를 누르세요...")
            input()


if __name__ == "__main__":
    main()
