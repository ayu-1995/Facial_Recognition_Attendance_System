from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import pymysql
import cv2
import os
import csv
from tkinter import filedialog

mydata = []
class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #---------------------------------------VARIABLES----------------------------------------
        self.var_unir=StringVar()
        self.var_clgr=StringVar()
        self.var_name=StringVar()
        self.var_dep=StringVar()
        self.var_time=StringVar()
        self.var_date=StringVar()
        self.var_attendance=StringVar()
        

        # FIRST IMAGE
        img1 = Image.open(r"C:\Facerecognition\images\20.jpg")
        img1=img1.resize((750,200),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=0,y=0,width=750,height=200)

        # SECOND IMAGE
        img2 = Image.open(r"C:\Facerecognition\images\21.jfif")
        img2=img2.resize((787,200),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=750,y=0,width=787,height=200)

        # BACKGROUND IMAGE
        img = Image.open(r"C:\Facerecognition\images\1.jpeg")
        img=img.resize((1535,720),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        bg_img=Label(self.root,image=self.photoimg)
        bg_img.place(x=0,y=200,width=1535,height=650)

        title_lbl=Label(bg_img,text="ATTENDANCE SYSTEM",font=("algerian",35),bg="black",fg="white")
        title_lbl.place(x=0,y=0,width=1535,height=45)

        main_frame= Frame(bg_img,bd=2)
        main_frame.place(x=15,y=52,width=1500,height=580)

        # LEFT LABEL FRAME
        Left_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT ATTENDANCE INFORMATION",font=("times new roman",15,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=550)

        imgl = Image.open(r"C:\Facerecognition\images\31.jpg")
        imgl=imgl.resize((720,200),Image.Resampling.LANCZOS)
        self.photoimgl=ImageTk.PhotoImage(imgl)

        f_lbl=Label(Left_frame,image=self.photoimgl)
        f_lbl.place(x=3,y=0,width=720,height=200)

        inside_frame= Frame(Left_frame,bd=2,relief=RIDGE)
        inside_frame.place(x=7,y=210,width=710,height=300)

        #----------------------------LABEL ENTRIES-------------------------------------------
        # UNIVERSITY ROLL NUMBER
        sdtid_label=Label(inside_frame,text="UNIVERSITY ROLL NO.",font=("times new roman",10))
        sdtid_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        sdtid_entry=ttk.Entry(inside_frame,textvariable=self.var_unir,width=20,font=("times new roman",10))
        sdtid_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        # COLLEGE ROLL NUMBER
        sdtroll_label=Label(inside_frame,text="COLLEGE ROLL NO.",font=("times new roman",10))
        sdtroll_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        sdtroll_entry=ttk.Entry(inside_frame,textvariable=self.var_clgr,width=20,font=("times new roman",10))
        sdtroll_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        # STUDENT NAME
        sdtname_label=Label(inside_frame,text="STUDENT NAME",font=("times new roman",10))
        sdtname_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        sdtname_entry=ttk.Entry(inside_frame,textvariable=self.var_name,width=30,font=("times new roman",10))
        sdtname_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #DEPARTMENT
        dep_label=Label(inside_frame,text="DEPARTMENT",font=("times new roman",10))
        dep_label.grid(row=2,column=2,padx=10,sticky=W)

        dep_entry=ttk.Entry(inside_frame,textvariable=self.var_dep,width=30,font=("times new roman",10))
        dep_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        # TIME
        time_label=Label(inside_frame,text="TIME",font=("times new roman",10))
        time_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        time_entry=ttk.Entry(inside_frame,textvariable=self.var_time,width=30,font=("times new roman",10))
        time_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        #DATE
        date_label=Label(inside_frame,text="DATE",font=("times new roman",10))
        date_label.grid(row=3,column=2,padx=10,sticky=W)

        date_entry=ttk.Entry(inside_frame,textvariable=self.var_date,width=30,font=("times new roman",10))
        date_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        #ATTENDANCE
        atten_label=Label(inside_frame,text="ATTENDANCE",font=("times new roman",10))
        atten_label.grid(row=4,column=0,padx=10,sticky=W)

        self.atten_combo=ttk.Combobox(inside_frame,textvariable=self.var_attendance,font=("times new roman",10,"bold"),state="readonly")
        self.atten_combo["values"]=("Status","Present","Absent")
        self.atten_combo.current(0)
        self.atten_combo.grid(row=4,column=1,padx=2,pady=10)

        # BUTTON FRAME
        btn_frame=Frame(inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=180,width=730,height=55)

        import_btn=Button(btn_frame,text="IMPORT CSV",command=self.importcsv,width=50,font=("times new roman",10),bg="blue",fg="white")
        import_btn.grid(row=0,column=0)

        export_btn=Button(btn_frame,text="EXPORT CSV",width=50,command=self.exportcsv,font=("times new roman",10),bg="green",fg="white")
        export_btn.grid(row=0,column=1)

        update_btn=Button(btn_frame,text="UPDATE",width=50,font=("times new roman",10),bg="green",fg="white")
        update_btn.grid(row=1,column=0)

        reset_btn=Button(btn_frame,text="RESET",command=self.reset_data,width=50,font=("times new roman",10),bg="blue",fg="white")
        reset_btn.grid(row=1,column=1)







        # -------------------------------------RIGHT LABEL FRAME-------------------------------------------------------------------------------------------
        Right_frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="ATTENDANCE DETAILS",font=("times new roman",15,"bold"))
        Right_frame.place(x=755,y=10,width=730,height=550)

        tbl_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        tbl_frame.place(x=3,y=0,width=720,height=510)

        # SCROLL BAR
        scroll_x=ttk.Scrollbar(tbl_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(tbl_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(tbl_frame,columns=("unir","clgr","name","dep","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("unir",text="UNIV. ROLL")
        self.AttendanceReportTable.heading("clgr",text="COLLEGE ROLL")
        self.AttendanceReportTable.heading("name",text="NAME")
        self.AttendanceReportTable.heading("dep",text="DEPARTMENT")
        self.AttendanceReportTable.heading("time",text="TIME")
        self.AttendanceReportTable.heading("date",text="DATE")
        self.AttendanceReportTable.heading("attendance",text="ATTENDANCE")
        
        self.AttendanceReportTable["show"]="headings"
        self.AttendanceReportTable.column("unir",width=70)
        self.AttendanceReportTable.column("clgr",width=100)
        self.AttendanceReportTable.column("name",width=150)
        self.AttendanceReportTable.column("dep",width=150)
        self.AttendanceReportTable.column("time",width=70)
        self.AttendanceReportTable.column("date",width=70)
        self.AttendanceReportTable.column("attendance",width=70)
       
        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

    #-------------------------FETCH DATA------------------------------------------------------
    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)

    #-----------------------------------IMPORT CSV------------------------------------------------
    def importcsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="OPEN CSV",filetypes=(("CSV FILE","*.csv"),("ALL FILE","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    
    #-----------------------------------EXPORT CSV------------------------------------------------
    def exportcsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("NO DATA","NO DATA FOUND TO EXPORT",parent=self.root)
                return False
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="OPEN CSV",filetypes=(("CSV FILE","*.csv"),("ALL FILE","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("DATA EXPORT","YOUR DATA EXPORTED TO "+os.path.basename(fln)+" SUCCESSFULLY")
        except Exception as es:
                messagebox.showerror("ERROR",f"DUE TO :{str(es)}",parent=self.root)
         
    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content["values"]

        self.var_unir.set(rows[0]),
        self.var_clgr.set(rows[1]),
        self.var_name.set(rows[2]),
        self.var_dep.set(rows[3]),
        self.var_time.set(rows[4]),
        self.var_date.set(rows[5]),
        self.var_attendance.set(rows[6])

    def reset_data(self):
        self.var_unir.set(""),
        self.var_clgr.set(""),
        self.var_name.set(""),
        self.var_dep.set(""),
        self.var_time.set(""),
        self.var_date.set(""),
        self.var_attendance.set("")






if __name__ == "__main__":
    root = Tk()
    obj=Attendance(root)
    root.mainloop()