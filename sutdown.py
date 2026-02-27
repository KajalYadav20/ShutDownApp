from tkinter import *  # tkinter python ki ek bluit-in library hai jo Gui banane ke kam aati hai  ///   'import *' se  tkinter ki sari library yaha import ho jayegi or tinker ko br br likhana nahi padega 
import os

def restart():
    os.system("shutdown /r /t 1")   # /r /t jo  hai ye restart ka kam krega 
def restart_time():
    os.system("ShutDown /r /t 20")
def logout():
    os.system("ShutDown /l")
def shutdown():
    os.system("shutdown /r /t 1") 

st = Tk()    # object banaya hai 
# st.mainloop()        ## sirf itna likha kr run kr ke dekho ek GUI banegi
st.title("ShutDown App")    # heare title() function ka use kiya hai 
st.geometry("500x500")     # geometry ka matlb hain size kitna hon achahiye 
st.config(bg="blue")  # config ka matlb background kon se color me hog a

r_button = Button(st,text="Restart", font=("Time New Roman", 20, "bold"), 
                  relief=RAISED  , cursor="plus",command=restart)
r_button.place(x=150,y=60,height=50,width=200)

rt_button = Button(st,text="Restart  Time", font=("Time New Roman", 20, "bold"), 
                   relief=RAISED  , cursor="plus",command=restart_time)
rt_button.place(x=150,y=170,height=50,width=200)

lg_button = Button(st,text="log-Out", font=("Time New Roman", 20, "bold"), 
                   relief=RAISED  , cursor="plus",command=logout)
lg_button.place(x=150,y=270,height=50,width=200)

st_button = Button(st,text="ShutDown", font=("Time New Roman", 20, "bold"), 
                   relief=RAISED  , cursor="plus", command=shutdown)
st_button.place(x=150,y=370,height=50,width=200)

st.mainloop()      ## sirf itna likha kr run kr ke dekho ek GUI banegi
