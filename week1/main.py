import cv2
import time
def to_grayscale(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
def apply_blur(gray):
    return cv2.GaussianBlur(gray, (5, 5), 0)
def detect_edges(blur):
    return cv2.Canny(blur, 50, 150)
cap = cv2.VideoCapture(0)

prev_time = time.time()

if not cap.isOpened():
    print("웹캠 연결 실패")
    exit()

print("웹캠 연결 성공!")

while True:
    ret, frame = cap.read()

    if not ret:
        print("프레임 읽기 실패")
        break

    gray = to_grayscale(frame) 
    blur = apply_blur(gray)
    edges = detect_edges(blur)
   
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time  
    
    cv2.putText(
  
    edges,
    f"FPS: {fps:.1f}",
    (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    255,
    2
)

    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    combined = cv2.hconcat([frame, edges_bgr])
    
    cv2.imshow("Camera", combined)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()



