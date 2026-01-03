import cv2
import pandas as pd

# Load the CSV file
csv = pd.read_csv('colors.csv')

# Function to get closest color name
def getColorName(R, G, B):
    minimum = 10000
    cname = ""
    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        if d < minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname


# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    height, width, _ = frame.shape
    cx = width // 2
    cy = height // 2

    # Get pixel at center (OpenCV = BGR)
    b, g, r = frame[cy, cx]

    R = int(r)
    G = int(g)
    B = int(b)

    color_name = getColorName(R, G, B)

    # Draw center point
    cv2.circle(frame, (cx, cy), 7, (255, 255, 255), -1)

    # Draw top color box
    cv2.rectangle(frame, (20, 20), (520, 80), (B, G, R), -1)

    text = f"{color_name}  R={R} G={G} B={B}"

    # Choose readable text color
    if R + G + B >= 600:
        text_color = (0, 0, 0)
    else:
        text_color = (255, 255, 255)

    cv2.putText(frame, text, (30, 60), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, text_color, 2, cv2.LINE_AA)

    cv2.imshow("Webcam Color Detection", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
