import tkinter as tk
from tkinter import simpledialog,messagebox,scrolledtext,ttk
from PIL import Image, ImageTk
from tkcalendar import Calendar
import datetime
from datetime import date
import json
import os



'''
os module - code-based way to interact directly with the computer's operating system
With json can save the data to a file
Python dictionary(tasks) < json.dump() [save] | json.load [read] > tasks.json (tasks saved on disk)
'''

root = tk.Tk() # create root window
root.title("< Note Taker >")
root.geometry("313x500")
root.resizable(False,False)


#Main window
img=Image.open("C:/Users/thila/Pictures/Vero/Dreamy Pastel Bamboo Wind Chimes.jpeg")
back_img = ImageTk.PhotoImage(
    img.resize((313,500),Image.Resampling.LANCZOS))
welcome_img=Image.open("C:/Users/thila/Pictures/Vero/Welcome_background.jpeg")
welcome_back_img = ImageTk.PhotoImage(
    welcome_img.resize((260,80),Image.Resampling.LANCZOS))

#Adding new pages, on top of each
def make_page(parent_window):
    page = tk.Frame(parent_window)
    page.place(x=0,y=0,relwidth=1,relheight=1) #placing the page
    tk.Label(page,image=back_img).place(x=0,y=0,relwidth=1,relheight=1) #placing the background image on the homepage
    return page

home_page = make_page(root)
todo_page = make_page(root)
notes_page = make_page(root)
# pwdlinks_page = make_page(root)
# ledger_page = make_page(root)

#-------Home page-------
home_canvas = tk.Canvas(home_page, width=313, height=500, highlightthickness=0)
home_canvas.place(x=0, y=0)

#full-page bamboo background
home_canvas.create_image(0, 0, image=back_img, anchor="nw")
#title background image
home_canvas.create_image(160, 118,
                         image=welcome_back_img
                         )

# 2. the text, drawn on top of the image
home_canvas.create_text(
    156, 120,
    text="Stuff Organizer",
    font=("Gabriola", 28, "bold"),
    fill="#51466F"
)

#Create buttons on the home page
def home_page_buttons(link_page,y_position):
    button_text_list = ["To-Do List", "Notes", "Passwords & Links", "Ledger"]
    if link_page == todo_page:
        button_text = button_text_list[0]
    elif link_page == notes_page:
        button_text = button_text_list[1]
    # elif link_page == pwdlinks_page:
    #     button_text = button_text_list[2]
    # elif link_page == ledger_page:
    #     button_text = button_text_list[3]
    else:
        return
    btn=tk.Button(home_page,
              text=button_text,
              width=18,
              font=("Candara",12,"bold"),
              bg="#F0EAFE",
              fg="black",
              activebackground="#D1C1F2",
              activeforeground="#51466F",
              bd=0,
              padx=10,
              pady=8,
              anchor="w",
              cursor="hand2",
              command=lambda: show_page(link_page)
              )
    btn.place(x=0,y=y_position,anchor="w")


home_page_buttons(todo_page,210)
home_page_buttons(notes_page,260)
#home_page_buttons(pwdlinks_page,310)
#home_page_buttons(ledger_page,360)


def show_page(page):
    page.tkraise()

today = date.today()


#Back to home page
def back_home_button(current_page):
    btn=tk.Button(current_page,
              text="Home page",
              width=10,
              font=("Candara",12,"bold"),
              bg="#F0EAFE",
              fg="black",
              activebackground="#D1C1F2",
              activeforeground="#51466F",
              bd=0,
              padx=5,
              pady=3,
              anchor="center",
              cursor="hand2",
              command=lambda: show_page(home_page)
              )
    btn.place(x=298, y=38, anchor="se")

back_home_button(todo_page)
back_home_button(notes_page)
# back_home_button(pwdlinks_page)
# back_home_button(ledger_page)


#------To-Do page-----
#Sector 1 - Calendar
calendar=Calendar(
    todo_page,
    selectmode = "day",
    year=today.year,
    month=today.month,
    day=today.day,
    background = "#D1C1F2",
    foreground= "white",
    headersbackground = "#FBFCF8",
    selectbackground = "#D5E7F5",
    selectforeground="black"
)

calendar.place(x=30,y=45)
calendar.tag_config("An_event_assigned", background = "#FFCBD1",foreground="black") # any date with the respective tag gets the respective colour


