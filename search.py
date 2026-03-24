from tkinter import *
from tkinter import messagebox
import wikipedia
class SearchApp:
    def __init__(self,root):
        self.root=root
        self.root.title("Search App| Developed by Harpal Kaur")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="light grey")
        
        title=Label(self.root,text="Search Application", font=("Times new roman",40,"bold"),bg="grey",fg="black").place(x=0,y=0,relwidth=1)
        lbl_search=Label(self.root,text="Search Word",font=("times new roman",25,"bold"),bg="light grey").place(x=10,y=100)
        self.var_search=StringVar()
        serach_entry=Entry(self.root,textvariable=self.var_search,font=("times new roman",20)).place(x=210,y=105,width=300)
        
        btn_search=Button(self.root,text="Search",font=("times new roman",20,"bold"),bg="pink",fg="white",command=self.searchword,cursor="hand2").place(x=530,y=105,width=140,height=40)
        btn_clear=Button(self.root,text="Clear",font=("times new roman",20,"bold"),bg="pink",fg="white",command=self.clear,cursor="hand2").place(x=700,y=105,width=140,height=40)
        btn_enable=Button(self.root,text="Enable Mode",font=("times new roman",20,"bold"),bg="pink",fg="white",command=self.enable,cursor="hand2").place(x=870,y=105,width=170,height=40)
        btn_disable=Button(self.root,text="Disable Mode",font=("times new roman",20,"bold"),bg="pink",fg="white",command=self.disable,cursor="hand2").place(x=1060,y=105,width=180,height=40)
        
        self.lbl_mode=Label(self.root,text="MODE:",font=("times new roman",15),bg="lightgrey",fg="red")
        self.lbl_mode.place(x=20,y=150)
        
        Frame1=Frame(self.root,bg="white",bd=2,relief=RIDGE)
        Frame1.place(x=10,y=170,height=480,width=1260)
        scrolly=Scrollbar(Frame1,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)
        self.txt_area=Text(Frame1,font=("times new roman",15),yscrollcommand=scrolly.set)
        scrolly.config(command=self.txt_area.yview)
        self.txt_area.pack(fill=BOTH,expand=1)

    def enable(self):
        self.txt_area.config(state=NORMAL)
        self.lbl_mode.config(text="MODE: ENABLED")
    
    def disable(self):
        self.txt_area.config(state=DISABLED)
        self.lbl_mode.config(text="MODE: DISABLED")
    
    def clear(self):
        self.var_search.set("")
        mode=self.lbl_mode.cget("text")
        if mode=="MODE: ENABLED":
            confirm=messagebox.askyesno("Confirm","Are you sure you want to clear?")
            if confirm:
                self.txt_area.delete("1.0",END)
                self.lbl_mode.config(text="MODE: CLEAR")
        elif mode=="MODE: DISABLED":
            messagebox.showerror("Show Error","You cannot clear in disabled mode")
        
    def searchword(self):
        if self.var_search.get()=="":
            messagebox.showerror("Error","Search Area should not be empty")
        else:
            fetch_data=wikipedia.summary(self.var_search.get())
            self.txt_area.insert('1.0',fetch_data)
        
    
        
        
root=Tk()
obj=SearchApp(root)
root.mainloop()