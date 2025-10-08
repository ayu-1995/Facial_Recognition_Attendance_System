from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import pymysql
import cv2


class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #---------------------------------------VARIABLES----------------------------------------
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_name=StringVar()
        self.var_dob=StringVar()
        self.var_unir=StringVar()
        self.var_clgr=StringVar()
        self.var_gender=StringVar()
        self.var_bldgrp=StringVar()
        self.var_email=StringVar()
        self.var_phno=StringVar()
        self.var_add=StringVar()
        self.var_teacher=StringVar()
        self.var_photo=StringVar()

        # FIRST IMAGE
        img1 = Image.open(r"C:\Facerecognition\images\27.jfif")
        img1=img1.resize((510,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=0,y=0,width=510,height=130)

        # SECOND IMAGE
        img2 = Image.open(r"C:\Facerecognition\images\28.jpg")
        img2=img2.resize((510,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=510,y=0,width=510,height=130)

        # THIRD IMAGE
        img3 = Image.open(r"C:\Facerecognition\images\26.jpg")
        img3=img3.resize((515,130),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        f_lbl=Label(self.root,image=self.photoimg3)
        f_lbl.place(x=1020,y=0,width=515,height=130)

        # BACKGROUND IMAGE
        img = Image.open(r"C:\Facerecognition\images\1.jpeg")
        img=img.resize((1535,720),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        bg_img=Label(self.root,image=self.photoimg)
        bg_img.place(x=0,y=130,width=1535,height=720)
        
        title_lbl=Label(bg_img,text="STUDENT SYSTEM",font=("algerian",35),bg="black",fg="white")
        title_lbl.place(x=0,y=0,width=1535,height=45)

        main_frame= Frame(bg_img,bd=2)
        main_frame.place(x=15,y=52,width=1500,height=650)

        # LEFT LABEL FRAME
        Left_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT INFORMATION",font=("times new roman",15,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=620)

        imgl = Image.open(r"C:\Facerecognition\images\31.jpg")
        imgl=imgl.resize((720,150),Image.Resampling.LANCZOS)
        self.photoimgl=ImageTk.PhotoImage(imgl)

        f_lbl=Label(Left_frame,image=self.photoimgl)
        f_lbl.place(x=3,y=0,width=720,height=150)

      
        # COURSE STUDYING
        Current_course_frame = LabelFrame(Left_frame,bd=2,relief=RIDGE,text="Current Course Details",font=("times new roman",15,"bold"))
        Current_course_frame.place(x=5,y=155,width=717,height=120)

        #DEPARTMENT
        dep_label=Label(Current_course_frame,text="DEPARTMENT",font=("times new roman",10))
        dep_label.grid(row=0,column=0,padx=10,sticky=W)

        dep_combo=ttk.Combobox(Current_course_frame,textvariable=self.var_dep,font=("times new roman",10,"bold"),state="readonly")
        dep_combo["values"]=("Select Department","Computer Science","Information Technology","Civil","Mechanical","Electrical")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10)

        #COURSE
        course_label=Label(Current_course_frame,text="COURSE",font=("times new roman",10))
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo=ttk.Combobox(Current_course_frame,textvariable=self.var_course,font=("times new roman",10,"bold"),state="readonly")
        course_combo["values"]=("Select Course","BE","BTech","BBA","BCA","MTech","MBA")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        #YEAR
        year_label=Label(Current_course_frame,text="YEAR",font=("times new roman",10))
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo=ttk.Combobox(Current_course_frame,textvariable=self.var_year,font=("times new roman",10,"bold"),state="readonly")
        year_combo["values"]=("Select Year","1st","2nd","3rd","4th")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)
        
        # SEMESTER
        semester_label=Label(Current_course_frame,text="SEMESTER",font=("times new roman",10))
        semester_label.grid(row=1,column=2,padx=10,sticky=W)

        semester_combo=ttk.Combobox(Current_course_frame,textvariable=self.var_sem,font=("times new roman",10,"bold"),state="readonly")
        semester_combo["values"]=("Select Semester","1st","2nd")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)


        # STUDENT INFORMATION
        student_frame = LabelFrame(Left_frame,bd=2,relief=RIDGE,text="Student Information",font=("times new roman",15,"bold"))
        student_frame.place(x=5,y=285,width=717,height=300)

        # STUDENT NAME
        sdtname_label=Label(student_frame,text="STUDENT NAME",font=("times new roman",10))
        sdtname_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        sdtname_entry=ttk.Entry(student_frame,textvariable=self.var_name,width=30,font=("times new roman",10))
        sdtname_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        # DATE OF BIRTH
        dob_label=Label(student_frame,text="DATE OF BIRTH",font=("times new roman",10))
        dob_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        dob_entry=ttk.Entry(student_frame,textvariable=self.var_dob,width=20,font=("times new roman",10))
        dob_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        # UNIVERSITY ROLL NUMBER
        sdtid_label=Label(student_frame,text="UNIVERSITY ROLL NO.",font=("times new roman",10))
        sdtid_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        sdtid_entry=ttk.Entry(student_frame,textvariable=self.var_unir,width=20,font=("times new roman",10))
        sdtid_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        # COLLEGE ROLL NUMBER
        sdtroll_label=Label(student_frame,text="COLLEGE ROLL NO.",font=("times new roman",10))
        sdtroll_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        sdtroll_entry=ttk.Entry(student_frame,textvariable=self.var_clgr,width=20,font=("times new roman",10))
        sdtroll_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        # GENDER
        gender_label=Label(student_frame,text="GENDER",font=("times new roman",10))
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        gender_entry=ttk.Entry(student_frame,textvariable=self.var_gender,width=20,font=("times new roman",10))
        gender_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        # BLOOD GROUP
        bldgrp_label=Label(student_frame,text="BLOOD GROUP",font=("times new roman",10))
        bldgrp_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        bldgrp_entry=ttk.Entry(student_frame,textvariable=self.var_bldgrp,width=20,font=("times new roman",10))
        bldgrp_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        # EMAIL
        email_label=Label(student_frame,text="EMAIL",font=("times new roman",10))
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(student_frame,textvariable=self.var_email,width=20,font=("times new roman",10))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        # PHONE NUMBER
        phno_label=Label(student_frame,text="PHONE NUMBER",font=("times new roman",10))
        phno_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        phno_entry=ttk.Entry(student_frame,textvariable=self.var_phno,width=20,font=("times new roman",10))
        phno_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        # ADDRESS
        address_label=Label(student_frame,text="ADDRESS",font=("times new roman",10))
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        address_entry=ttk.Entry(student_frame,textvariable=self.var_add,width=30,font=("times new roman",10))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        # TEACHER NAME
        tcrnm_label=Label(student_frame,text="TEACHER NAME",font=("times new roman",10))
        tcrnm_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        tcrnm_entry=ttk.Entry(student_frame,textvariable=self.var_teacher,width=20,font=("times new roman",10))
        tcrnm_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)


        # RADIO BUTTONS
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(student_frame,variable=self.var_radio1,text="PHOTO SAMPLE TAKEN",value="YES")
        radiobtn1.grid(row=5,column=1)
 
        radiobtn2=ttk.Radiobutton(student_frame,variable=self.var_radio1,text="NO PHOTO SAMPLE",value="NO")
        radiobtn2.grid(row=5,column=2)


        # BUTTON FRAME
        btn_frame=Frame(student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=190,width=730,height=82)

        take_photo_btn=Button(btn_frame,text="TAKE PHOTO SAMPLE",command=self.generate_dataset,width=50,font=("times new roman",10),bg="gray",fg="black")
        take_photo_btn.grid(row=0,column=0)

        update_photo_btn=Button(btn_frame,text="UPDATE PHOTO SAMPLE",width=50,font=("times new roman",10),bg="gray",fg="black")
        update_photo_btn.grid(row=0,column=1)

        sv_btn=Button(btn_frame,text="SAVE",command=self.add_data,width=50,font=("times new roman",10),bg="green",fg="white")
        sv_btn.grid(row=1,column=0)

        update_btn=Button(btn_frame,text="UPDATE",command=self.update_data,width=50,font=("times new roman",10),bg="blue",fg="white")
        update_btn.grid(row=1,column=1)

        delete_btn=Button(btn_frame,text="DELETE",command=self.delete_data,width=50,font=("times new roman",10),bg="red",fg="white")
        delete_btn.grid(row=2,column=0)

        reset_btn=Button(btn_frame,text="RESET",command=self.reset_data,width=50,font=("times new roman",10),bg="black",fg="white")
        reset_btn.grid(row=2,column=1)

        










        # -------------------------------------RIGHT LABEL FRAME-------------------------------------------------------------------------------------------
        Right_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",15,"bold"))
        Right_frame.place(x=755,y=10,width=730,height=620)

        imgr = Image.open(r"C:\Facerecognition\images\20.jpg")
        imgr=imgr.resize((720,150),Image.Resampling.LANCZOS)
        self.photoimgr=ImageTk.PhotoImage(imgr)

        f_lbl=Label(Right_frame,image=self.photoimgr)
        f_lbl.place(x=3,y=0,width=720,height=150)

        # SEARCH SYSTEM
        search_frame = LabelFrame(Right_frame,bd=2,relief=RIDGE,text="Search System",font=("times new roman",15,"bold"))
        search_frame.place(x=5,y=155,width=717,height=80)

        search_label=Label(search_frame,text="SEARCH BY:",width=14,font=("times new roman",10),bg="black",fg="white")
        search_label.grid(row=0,column=0,padx=2,pady=5,sticky=W)

        search_combo=ttk.Combobox(search_frame,width=15,font=("times new roman",12,"bold"),state="readonly")
        search_combo["values"]=("Select","UNIVERSITY ROLL","DEPARTMENT","YEAR","NAME","COLLEGE ROLL",)
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=10)
        
        srch_entry=ttk.Entry(search_frame,width=20,font=("times new roman",12))
        srch_entry.grid(row=0,column=2,padx=4,sticky=W)

        srch_btn=Button(search_frame,text="SEARCH",width=18,font=("times new roman",10),bg="green",fg="white")
        srch_btn.grid(row=0,padx=4,column=3)

        shwall_btn=Button(search_frame,text="SHOW ALL",width=18,font=("times new roman",10),bg="blue",fg="white")
        shwall_btn.grid(row=0,column=4,padx=4)



        # TABLE FRAME
        table_frame = LabelFrame(Right_frame,bd=2,relief=RIDGE)
        table_frame.place(x=5,y=245,width=717,height=345)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,columns=("dep","course","year","sem","name","dob","unir","clgr","gender","bldgrp","email","phno","add","teacher","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep",text="DEPARTMENT")
        self.student_table.heading("course",text="COURSE")
        self.student_table.heading("year",text="YEAR")
        self.student_table.heading("sem",text="SEMESTER")
        self.student_table.heading("name",text="NAME")
        self.student_table.heading("dob",text="D.O.B.")
        self.student_table.heading("unir",text="UNIV. ROLL")
        self.student_table.heading("clgr",text="COLLEGE ROLL")
        self.student_table.heading("gender",text="GENDER")
        self.student_table.heading("bldgrp",text="BLOOD GRP")
        self.student_table.heading("email",text="EMAIL")
        self.student_table.heading("phno",text="PHONE NO.")
        self.student_table.heading("add",text="ADDRESS")
        self.student_table.heading("teacher",text="TEACHER")
        self.student_table.heading("photo",text="PHOTO SAMPLE STATUS")
        self.student_table["show"]="headings"

        self.student_table.column("dep",width=150)
        self.student_table.column("course",width=70)
        self.student_table.column("year",width=50)
        self.student_table.column("sem",width=70)
        self.student_table.column("name",width=150)
        self.student_table.column("dob",width=70)
        self.student_table.column("unir",width=100)
        self.student_table.column("clgr",width=100)
        self.student_table.column("gender",width=100)
        self.student_table.column("bldgrp",width=100)
        self.student_table.column("email",width=200)
        self.student_table.column("phno",width=100)
        self.student_table.column("add",width=150)
        self.student_table.column("teacher",width=150)
        self.student_table.column("photo",width=150)
    
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()


    # FUNCTION DECLARATION
    def add_data(self): 
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_unir.get=="":
            messagebox.showerror("ERROR","ALL FIELDS ARE REQUIRED",parent=self.root)
        else:
            try:
                conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("INSERT INTO student VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_sem.get(),
                    self.var_name.get(),
                    self.var_dob.get(),
                    self.var_unir.get(),
                    self.var_clgr.get(),
                    self.var_gender.get(),
                    self.var_bldgrp.get(),
                    self.var_email.get(),
                    self.var_phno.get(),
                    self.var_add.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get()

                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("SUCCESS","STUDENT DETAILS HAS BEEN ADDED SUCESSFULLY",parent=self.root)
            except Exception as es:
                messagebox.showerror("ERROR",f"DUE TO :{str(es)}",parent=self.root)


    #------------------------------------ FETCH DATA FROM DATABASE--------------------------------------------------
    def fetch_data(self):
        conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT * FROM student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()



    # --------------------------------------------------GET CURSOR--------------------------------------------------------
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        self.var_dep.set(data[0]),
        self.var_course.set(data[1]),
        self.var_year.set(data[2]),
        self.var_sem.set(data[3]),
        self.var_name.set(data[4]),
        self.var_dob.set(data[5]),
        self.var_unir.set(data[6]),
        self.var_clgr.set(data[7]),
        self.var_gender.set(data[8]),
        self.var_bldgrp.set(data[9]),
        self.var_email.set(data[10]),
        self.var_phno.set(data[11]),
        self.var_add.set(data[12]),
        self.var_teacher.set(data[13]),
        self.var_radio1.set(data[14])

    #-----------------------------------------------UPDATE FUNCTION----------------------------------------------
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_unir.get=="":
            messagebox.showerror("ERROR","ALL FIELDS ARE REQUIRED",parent=self.root)
        else:
            try:
                Upadate=messagebox.askyesno("UPDATE","DO YOU WANT TO UPDATE THIS STUDENT DETAILS ",parent=self.root)
                if Upadate>0:
                    conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
                    my_cursor=conn.cursor()
                    my_cursor.execute("UPDATE student SET dep=%s,course=%s,year=%s,sem=%s,name=%s,dob=%s,clgr=%s,gender=%s,bldgrp=%s,email=%s,phno=%s,addr=%s,teacher=%s,photo=%s WHERE unir=%s",(
                        
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sem.get(),
                        self.var_name.get(),
                        self.var_dob.get(),
                        self.var_clgr.get(),
                        self.var_gender.get(),
                        self.var_bldgrp.get(),
                        self.var_email.get(),
                        self.var_phno.get(),
                        self.var_add.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_unir.get()
                    ))
                else:
                    if not Upadate:
                        return
                messagebox.showinfo("SUCCESS","STUDENT DETAILS UPDATION SUCCESSFULLY COMPLETED",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("ERROR",f"DUE TO:{str(es)}",parent=self.root)


    # Delete Function
    def delete_data(self):
        if self.var_unir.get=="":
            messagebox.showerror("ERROR","STUDENT ID IS REQUIRED",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student delete","Do you want to delete this student",parent=self.root)
                if delete>0:
                    conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
                    my_cursor=conn.cursor()
                    sql="delete from student where unir=%s"
                    val=(self.var_unir.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
               
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("SUCCESS","STUDENT DETAILS DELETED SUCCESSFULLY COMPLETED",parent=self.root)
            except Exception as es:
                messagebox.showerror("ERROR",f"DUE TO:{str(es)}",parent=self.root)


    # --------------RESET FUNCTION-------------------------
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_sem.set("Select Semester")
        self.var_name.set("")
        self.var_dob.set("")
        self.var_unir.set("")
        self.var_clgr.set("")
        self.var_gender.set("")
        self.var_bldgrp.set("")
        self.var_email.set("")
        self.var_phno.set("")
        self.var_add.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")





    #-----------------------------------GENERATE DATA SET AND TAKE PHOTO------------------------------------------
    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_unir.get=="":
            messagebox.showerror("ERROR","ALL FIELDS ARE REQUIRED",parent=self.root)
        else:
            try:
                conn=pymysql.connect(user="root",password="toor",host="localhost",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("SELECT * FROM student")
                my_result=my_cursor.fetchall()
                id=0
                for x in my_result:
                    id+=1
                my_cursor.execute("UPDATE student SET dep=%s,course=%s,year=%s,sem=%s,name=%s,dob=%s,clgr=%s,gender=%s,bldgrp=%s,email=%s,phno=%s,addr=%s,teacher=%s,photo=%s WHERE unir=%s",(
                        
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sem.get(),
                        self.var_name.get(),
                        self.var_dob.get(),
                        self.var_clgr.get(),
                        self.var_gender.get(),
                        self.var_bldgrp.get(),
                        self.var_email.get(),
                        self.var_phno.get(),
                        self.var_add.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_unir.get()==id+1
                    ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                #----------------------------------LOAD PREDEFINED DATA ON FACE FRONTALS FROM OPENCV------------------------------------
                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    # SCALING FACTOR = 1.3                     MINIMUM NEIGHBOUR = 5
                    for (x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                
                #------------------------------0 IS USED IN VIDEOCAPTURE FOR WEB CAM, BUT TO USE CCTV USE 1----------------------------- 
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id+=1
                        face=cv2.resize(face_cropped(my_frame),(450,450))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        file_name= "data/user."+str(id)+"."+str(img_id)+".jpg"
                        cv2.imwrite(file_name,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("CROPPED FACE",face)

                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("RESULT","Generating data set completed!!!!!") 
            except Exception as es:
                messagebox.showerror("ERROR",f"DUE TO:{str(es)}",parent=self.root)













if __name__ == "__main__":
    root = Tk()
    obj=Student(root)
    root.mainloop()