#Add markers on calendar dates
def date_markers():
    calendar.calevent_remove("all")  # clears all existing markers from the calendar
    for assigned_date, date_tasks in tasks.items():
        if date_tasks:
            select_date = datetime.date.fromisoformat(assigned_date)
            calendar.calevent_create(select_date,"Tasks",tags="An_event_assigned")

'''Tasks dictionary to add the task per selected date
year-month-day1 : ["Task 1","Task 2"],
year-month-day2 : ["Task 3","Task 4"]
'''
# -----Json file--------
FILE_NAME = "tasks.json"

# Loading existing tasks
if os.path.exists(FILE_NAME): # check whether file already exist
    with open(FILE_NAME,"r") as file1:
        tasks= json.load(file1) #convert json data back to python dictionary

    #Outter dictionary and inner dictionary
    for task_date,date_task in tasks.items():
        for index, task in enumerate(date_task):
            if isinstance(task,str):# A check to identify strings of old stored tasks
                date_task[index] = {
                    "Task": task,
                    "Description": "",
                    "Completed":False
                }

            else:
                task.setdefault("Description","") # preserve existing tasks and marks older tasks incomplete by default
                task.setdefault("Completed",False)

else: #if no file exists, start with an empty dictionary
    tasks = {}

#Save tasks after new addition
def save_tasks():
    with open(FILE_NAME,"w") as file1:
        json.dump(tasks,file1,indent=4)


#Put task entry and add button to one page
task_frame = tk.Frame(todo_page,bg="#E0B0FF",width=40,height=8)  # Container widget
task_frame.place(x=19,y=250)

#Entering a new task
task_entry = tk.Entry(task_frame,width= 34)
task_entry.pack(side="left", padx=3)

#Function to show the tasks

# ----- Task Cards Section (Scrollable)-----

task_cards_frame = tk.scrolledtext.ScrolledText(
    todo_page,
    bg="#FBFCF8",
    fg="black",
    bd=0,
    insertwidth=0,
    wrap="none",
    cursor="hand2"
)
task_cards_frame.vbar.config(cursor="hand2")

task_cards_frame.place(x=19,
            y=285,
            width=275,
            height=200)

task_cards_frame.tag_config("empty",justify="center",font=("Arial",11))
task_cards_frame.bind("<Key>",lambda e:"break") # prevent the user from typing into the task card

def toggle_task(date, index, completed_var):
    tasks[date][index]["Completed"] = completed_var.get()
    save_tasks()
    show_tasks()

def show_tasks(event=None):
    selected_date = calendar.selection_get().isoformat()
    scroll_pos = 0 if event is not None else task_cards_frame.yview()[0] #to prevent the scrollbar from jumping back to the top every time

    '''
    Remove the old task cards- clears the area for rebuilding
    show_tasks() run many times during one session, (when clicking on a new date)
    each of these clicks require to rebuild the cards, so the old ones must be removed
    or they'd stack up
    '''
    for widget in task_cards_frame.winfo_children():
        widget.destroy()
    task_cards_frame.delete("1.0", tk.END) # clears the text from start to end including \n

    date_tasks = tasks.get(selected_date, [])

    if not date_tasks:
            task_cards_frame.insert(
                "1.0",
                "\n\n\n\nNo tasks assigned for this day",
                "empty")
            return

    card_colors = ["#F0EAFE", "#EAF3FC", "#FCECF5"]

    for index, task in enumerate(date_tasks):
        completed = task.get("Completed", False)
        card_color = card_colors[index % len(card_colors)]

        card = tk.Frame(task_cards_frame, bg=card_color, padx=8, pady=6)

        # setting a fixed width for all the cards
        tk.Frame(card,width=235,height=1,bg=card_color).pack()

        completed_var = tk.BooleanVar(value=completed)
        task_font = ("Arial", 10,"overstrike" if completed else "normal")

        header = tk.Frame(card, bg=card_color)
        header.pack(fill="x")

        delete_button = tk.Button(
            header, text="✕", bg=card_color, fg="black",
            relief="flat", bd=0, cursor="hand2",
            command=lambda i=index, d=selected_date: task_delete(d, i)
        )
        delete_button.pack(side="right", anchor="n")

        checkbox = tk.Checkbutton(
            header, text=task["Task"], variable=completed_var,
            command=lambda i=index, d=selected_date, v=completed_var:
            toggle_task(d, i, v),
            bg=card_color, activebackground=card_color,
            fg="black", selectcolor="#FFFFFF",
            font=task_font, anchor="w", justify="left",
            wraplength=200
        )
        checkbox.pack(side="left", fill="x", expand=True)

        description_text = task.get("Description", "") or "No description added"
        tk.Label(
            card, text=description_text, bg=card_color, fg="#77708D",
            font=("Arial", 9), wraplength=240, justify="left", anchor="w"
        ).pack(fill="x", pady=(2, 0))


        task_cards_frame.update_idletasks()
        task_cards_frame.yview_moveto(scroll_pos)

        #putting the cards in to the scrolling area
        task_cards_frame.window_create(tk.END, window=card, pady=3)
        task_cards_frame.insert(tk.END, "\n") # entering position. each new card goes after the previous one

