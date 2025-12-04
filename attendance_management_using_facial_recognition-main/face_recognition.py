# import re
from sys import path
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import mysql.connector
import cv2
import numpy as np
from tkinter import messagebox
from time import strftime
from datetime import datetime


class Face_Recognition:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition Panel")

        self.var_std_id = StringVar()
        self.var_roll = StringVar()
        self.var_std_name = StringVar()

        # This part is image labels setting start
        img = Image.open(r"Images_GUI\banner.jpg")
        img = img.resize((1366, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        bg1 = Image.open(r"Images_GUI\bg2.jpg")
        bg1 = bg1.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        title_lb1 = Label(bg_img, text="Welcome to Face Recognition Panel", font=("verdana", 30, "bold"), bg="white",
                          fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Buttons
        std_img_btn = Image.open(r"Images_GUI\56399.jpg")
        std_img_btn = std_img_btn.resize((180, 180), Image.Resampling.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)

        std_b1 = Button(bg_img, command=self.face_recog, image=self.std_img1, cursor="hand2")
        std_b1.place(x=600, y=170, width=180, height=180)

        std_b1_1 = Button(bg_img, command=self.face_recog, text="Face Detector", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="navyblue")
        std_b1_1.place(x=600, y=350, width=180, height=45)

    # ===================== Attendance ===================
    def mark_attendance(self, i, r, n):
        with open(r"attendance.csv", "a+", newline="\n") as f:
            f.seek(0)
            myDatalist = f.readlines()

            name_list = []
            for line in myDatalist:
                entry = line.split((","))
                name_list.append(entry[0])

            if ((i not in name_list)) and ((r not in name_list)) and ((n not in name_list)):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                report = "Present"
                dtString = now.strftime("%H:%M:%S")

                f.writelines(f"\n{i}, {r}, {n}, {dtString}, {d1}, {report}")

                # Make sure to use your correct password here
                conn = mysql.connector.connect(username='root', password='root', host='localhost',
                                               database='face_recognition', port=3306)
                mycursor = conn.cursor()
                mycursor.execute("insert into stdattendance values(%s,%s,%s,%s,%s,%s)", (i, r, n, dtString, d1, report))
                conn.commit()
                conn.close()

    # ==================== OPTIMIZED FACE RECOGNITION ====================
    def face_recog(self):
        # 1. Loading Database
        print("Loading Student Database...")
        student_dict = {}
        try:
            # Check your password here!
            conn = mysql.connector.connect(username='root', password='root', host='localhost',
                                           database='face_recognition', port=3306)
            cursor = conn.cursor()
            cursor.execute("select Student_ID, Name, Roll_No from student")
            data = cursor.fetchall()
            conn.close()

            for (sid, name, roll) in data:
                student_dict[str(sid)] = (name, roll)
        except Exception as es:
            messagebox.showerror("Error", f"Database Connection Failed: {str(es)}")
            return

        # 2. Helper Draw Function
        def draw_boundray(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                user_data = student_dict.get(str(id))

                if confidence > 77 and user_data is not None:
                    name = user_data[0]
                    roll = user_data[1]
                    cv2.putText(img, f"ID:{id}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name:{name}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Roll:{roll}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    self.mark_attendance(str(id), roll, name)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

            return img

        # 3. Main Video Loop
        faceCascade = cv2.CascadeClassifier(r"haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read(r"clf.xml")

        videoCap = cv2.VideoCapture(0)

        # --- LOGIC FIX 1: Create window explicitly ---
        window_name = "Face Detector"
        cv2.namedWindow(window_name)

        while True:
            ret, img = videoCap.read()
            if not ret: break

            # --- LOGIC FIX 2: Check for closure BEFORE updating the image ---
            try:
                if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
                    break
            except Exception:
                pass

            img = draw_boundray(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            cv2.imshow(window_name, img)

            if cv2.waitKey(1) == 27:  # ESC Key
                break

        videoCap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()