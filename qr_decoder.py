"""
QR 코드 디코더 모듈
QR 코드 스캔 데이터에서 학번 추출
"""

import base64
import re

# QR 코드 → 학번 매핑 테이블 (테스트용)
# 실제 운영 시에는 DB나 별도 파일에서 관리
QR_TO_STUDENT_ID = {
    '94913301164224683507197': '20220369',  # 예시 매핑
    'VVNIMzY3Mzk4ICAgICAgICAgIDIwMjUxMTEzMTYwMjA4': '20251113',  # Base64 예시
}


def decode_qr_code(qr_data):
    """
    QR 코드 데이터를 디코딩하여 학번 추출

    Args:
        qr_data: QR 코드에서 읽은 원본 데이터

    Returns:
        str: 추출된 학번 (8자리 숫자), 없으면 None
    """
    if not qr_data:
        return None

    # 0. 매핑 테이블 확인 (최우선)
    if qr_data in QR_TO_STUDENT_ID:
        return QR_TO_STUDENT_ID[qr_data]

    # 1. 이미 8자리 학번 형식인 경우 (직접 입력)
    if re.match(r'^20\d{6}$', qr_data):
        return qr_data

    # 2. Base64 디코딩 시도
    try:
        decoded = base64.b64decode(qr_data).decode('utf-8', errors='ignore')

        # 디코딩된 문자열에서 20으로 시작하는 8자리 숫자 찾기
        match = re.search(r'20\d{6}', decoded)
        if match:
            return match.group(0)

    except Exception:
        pass

    # 3. 원본 데이터에서 직접 학번 패턴 찾기
    try:
        match = re.search(r'20\d{6}', qr_data)
        if match:
            return match.group(0)
    except Exception:
        pass

    # 4. 변환 실패
    return None


def test_decoder():
    """디코더 테스트"""
    test_cases = [
        'VVNIMzY3Mzk4ICAgICAgICAgIDIwMjUxMTEzMTYwMjA4',  # Base64 인코딩된 데이터
        '20220369',  # 직접 학번 입력
        'USI367398          20251113160208',  # 디코딩된 형태
        'STUDENT_20220370_DATA',  # 학번이 중간에 있는 경우
    ]

    print("=== QR 코드 디코더 테스트 ===\n")

    for i, data in enumerate(test_cases, 1):
        result = decode_qr_code(data)
        print(f"테스트 {i}:")
        print(f"  입력: {data}")
        print(f"  결과: {result}")
        print()


if __name__ == "__main__":
    test_decoder()
