import cv2
import numpy as np

def detect_red_and_center(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print("画像が読み込めませんでした")
        return None

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower_red1 = np.array([0, 80, 80])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 80, 80])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = mask1 + mask2

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if len(contours) == 0:
        print("赤色が見つかりません")
        return None

    cnt = max(contours, key=cv2.contourArea)

    M = cv2.moments(cnt)
    if M["m00"] == 0:
        print("重心が計算できません")
        return None

    cx = int(M["m10"] / M["m00"])  
    cy = int(M["m01"] / M["m00"])  

    print("赤色の重心：", cx, cy)

    cv2.circle(img, (cx, cy), 10, (0, 255, 0), -1)
    cv2.imshow("mask", mask)
    cv2.imshow("result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return cx, cy
