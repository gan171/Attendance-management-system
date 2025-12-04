from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
# Note: We avoid importing main.py directly here to prevent circular loops
# You can add logic to launch main.py if needed

class Login:
    def __init__(self,root):
        self.root=root
        self.root.title("Login System")
        self.root.geometry("1199x600+100+50")

        # Variables
        self.var_email=StringVar()
        self.var_pwd=StringVar()

        # Background Image
        # Make sure this path exists or remove these lines if image is missing
        try:
            self.bg_img=Image.open(r"Images_GUI\loginBg.jpg")
            self.bg_img=self.bg_img.resize((1199,600),Image.Resampling.LANCZOS)
            self.bg_img=ImageTk.PhotoImage(self.bg_img)
            lbl_bg=Label(self.root,image=self.bg_img)
            lbl_bg.place(x=0,y=0,relwidth=1,relheight=1)
        except:
            self.root.configure(bg="white")

        # Login Frame
        frame=Frame(self.root,bg="white")
        frame.place(x=330,y=150,width=800,height=400)

        img_label=Label(frame,text="Login Here",font=("times new roman",30,"bold"),fg="#08A3D2",bg="white")
        img_label.place(x=40,y=20)

        # Email
        lbl_user=Label(frame,text="Email Address",font=("times new roman",15,"bold"),fg="gray",bg="white")
        lbl_user.place(x=40,y=120)
        self.txt_user=Entry(frame,textvariable=self.var_email,font=("times new roman",15),bg="lightgray")
        self.txt_user.place(x=40,y=150,width=350,height=35)

        # Password
        lbl_pass=Label(frame,text="Password",font=("times new roman",15,"bold"),fg="gray",bg="white")
        lbl_pass.place(x=40,y=210)
        self.txt_pass=Entry(frame,textvariable=self.var_pwd,font=("times new roman",15),bg="lightgray",show="*")
        self.txt_pass.place(x=40,y=240,width=350,height=35)

        # Buttons
        loginbtn=Button(frame,command=self.login,text="Login Now",bg="#08A3D2",fg="white",font=("times new roman",15,"bold"),cursor="hand2")
        loginbtn.place(x=40,y=320,width=180,height=40)

        # Register Button (optional, can link back to Register)
        # regbtn=Button(frame,text="Register New Account",bg="#08A3D2",fg="white",font=("times new roman",10,"bold"),cursor="hand2")
        # regbtn.place(x=240,y=320,width=180,height=40)

    def login(self):
        if self.var_email.get()=="" or self.var_pwd.get()=="":
            messagebox.showerror("Error","All fields are required")
        else:
            try:
                # UPDATE PASSWORD HERE
                conn = mysql.connector.connect(username='root', password='YOUR_NEW_PASSWORD',host='localhost',database='face_recognition',port=3306)
                mycursor = conn.cursor()
                mycursor.execute("select * from regteach where email=%s and password=%s",(
                    self.var_email.get(),
                    self.var_pwd.get()
                ))
                row=mycursor.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Username or Password")
                else:
                    messagebox.showinfo("Success","Welcome!")
                    # Here you can launch the main window
                    # import main
                    # main.main()
                    self.root.destroy()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due to: {str(es)}")

if __name__ == "__main__":
    root=Tk()
    obj=Login(root)
    root.mainloop()