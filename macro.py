import time
import pyautogui
import cv2
import numpy as np
from PIL import ImageGrab, Image
import mss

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

sct = mss.mss()
monitor = sct.monitors[1]

def analyze_colors():
    """색상 분석 및 클릭 실행"""
    print("색상 분석을 시작합니다...")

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

    time.sleep(0.05)
    pyautogui.click(855, 845)

def main():
    """콘솔 입력 기반 색상 분석 프로그램"""
    print("색상 분석 프로그램 시작")
    print("사용법:")
    print("  'r' 또는 'R': 색상 분석 실행")
    print("  'q' 또는 'Q': 프로그램 종료")
    print()

    while True:
        try:
            user_input = input("명령을 입력하세요 (r: 분석, q: 종료): ").strip().lower()

            if user_input != 'q':
                analyze_colors()
                print()
            elif user_input == 'q':
                print("프로그램을 종료합니다.")
                break

        except KeyboardInterrupt:
            print("\n프로그램을 종료합니다.")
            break
        except Exception as e:
            print(f"오류가 발생했습니다: {e}")
            print()

    print("프로그램이 종료되었습니다.")


if __name__ == "__main__":
    main()