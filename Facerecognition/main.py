from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
import tkinter
import os
from student import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance

class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        # BACKGROUND IMAGE
        img = Image.open(r"C:\Facerecognition\images\1.jpeg")
        img=img.resize((1600,900),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        bg_img=Label(self.root,image=self.photoimg)
        bg_img.place(x=0,y=0,width=1600,height=900)
        
        title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("algerian",35),bg="black",fg="white")
        title_lbl.place(x=0,y=0,width=1535,height=45)

        # STUDENT BUTTON
        img2 = Image.open(r"C:\Facerecognition\images\5.jpg")
        img2=img2.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        b1=Button(bg_img,image=self.photoimg2,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=100,width=220,height=220)

        b1_1=Button(bg_img,text="Student Details",command=self.student_details,font=("times new roman",20,"bold"),bg="black",fg="white",cursor="hand2")
        b1_1.place(x=200,y=320,width=220,height=40)

        
        # DETECT FACE BUTTON
        img3 = Image.open(r"C:\Facerecognition\images\6.png")
        img3=img3.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        b1=Button(bg_img,image=self.photoimg3,command=self.face_data,cursor="hand2")
        b1.place(x=655,y=100,width=220,height=220)

        b1_1=Button(bg_img,text="Face Detector",command=self.face_data,font=("times new roman",20,"bold"),bg="black",fg="white",cursor="hand2")
        b1_1.place(x=655,y=320,width=220,height=40)

        
        # ATTENDANCE FACE BUTTON
        img4 = Image.open(r"C:\Facerecognition\images\10.jpg")
        img4=img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        b1=Button(bg_img,image=self.photoimg4,command=self.attend_data,cursor="hand2")
        b1.place(x=1110,y=100,width=220,height=220)

        b1_1=Button(bg_img,text="Attendance Details",command=self.attend_data,font=("times new roman",18,"bold"),bg="black",fg="white",cursor="hand2")
        b1_1.place(x=1110,y=320,width=220,height=40)


        # TRAIN FACE BUTTON
        img5 = Image.open(r"C:\Facerecognition\images\7.jpg")
        img5=img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)

        b1=Button(bg_img,image=self.photoimg5,command=self.train_data,cursor="hand2")
        b1.place(x=420,y=450,width=220,height=220)

        b1_1=Button(bg_img,text="Train Data",command=self.train_data,font=("times new roman",20,"bold"),bg="black",fg="white",cursor="hand2")
        b1_1.place(x=420,y=670,width=220,height=40)


        # PHOTOS FACE BUTTON
        img6 = Image.open(r"C:\Facerecognition\images\11.jpg")
        img6=img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)

        b1=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.open_img)
        b1.place(x=880,y=450,width=220,height=220)

        b1_1=Button(bg_img,text="Photos",command=self.open_img,font=("times new roman",20,"bold"),bg="black",fg="white",cursor="hand2")
        b1_1.place(x=880,y=670,width=220,height=40)


        # EXIT
        b1_1=Button(bg_img,text="Exit",font=("algerian",20,"bold"),command=self.iexit,bg="red",fg="white",cursor="hand2")
        b1_1.place(x=1450,y=755,width=80,height=40)

    
    def open_img(self):
        os.startfile("data")

    def iexit(self):
        self.iexit=tkinter.messagebox.askyesno("FACE RECOGNITION","ARE YOU SURE TO EXIT THIS WINDOW",parent=self.root)
        if self.iexit >0:
            self.root.destroy()
        else:
            return


    # FUNCTION BUTTONS
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)

    def attend_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)


if __name__ == "__main__":
    root = Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()