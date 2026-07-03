import cv2
import face_recognition
import numpy as np
import os
from datetime import datetime

path = "Images"

images = []
classNames = []

for file in os.listdir(path):
    img = cv2.imread(f"{path}/{file}")
    images.append(img)
    classNames.append(os.path.splitext(file)[0])


def findEncodings(images):
    encodeList = []

    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodeList.append(encode)

    return encodeList


def markAttendance(name):

    with open("Attendance.csv", "a+") as f:

        f.seek(0)
        data = f.readlines()

        names = []

        for line in data:
            entry = line.split(",")
            names.append(entry[0])

        if name not in names:
            now = datetime.now()
            time = now.strftime("%H:%M:%S")
            date = now.strftime("%d-%m-%Y")

            f.write(f"\n{name},{time},{date}")


encodeListKnown = findEncodings(images)

print("Encoding Complete...")

cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()

    imgSmall = cv2.resize(img, (0,0), None, 0.25, 0.25)
    imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)

    faces = face_recognition.face_locations(imgSmall)
    encodes = face_recognition.face_encodings(imgSmall, faces)

    for encodeFace, faceLoc in zip(encodes, faces):

        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)

        matchIndex = np.argmin(faceDis)

        if matches[matchIndex]:

            name = classNames[matchIndex].upper()

            y1,x2,y2,x1 = faceLoc

            y1 *= 4
            x2 *= 4
            y2 *= 4
            x1 *= 4

            cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)
            cv2.rectangle(img,(x1,y2-35),(x2,y2),(0,255,0),cv2.FILLED)
            cv2.putText(img,name,(x1+6,y2-6),
                        cv2.FONT_HERSHEY_COMPLEX,
                        1,(255,255,255),2)

            markAttendance(name)

    cv2.imshow("Attendance System", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

