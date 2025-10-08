from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import pymysql
import cv2
import os
import numpy as np


class Train:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl=Label(self.root,text="TRAIN DATA SET",font=("algerian",35),bg="black",fg="white")
        title_lbl.place(x=0,y=0,width=1535,height=45)

        imgt = Image.open(r"images\0.png")
        imgt=imgt.resize((1535,325),Image.Resampling.LANCZOS)
        self.photoimgt=ImageTk.PhotoImage(imgt)

        f_lbl=Label(self.root,image=self.photoimgt)
        f_lbl.place(x=0,y=45,width=1535,height=325)

        b1_1=Button(self.root,text="T R A I N          D A T A",command=self.train_classifier,font=("algerian",30),bg="red",fg="white",cursor="hand2")
        b1_1.place(x=0,y=370,width=1535,height=50)

        imgb = Image.open(r"images\50.jpg")
        imgb=imgb.resize((1535,420),Image.Resampling.LANCZOS)
        self.photoimgb=ImageTk.PhotoImage(imgb)

        f_lbl=Label(self.root,image=self.photoimgb)
        f_lbl.place(x=0,y=420,width=1535,height=420)

    def train_classifier(self):
        data_dir=("data")
        path=[os.path.join(data_dir,file) for file in os.listdir(data_dir)]

        faces=[]
        ids=[]
        for image in path:
            img=Image.open(image).convert('L')            #GRAYSCALE IMAGE
            imageNp=np.array(img,'uint8')
            id=int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("TRAINING",imageNp)
            cv2.waitKey(1)==13
        ids=np.array(ids)

        #--------------TRAIN THE CLASSIFIER AND SAVE IT----------------------------------------
        clf1=cv2.face.LBPHFaceRecognizer_create()
        clf1.train(faces,ids)
        clf1.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("RESULT","TRAINING DATASET COMPLETED!!!!")


if __name__ == "__main__":
    root = Tk()
    obj=Train(root)
    root.mainloop()