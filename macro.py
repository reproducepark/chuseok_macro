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

def main():
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        screenshot = sct.grab(monitor)

        # BGRA를 RGB로 변환
        img_array = np.frombuffer(screenshot.bgra, dtype=np.uint8).reshape(screenshot.height, screenshot.width, 4)
        img_array = img_array[:, :, :3][:, :, ::-1]  # BGR → RGB

        img = Image.fromarray(img_array)
        print(f"캡처된 이미지 크기: {img.size}")

    img = np.array(img)
    print(f"이미지 크기: {img.shape}")

    sequence = []
    for i, (x, y) in enumerate(bowl_coordinates):
        pixel = img[y, x]
        print(f"그릇 {i+1} 픽셀 값: {pixel}")

        color_name = classify_nearest_color(pixel)
        sequence.append(color_name)
        print(f"그릇 {i+1} 색상 분류 결과: {color_name}")

    print(f"\n최종 색상 순서: {sequence}")
    for color_name in sequence:
        print(f"클릭할 색상: {color_name}")
        button_x, button_y = button_coordinates[color_name]
        print(f"클릭할 버튼 좌표: {button_x}, {button_y}")
        pyautogui.click(button_x, button_y)
        time.sleep(0.1)
            

if __name__ == "__main__":
    main()