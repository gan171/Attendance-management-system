import random
import os
import datetime
from tkinter import Tk, StringVar, Label, Frame, LabelFrame, Button, END, BOTH, X, Y, BOTTOM, RIGHT, W, RIDGE
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
from email_validator import validate_email, EmailNotValidError


class DatabaseConfig:
    """Centralized database configuration"""
    HOST = 'localhost'
    USER = 'root'
    PASSWORD = 'root'
    DATABASE = 'face_recognition'
    PORT = 3306


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Register Student")

        # Initialize variables
        self._init_variables()

        # Setup UI
        self._setup_ui()

    def _init_variables(self):
        """Initialize all StringVar variables"""
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_mob = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()
        self.var_searchTX = StringVar()
        self.var_search = StringVar()

    def _setup_ui(self):
        """Setup the user interface"""
        # Header and background images
        self._setup_images()

        # Create main frame
        bg_img = Label(self.root, bg="white")
        bg_img.place(x=0, y=130, width=1366, height=768)

        # Title section
        title_lb1 = Label(bg_img, text="Welcome to Student Panel",
                          font=("verdana", 30, "bold"), bg="white", fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Main frame
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=5, y=55, width=1355, height=510)

        # Setup left and right frames
        self._setup_left_frame(main_frame)
        self._setup_right_frame(main_frame)

    def _setup_images(self):
        """Load and setup header and background images"""
        try:
            # Note: Ensure this path exists or update it to a valid image path on your system
            img = Image.open(r"Images_GUI\pexels-the-happiest-face-)-866351.jpg")
            img = img.resize((1366, 130), Image.Resampling.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(img)
            f_lb1 = Label(self.root, image=self.photoimg)
            f_lb1.place(x=0, y=0, width=1366, height=130)
        except FileNotFoundError:
            print("Warning: Header image not found. Using default background.")

    def _setup_left_frame(self, parent):
        """Setup left frame with student details form"""
        left_frame = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                                text="Student Details", font=("verdana", 12, "bold"),
                                fg="navyblue")
        left_frame.place(x=10, y=10, width=660, height=480)

        # Current Course Frame
        self._setup_course_frame(left_frame)

        # Student Information Frame
        self._setup_student_info_frame(left_frame)

        # Button Frame
        self._setup_button_frame(left_frame)

    def _setup_course_frame(self, parent):
        """Setup current course selection frame"""
        current_course_frame = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                                          text="Current Course",
                                          font=("verdana", 12, "bold"), fg="navyblue")
        current_course_frame.place(x=10, y=5, width=635, height=150)

        # Department
        Label(current_course_frame, text="Department", font=("verdana", 12, "bold"),
              bg="white", fg="navyblue").grid(row=0, column=0, padx=5, pady=15)

        dep_combo = ttk.Combobox(current_course_frame, textvariable=self.var_dep,
                                 width=15, font=("verdana", 12, "bold"), state="readonly")
        dep_combo["values"] = ("Select Department", "CS", "IT", "STATS", "PHY", "MATH", "CHEM")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=5, pady=15, sticky=W)

        # Course
        Label(current_course_frame, text="Course", font=("verdana", 12, "bold"),
              bg="white", fg="navyblue").grid(row=0, column=2, padx=5, pady=15)

        cou_combo = ttk.Combobox(current_course_frame, textvariable=self.var_course,
                                 width=15, font=("verdana", 12, "bold"), state="readonly")
        cou_combo["values"] = ("Select Course", "FY", "SY", "TY")
        cou_combo.current(0)
        cou_combo.grid(row=0, column=3, padx=5, pady=15, sticky=W)

        # Year
        Label(current_course_frame, text="Year", font=("verdana", 12, "bold"),
              bg="white", fg="navyblue").grid(row=1, column=0, padx=5, sticky=W)

        year_combo = ttk.Combobox(current_course_frame, textvariable=self.var_year,
                                  width=15, font=("verdana", 12, "bold"), state="readonly")
        year_combo["values"] = ("Select Year", "2020-23", "2021-24", "2022-25",
                                "2023-26", "2024-27")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=5, pady=15, sticky=W)

        # Semester
        Label(current_course_frame, text="Semester", font=("verdana", 12, "bold"),
              bg="white", fg="navyblue").grid(row=1, column=2, padx=5, sticky=W)

        sem_combo = ttk.Combobox(current_course_frame, textvariable=self.var_semester,
                                 width=15, font=("verdana", 12, "bold"), state="readonly")
        sem_combo["values"] = ("Select Semester", "Semester-1", "Semester-2",
                               "Semester-3", "Semester-4", "Semester-5", "Semester-6")
        sem_combo.current(0)
        sem_combo.grid(row=1, column=3, padx=5, pady=15, sticky=W)

    def _setup_student_info_frame(self, parent):
        """Setup student information input frame"""
        class_Student_frame = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                                         text="Class Student Information",
                                         font=("verdana", 12, "bold"), fg="navyblue")
        class_Student_frame.place(x=10, y=160, width=635, height=230)

        # Student ID
        Label(class_Student_frame, text="Std-ID:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=0, column=0, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_std_id, width=15,
                  font=("verdana", 12, "bold")).grid(row=0, column=1, padx=5, pady=5, sticky=W)

        # Student Name
        Label(class_Student_frame, text="Std-Name:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=0, column=2, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_std_name, width=15,
                  font=("verdana", 12, "bold")).grid(row=0, column=3, padx=5, pady=5, sticky=W)

        # Division
        Label(class_Student_frame, text="Class Division:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=1, column=0, padx=5, pady=5, sticky=W)
        div_combo = ttk.Combobox(class_Student_frame, textvariable=self.var_div,
                                 width=13, font=("verdana", 12, "bold"), state="readonly")
        div_combo["values"] = ("Morning", "Evening")
        div_combo.current(0)
        div_combo.grid(row=1, column=1, padx=5, pady=5, sticky=W)

        # Roll No
        Label(class_Student_frame, text="Roll-No:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=1, column=2, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_roll, width=15,
                  font=("verdana", 12, "bold")).grid(row=1, column=3, padx=5, pady=5, sticky=W)

        # Gender
        Label(class_Student_frame, text="Gender:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=2, column=0, padx=5, pady=5, sticky=W)
        gender_combo = ttk.Combobox(class_Student_frame, textvariable=self.var_gender,
                                    width=13, font=("verdana", 12, "bold"), state="readonly")
        gender_combo["values"] = ("Male", "Female", "Others")
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=5, pady=5, sticky=W)

        # Date of Birth
        Label(class_Student_frame, text="DOB:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=2, column=2, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_dob, width=15,
                  font=("verdana", 12, "bold")).grid(row=2, column=3, padx=5, pady=5, sticky=W)

        # Email
        Label(class_Student_frame, text="Email:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=3, column=0, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_email, width=15,
                  font=("verdana", 12, "bold")).grid(row=3, column=1, padx=5, pady=5, sticky=W)

        # Mobile Number
        Label(class_Student_frame, text="Mob-No:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=3, column=2, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_mob, width=15,
                  font=("verdana", 12, "bold")).grid(row=3, column=3, padx=5, pady=5, sticky=W)

        # Address
        Label(class_Student_frame, text="Address:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=4, column=0, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_address, width=15,
                  font=("verdana", 12, "bold")).grid(row=4, column=1, padx=5, pady=5, sticky=W)

        # Teacher Name
        Label(class_Student_frame, text="Tutor Name:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=4, column=2, padx=5, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_teacher, width=15,
                  font=("verdana", 12, "bold")).grid(row=4, column=3, padx=5, pady=5, sticky=W)

        # Radio Button
        ttk.Radiobutton(class_Student_frame, text="Photo Sample Taken",
                        variable=self.var_radio1, value="Yes").grid(row=5, column=0,
                                                                    padx=5, pady=5, sticky=W)

    def _setup_button_frame(self, parent):
        """Setup action buttons frame"""
        btn_frame = Frame(parent, bd=2, bg="white", relief=RIDGE)
        btn_frame.place(x=10, y=390, width=635, height=60)

        buttons = [
            ("Save", self.add_data, 0),
            ("Update", self.update_data, 1),
            ("Delete", self.delete_data, 2),
            ("Reset", self.reset_data, 3),
            ("Take Pic", self.generate_dataset, 4)
        ]

        for text, command, col in buttons:
            width = 9 if text == "Take Pic" else 7
            Button(btn_frame, command=command, text=text, width=width,
                   font=("verdana", 12, "bold"), fg="white", bg="navyblue").grid(
                row=0, column=col, padx=5, pady=10, sticky=W)

    def _setup_right_frame(self, parent):
        """Setup right frame with search and table"""
        right_frame = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                                 text="Student Details", font=("verdana", 12, "bold"),
                                 fg="navyblue")
        right_frame.place(x=680, y=10, width=660, height=480)

        # Search Frame
        self._setup_search_frame(right_frame)

        # Table Frame
        self._setup_table_frame(right_frame)

    def _setup_search_frame(self, parent):
        """Setup search functionality frame"""
        search_frame = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                                  text="Search System", font=("verdana", 12, "bold"),
                                  fg="navyblue")
        search_frame.place(x=10, y=5, width=635, height=80)

        Label(search_frame, text="Search:", font=("verdana", 12, "bold"),
              fg="navyblue", bg="white").grid(row=0, column=0, padx=5, pady=5, sticky=W)

        search_combo = ttk.Combobox(search_frame, textvariable=self.var_searchTX,
                                    width=12, font=("verdana", 12, "bold"), state="readonly")
        search_combo["values"] = ("Select", "Roll-No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, pady=15, sticky=W)

        ttk.Entry(search_frame, textvariable=self.var_search, width=12,
                  font=("verdana", 12, "bold")).grid(row=0, column=2, padx=5, pady=5, sticky=W)

        Button(search_frame, command=self.search_data, text="Search", width=9,
               font=("verdana", 12, "bold"), fg="white", bg="navyblue").grid(
            row=0, column=3, padx=5, pady=10, sticky=W)

        Button(search_frame, command=self.fetch_data, text="Show All", width=8,
               font=("verdana", 12, "bold"), fg="white", bg="navyblue").grid(
            row=0, column=4, padx=5, pady=10, sticky=W)

    def _setup_table_frame(self, parent):
        """Setup data table frame"""
        table_frame = Frame(parent, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=90, width=635, height=360)

        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")

        columns = ("ID", "Name", "Dep", "Course", "Year", "Sem", "Div", "Gender",
                   "DOB", "Mob-No", "Address", "Roll-No", "Email", "Teacher", "Photo")

        self.student_table = ttk.Treeview(table_frame, column=columns,
                                          xscrollcommand=scroll_x.set,
                                          yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # Setup headings
        heading_map = {
            "ID": "StudentID", "Name": "Name", "Dep": "Department",
            "Course": "Course", "Year": "Year", "Sem": "Semester",
            "Div": "Division", "Gender": "Gender", "DOB": "DOB",
            "Mob-No": "Mob-No", "Address": "Address", "Roll-No": "Roll-No",
            "Email": "Email", "Teacher": "Teacher", "Photo": "PhotoSample"
        }

        for col, heading in heading_map.items():
            self.student_table.heading(col, text=heading)
            self.student_table.column(col, width=100)

        self.student_table["show"] = "headings"
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)

        # Load initial data
        self.fetch_data()

    def get_db_connection(self):
        """Create and return a database connection"""
        try:
            return mysql.connector.connect(
                username=DatabaseConfig.USER,
                password=DatabaseConfig.PASSWORD,
                host=DatabaseConfig.HOST,
                database=DatabaseConfig.DATABASE,
                port=DatabaseConfig.PORT
            )
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",
                                 f"Failed to connect to database: {err}",
                                 parent=self.root)
            return None

    def validate_inputs(self):
        """Validate user inputs"""
        if not self.var_std_id.get().strip():
            messagebox.showerror("Error", "Student ID is required!", parent=self.root)
            return False

        if not self.var_std_name.get().strip():
            messagebox.showerror("Error", "Student Name is required!", parent=self.root)
            return False

        if self.var_dep.get() == "Select Department":
            messagebox.showerror("Error", "Please select a department!", parent=self.root)
            return False

        # Validate email if provided
        if self.var_email.get().strip():
            try:
                validate_email(self.var_email.get())
            except EmailNotValidError:
                messagebox.showerror("Error", "Invalid email address!", parent=self.root)
                return False

        # Validate mobile number if provided
        if self.var_mob.get().strip():
            if not self.var_mob.get().isdigit() or len(self.var_mob.get()) != 10:
                messagebox.showerror("Error",
                                     "Mobile number must be 10 digits!",
                                     parent=self.root)
                return False

        return True

    def add_data(self):
        """Add new student record to database"""
        if not self.validate_inputs():
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            mycursor = conn.cursor()

            # Check if student ID already exists
            mycursor.execute("SELECT Student_ID FROM student WHERE Student_ID=%s",
                             (self.var_std_id.get(),))
            if mycursor.fetchone():
                messagebox.showerror("Error",
                                     "Student ID already exists!",
                                     parent=self.root)
                return

            mycursor.execute(
                """INSERT INTO student
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (
                    self.var_std_id.get(),
                    self.var_std_name.get(),
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_div.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_mob.get(),
                    self.var_address.get(),
                    self.var_roll.get(),
                    self.var_email.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get()
                ))

            conn.commit()
            self.fetch_data()
            self.reset_data()
            messagebox.showinfo("Success", "Student record saved successfully!",
                                parent=self.root)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}", parent=self.root)
        finally:
            conn.close()

    def fetch_data(self):
        """Fetch all student records from database"""
        conn = self.get_db_connection()
        if not conn:
            return

        try:
            mycursor = conn.cursor()
            mycursor.execute("SELECT * FROM student")
            data = mycursor.fetchall()

            # Clear existing data
            self.student_table.delete(*self.student_table.get_children())

            # Insert new data
            for row in data:
                self.student_table.insert("", END, values=row)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to fetch data: {err}",
                                 parent=self.root)
        finally:
            conn.close()

    def get_cursor(self, event=""):
        """Get selected row data and populate form fields"""
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content.get("values", [])

        if len(data) > 0:
            self.var_std_id.set(data[0])
            self.var_std_name.set(data[1])
            self.var_dep.set(data[2])
            self.var_course.set(data[3])
            self.var_year.set(data[4])
            self.var_semester.set(data[5])
            self.var_div.set(data[6])
            self.var_gender.set(data[7])
            self.var_dob.set(data[8])
            self.var_mob.set(data[9])
            self.var_address.set(data[10])
            self.var_roll.set(data[11])
            self.var_email.set(data[12])
            self.var_teacher.set(data[13])
            self.var_radio1.set(data[14])

    def update_data(self):
        """Update existing student record"""
        if not self.validate_inputs():
            return

        update = messagebox.askyesno("Update",
                                     "Do you want to update this student's details?",
                                     parent=self.root)
        if not update:
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            mycursor = conn.cursor()
            mycursor.execute(
                """UPDATE student
                   SET Name=%s,
                       Department=%s,
                       Course=%s,
                       Year=%s,
                       Semester=%s,
                       Division=%s,
                       Gender=%s,
                       DOB=%s,
                       Mobile_No=%s,
                       Address=%s,
                       Roll_No=%s,
                       Email=%s,
                       Teacher_Name=%s,
                       PhotoSample=%s
                   WHERE Student_ID = %s""",
                (
                    self.var_std_name.get(),
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_div.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_mob.get(),
                    self.var_address.get(),
                    self.var_roll.get(),
                    self.var_email.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get()
                ))

            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Student record updated successfully!",
                                parent=self.root)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to update: {err}",
                                 parent=self.root)
        finally:
            conn.close()

    def delete_data(self):
        """Delete student record and associated photos"""
        if not self.var_std_id.get():
            messagebox.showerror("Error", "Please select a student to delete!",
                                 parent=self.root)
            return

        delete = messagebox.askyesno("Delete",
                                     "Do you want to delete this student record?\n"
                                     "This action cannot be undone!",
                                     parent=self.root)
        if not delete:
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            mycursor = conn.cursor()

            # Delete attendance records first (foreign key constraint)
            mycursor.execute("DELETE FROM stdattendance WHERE std_id=%s",
                             (self.var_std_id.get(),))

            # Delete student record
            mycursor.execute("DELETE FROM student WHERE Student_ID=%s",
                             (self.var_std_id.get(),))

            conn.commit()

            # Delete associated photos
            self._delete_student_photos(self.var_std_id.get())

            self.fetch_data()
            self.reset_data()
            messagebox.showinfo("Success", "Student record deleted successfully!",
                                parent=self.root)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to delete: {err}",
                                 parent=self.root)
        finally:
            conn.close()

    def _delete_student_photos(self, student_id):
        """Delete all photos associated with a student"""
        data_dir = "data_img"
        if not os.path.exists(data_dir):
            return

        for filename in os.listdir(data_dir):
            if f".{student_id}." in filename:
                try:
                    os.remove(os.path.join(data_dir, filename))
                except OSError as e:
                    print(f"Error deleting file {filename}: {e}")

    def reset_data(self):
        """Reset all form fields to default values"""
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_div.set("Morning")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_mob.set("")
        self.var_address.set("")
        self.var_roll.set("")
        self.var_email.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    def search_data(self):
        """Search for student by roll number"""
        if not self.var_search.get() or self.var_searchTX.get() == "Select":
            messagebox.showerror("Error",
                                 "Please select search criteria and enter search value!",
                                 parent=self.root)
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            mycursor = conn.cursor()
            # Using parameterized query to prevent SQL injection
            mycursor.execute(
                """SELECT Student_ID,
                          Name,
                          Department,
                          Course, Year, Semester, Division, Gender, DOB, Mobile_No, Address, Roll_No, Email, Teacher_Name, PhotoSample
                   FROM student
                   WHERE Roll_No=%s""",
                (self.var_search.get(),))

            rows = mycursor.fetchall()

            # Clear existing data
            self.student_table.delete(*self.student_table.get_children())

            if rows:
                for row in rows:
                    self.student_table.insert("", END, values=row)
            else:
                messagebox.showinfo("Not Found", "No student found with that roll number!",
                                    parent=self.root)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Search failed: {err}", parent=self.root)
        finally:
            conn.close()

    def generate_dataset(self):
        """Generate face dataset for student using webcam"""
        if not self.validate_inputs():
            return

        conn = self.get_db_connection()
        if not conn:
            return

        try:
            # Update student record
            mycursor = conn.cursor()
            mycursor.execute(
                """UPDATE student
                   SET Name=%s,
                       Department=%s,
                       Course=%s,
                       Year=%s,
                       Semester=%s,
                       Division=%s,
                       Gender=%s,
                       DOB=%s,
                       Mobile_No=%s,
                       Address=%s,
                       Roll_No=%s,
                       Email=%s,
                       Teacher_Name=%s,
                       PhotoSample=%s
                   WHERE Student_ID = %s""",
                (
                    self.var_std_name.get(),
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_div.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_mob.get(),
                    self.var_address.get(),
                    self.var_roll.get(),
                    self.var_email.get(),
                    self.var_teacher.get(),
                    "Yes",
                    self.var_std_id.get()
                ))
            conn.commit()
            self.fetch_data()

            # Capture face images
            self._capture_face_images()

            self.reset_data()
            messagebox.showinfo("Success",
                                "Face dataset generated successfully!",
                                parent=self.root)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to generate dataset: {err}",
                                 parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Camera error: {e}", parent=self.root)
        finally:
            conn.close()

    def _capture_face_images(self):
        """Capture face images using webcam"""
        # Create data directory if it doesn't exist
        os.makedirs("data_img", exist_ok=True)

        # Load face classifier
        # Ensure this XML file is in your working directory
        face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        if face_classifier.empty():
            messagebox.showerror("Error",
                                 "Could not load face detection model! Please ensure haarcascade_frontalface_default.xml is in the folder.",
                                 parent=self.root)
            return

        def face_cropped(img):
            """Detect and crop face from image"""
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

            if len(faces) == 0:
                return None

            for (x, y, w, h) in faces:
                return img[y:y + h, x:x + w]
            return None

        # Open webcam
        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            messagebox.showerror("Error", "Could not access webcam!", parent=self.root)
            return

        img_id = 0
        max_images = 100

        try:
            while True:
                ret, frame = cap.read()

                if not ret:
                    break

                face = face_cropped(frame)

                if face is not None:
                    img_id += 1

                    # Resize and convert to grayscale
                    face_resized = cv2.resize(face, (200, 200))
                    face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)

                    # Save image
                    file_path = os.path.join("data_img",
                                             f"student.{self.var_std_id.get()}.{img_id}.jpg")
                    cv2.imwrite(file_path, face_gray)

                    # Display progress
                    cv2.putText(face_gray, f"{img_id}/{max_images}",
                                (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                                0.8, (255, 255, 255), 2)
                    cv2.imshow("Capturing Face Dataset - Press Enter to Stop", face_gray)

                # Stop if Enter is pressed or max images captured
                if cv2.waitKey(1) == 13 or img_id >= max_images:
                    break

        finally:
            cap.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()