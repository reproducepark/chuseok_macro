import time
import pyautogui
import cv2
import numpy as np
from PIL import ImageGrab, Image
import mss
import keyboard

y_bowl = 305
bowl_coordinates = [
    [76, y_bowl], 
    [142, y_bowl], 
    [208, y_bowl], 
    [274, y_bowl]
]

y_button = 652
button_coordinates = {
    "빨강": [58, y_button],
    "노랑": [125, y_button],
    "초록": [192, y_button],
    "파랑": [259, y_button],
}

color_refs = {
    "빨강": np.array([231, 10, 38]),
    "초록": np.array([110, 169, 69]),
    "파랑": np.array([44, 87, 162]),
    "노랑": np.array([251, 167, 24]),
}

def classify_nearest_color(rgb_pixel):
    min_dist = 1e9
    chosen = None
    for name, ref in color_refs.items():
        # 입력 픽셀이 이미 RGB 3채널이므로 그대로 사용
        dist = np.linalg.norm(rgb_pixel - ref)
        if dist < min_dist:
            min_dist = dist
            chosen = name
    return chosen

def analyze_colors():
    """색상 분석 및 클릭 실행"""
    print("색상 분석을 시작합니다...")

    with mss.mss() as sct:
        monitor = sct.monitors[1]
        screenshot = sct.grab(monitor)

        # BGRA를 RGB로 변환
        img_array = np.frombuffer(screenshot.bgra, dtype=np.uint8).reshape(screenshot.height, screenshot.width, 4)
        img_array = img_array[:, :, :3][:, :, ::-1]  # BGR → RGB

        img = Image.fromarray(img_array)

    img = np.array(img)
    print(f"이미지 크기: {img.shape}")

    sequence = []
    for i, (x, y) in enumerate(bowl_coordinates):
        pixel = img[y, x]
        print(f"그릇 {i+1} 픽셀 값: {pixel}")

        color_name = classify_nearest_color(pixel)
        sequence.append(color_name)
        print(f"그릇 {i+1} 색상 분류 결과: {color_name}")

    pyautogui.click(82, y_bowl)
    time.sleep(0.1)

    print(f"\n최종 색상 순서: {sequence}")
    for color_name in sequence:
        print(f"클릭할 색상: {color_name}")
        button_x, button_y = button_coordinates[color_name]
        print(f"클릭할 버튼 좌표: {button_x}, {button_y}")
        pyautogui.click(button_x, button_y)
        time.sleep(0.1)



def on_key_press(event):
    """키보드 이벤트 핸들러"""
    global running

    # 다양한 키 입력 방식 시도
    if event.name in ['r', 'R']:
        analyze_colors()
    elif event.name in ['q', 'Q']:
        print("프로그램을 종료합니다.")
        running = False
        keyboard.unhook_all()
    elif hasattr(event, 'scan_code'):
        # 스캔 코드로도 확인
        if event.scan_code == 19:  # R 키의 일반적인 스캔 코드
            analyze_colors()
        elif event.scan_code == 16:  # Q 키의 일반적인 스캔 코드
            print("프로그램을 종료합니다.")
            running = False
            keyboard.unhook_all()


def main():
    """글로벌 키보드 이벤트 기반 프로그램"""
    global running
    running = True

    print("글로벌 키보드 이벤트 기반 색상 분석 프로그램 시작")
    print("사용법:")
    print("  'R' 키: 색상 분석 실행")
    print("  'Q' 키: 프로그램 종료")
    print("프로그램이 실행 중입니다...")

    # 키보드 이벤트 리스너 등록
    keyboard.on_press(on_key_press)

    # 프로그램이 종료될 때까지 대기
    while running:
        try:
            time.sleep(0.1)
        except KeyboardInterrupt:
            break

    print("프로그램이 종료되었습니다.")


if __name__ == "__main__":
    main()