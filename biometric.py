import cv2

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

face_id = input("Enter User ID: ")

cam = cv2.VideoCapture(0)

print("Look at the camera...")

count = 0

while True:

    ret, img = cam.read()

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x,y,w,h) in faces:

        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

        count += 1

        cv2.imwrite("dataset/User." + str(face_id) + "." + str(count) + ".jpg", gray[y:y+h,x:x+w])

        cv2.imshow("Register Face", img)

    if cv2.waitKey(1) == 27 or count >= 30:
        break

cam.release()
cv2.destroyAllWindows()

print("Face Registered Successfully")
face_img = gray[y:y+h, x:x+w]

cv2.imwrite("dataset/User." + str(face_id) + "." + str(count) + ".jpg", face_img)

cv2.imshow("Captured Face", face_img)
