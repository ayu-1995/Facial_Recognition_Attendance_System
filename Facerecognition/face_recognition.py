from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
from time import strftime
from datetime import datetime
import pymysql
import cv2
import os
import numpy as np


class Face_Recognition:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl=Label(self.root,text="FACE RECOGNITION",font=("algerian",35),bg="black",fg="white")
        title_lbl.place(x=0,y=0,width=1535,height=45)

        imgl = Image.open(r"images\7.jpg")
        imgl=imgl.resize((700,800),Image.Resampling.LANCZOS)
        self.photoimgl=ImageTk.PhotoImage(imgl)

        f_lbl=Label(self.root,image=self.photoimgl)
        f_lbl.place(x=0,y=45,width=700,height=800)

        imgr = Image.open(r"images\7.webp")
        imgr=imgr.resize((835,800),Image.Resampling.LANCZOS)
        self.photoimgr=ImageTk.PhotoImage(imgr)

        f_lbl=Label(self.root,image=self.photoimgr)
        f_lbl.place(x=700,y=45,width=835,height=800)

        b1_1=Button(f_lbl,text="FACE RECOGNITION",command=self.face_recog,font=("times new roman",13,"bold"),bg="DARKGREEN",fg="white",cursor="hand2")
        b1_1.place(x=315,y=705,width=200,height=50)


    #----------------------------------------Attendance Sheet---------------------------------------
    def mark_attendance(self,u,r,n,d):
        with open("Attend.csv","r+",newline="\n") as f:
            myDataList=f.readlines()
            name_list=[]
            for line in myDataList:
                entry=line.split((","))
                name_list.append(entry[0])
            if((u not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dt=now.strftime("%H:%M:%S")
                f.writelines(f"\n{u},{r},{n},{d},{dt},{d1},Present")


    #--------------------------FACE RECOGNITION--------------------------
    def face_recog(self):
        def draw_boundary(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)

            coord=[]

            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predic=clf.predict(gray_image[y:y+h,x:x+w])
                confidence=int((100*(1-predic/300)))

                conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
                my_cursor=conn.cursor()

                my_cursor.execute("SELECT name FROM student WHERE unir="+str(id))
                n=my_cursor.fetchone()
                n="+".join(n)
                
                my_cursor.execute("SELECT clgr FROM student WHERE unir="+str(id))
                r=my_cursor.fetchone()
                r="+".join(r)
                
                my_cursor.execute("SELECT dep FROM student WHERE unir="+str(id))
                d=my_cursor.fetchone()
                d="+".join(d)

                my_cursor.execute("SELECT unir FROM student WHERE unir="+str(id))
                u=my_cursor.fetchone()
                u="+".join(u)

                if confidence>77:
                    cv2.putText(img,f"University Roll:{u}",(x,y-75),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"College Roll:{r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Student Name:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(u,r,n,d)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"UNKNOWN FACE",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    
                coord=[x,y,w,h]

            return coord
        
        def recognize(img,clf,faceCascade):
            coord=draw_boundary(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img
        
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap=cv2.VideoCapture(0)

        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("WELCOME TO FACE RECOGNITION",img)

            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()



if __name__ == "__main__":
    root = Tk()
    obj=Face_Recognition(root)
    root.mainloop()