#Delete a task
def task_delete(date,index):
    confirm_delete = messagebox.askyesno("Delete the event", "Are you sure you want to delete this event?")
    if confirm_delete: # if condition true
        del tasks[date][index] # remove the task from the day's list
    else:
        return

    if not tasks[date]: #if the day is empty, remove the info on the selected date
        del tasks[date]

    save_tasks()
    date_markers()
    show_tasks()

#Connect the calendar selection to the display function
calendar.bind("<<CalendarSelected>>",show_tasks)
# Bind the function to the listbox
#Function for adding a new task
def add_task():
    task_name = task_entry.get().strip() # with strip(), " " --> ""(Empty task)

    if not task_name:
        return
    #User input description
    description = simpledialog.askstring(
        "Task Description",
        f"Enter description for: {task_name}",
        parent=todo_page
    )
    if description is None:
        return

    selected_date = calendar.selection_get().isoformat()

    task = {
        "Task": task_name,
        "Description": description.strip(),
        "Completed": False
    }

    tasks.setdefault(selected_date,[]).append(task)
    save_tasks()
    date_markers()
    task_entry.delete(0,tk.END) #After successful task addition, clear the entry
    show_tasks()

add_button = tk.Button(
    task_frame,
    text = "Add task +",
    command = add_task
)
#add_button.place(x=120,y=232)
add_button.pack(side="left",padx=3)


#------- Notes page-------
notes = tk.scrolledtext.ScrolledText(
    notes_page,
    wrap="word",
    bg="white",
    fg="black",
    bd=3,
    font=("Arial",9),
    state="normal"
)
notes.place(relx=0.5,
            rely=0.5,
            anchor="center",
            width=283,
            height=400)

Notes_file= "Notes.txt"

def save_sticky_notes():
    content = notes.get("1.0", tk.END).strip()  # read- line1, column0 the very start of the text
    with open(Notes_file, "w") as file1:
        file1.write(content)

if os.path.exists(Notes_file):
    with open(Notes_file,"r")as file2:
        notes.insert("1.0",file2.read())
tk.Button(notes_page, width=8,text="Save", command=save_sticky_notes).place(relx=1.0, rely=1.0, anchor="se", x=-20, y=-5)

def on_app_close():
    save_sticky_notes()
    root.destroy()
root.protocol("WM_DELETE_WINDOW",on_app_close)

# #------Passwords and links page-----
#
#
# #-------Ledger page-------
# tree_container = tk.Frame(ledger_page, bg="white")
# tree_container.place(x=16, y=50, width=375, height=575)
#
#
# table_columns = ("Number", "Date","Details","Credit", "Balance")
#
# tree_table=ttk.Treeview(tree_container,
#                         columns=table_columns,
#                         show="headings")
# tree_table.heading("Number", text="No.")
# tree_table.heading("Date", text= "Date")
# tree_table.heading("Details", text= "Details")
# tree_table.heading("Credit", text= "Credit")
# tree_table.heading("Balance", text= "Balance")
#
# tree_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
#
# tree_table.column("Number",width=25)
# tree_table.column("Date",width=47)
# tree_table.column("Details",width=92)
# tree_table.column("Credit",width=92)
# tree_table.column("Balance",width=92)
#
# # 1. Load file
# Ledger_file = "Ledger.json"
#
# if os.path.exists(Ledger_file):
#     with open("Ledger.json","r") as file3:
#         items = json.load(file3)
# else:
#     items = []
# 2. User input


# 3. Change the variable

# 4. Save

show_page(home_page)
date_markers()
show_tasks()
root.mainloop()
