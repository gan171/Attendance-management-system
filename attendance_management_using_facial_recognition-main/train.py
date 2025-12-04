from sys import path
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import mysql.connector
import cv2
import numpy as np
from tkinter import messagebox


class Train:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Train Panel")

        # This part is image labels setting start 
        img = Image.open(r"Images_GUI\banner.jpg")
        img = img.resize((1366, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        bg1 = Image.open(r"Images_GUI\t_bg1.jpg")
        bg1 = bg1.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        title_lb1 = Label(bg_img, text="Welcome to Training Panel", font=("verdana", 30, "bold"), bg="white",
                          fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Buttons
        std_img_btn = Image.open(r"Images_GUI\t_btn1.png")
        std_img_btn = std_img_btn.resize((180, 180), Image.Resampling.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)

        std_b1 = Button(bg_img, command=self.train_classifier, image=self.std_img1, cursor="hand2")
        std_b1.place(x=600, y=170, width=180, height=180)

        std_b1_1 = Button(bg_img, command=self.train_classifier, text="Train Dataset", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="navyblue")
        std_b1_1.place(x=600, y=350, width=180, height=45)

    # ================== Create Function of Training ===================
    def train_classifier(self):
        data_dir = "data_img"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            try:
                # Skip hidden files like Thumbs.db
                file_name = os.path.split(image)[1]
                if file_name == "Thumbs.db":
                    continue

                img = Image.open(image).convert('L')  # convert to gray scale
                imageNp = np.array(img, 'uint8')

                # --- FIX: Robust ID Extraction ---
                # Expected format: student.ID.Count.jpg
                parts = file_name.split('.')

                # We verify if we have enough parts AND if the ID slot is actually a number
                if len(parts) >= 3 and parts[1].isdigit():
                    id = int(parts[1])

                    faces.append(imageNp)
                    ids.append(id)
                    cv2.imshow("Training", imageNp)
                    cv2.waitKey(1)
                else:
                    print(f"Skipping Bad File: {file_name}")
            except Exception as e:
                print(f"Error processing {image}: {e}")

        ids = np.array(ids)

        # ================= Train Classifier =============
        if len(faces) > 0:
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            clf.write("clf.xml")
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Training Dataset Completed!", parent=self.root)
        else:
            cv2.destroyAllWindows()
            messagebox.showerror("Error", "No valid images found to train!", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()