import tkinter as tk
from tkinter import ttk, messagebox


# ==============================
# SYSTEM SETTINGS
# ==============================

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

root = tk.Tk()
root.title("Campus Lost and Found System")
root.geometry("1100x700")
root.resizable(False, False)
root.configure(bg="#F3F6FA")


# Center window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width - 1100) // 2
y = (screen_height - 700) // 2

root.geometry(f"1100x700+{x}+{y}")


# ==============================
# COLORS
# ==============================

NAVY = "#17365D"
BLUE = "#24558A"
LIGHT_BG = "#F3F6FA"
WHITE = "#FFFFFF"
TEXT = "#263445"
GRAY = "#78879A"


# ==============================
# CLEAR WINDOW
# ==============================

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# ==============================
# LOGIN PAGE
# ==============================

def show_login():

    clear_window()

    root.configure(bg=LIGHT_BG)

    main_frame = tk.Frame(root, bg=WHITE)
    main_frame.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        width=800,
        height=450
    )

    # Left panel
    left_frame = tk.Frame(main_frame, bg=NAVY)
    left_frame.place(x=0, y=0, width=350, height=450)

    tk.Label(
        left_frame,
        text="CAMPUS",
        font=("Arial", 27, "bold"),
        fg=WHITE,
        bg=NAVY
    ).place(relx=0.5, rely=0.35, anchor="center")

    tk.Label(
        left_frame,
        text="LOST AND FOUND",
        font=("Arial", 17, "bold"),
        fg="#DCE6F1",
        bg=NAVY
    ).place(relx=0.5, rely=0.45, anchor="center")

    tk.Label(
        left_frame,
        text="A simple way to manage\nlost and found belongings.",
        font=("Arial", 11),
        fg=WHITE,
        bg=NAVY,
        justify="center"
    ).place(relx=0.5, rely=0.60, anchor="center")

    # Right panel
    right_frame = tk.Frame(main_frame, bg=WHITE)
    right_frame.place(x=350, y=0, width=450, height=450)

    tk.Label(
        right_frame,
        text="Administrator Login",
        font=("Arial", 22, "bold"),
        fg=NAVY,
        bg=WHITE
    ).place(x=55, y=65)

    tk.Label(
        right_frame,
        text="Please enter your account details.",
        font=("Arial", 10),
        fg=GRAY,
        bg=WHITE
    ).place(x=57, y=105)

    # Username
    tk.Label(
        right_frame,
        text="Username",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEXT
    ).place(x=57, y=155)

    username_entry = tk.Entry(
        right_frame,
        font=("Arial", 12),
        width=32,
        bd=1,
        relief="solid"
    )
    username_entry.place(x=57, y=185, height=35)

    # Password
    tk.Label(
        right_frame,
        text="Password",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEXT
    ).place(x=57, y=240)

    password_entry = tk.Entry(
        right_frame,
        font=("Arial", 12),
        width=32,
        bd=1,
        relief="solid",
        show="*"
    )
    password_entry.place(x=57, y=270, height=35)

    # Login function
    def login():

        username = username_entry.get().strip()
        password = password_entry.get()

        if username == "" or password == "":
            messagebox.showwarning(
                "Missing Information",
                "Please enter your username and password."
            )
            return

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            messagebox.showinfo(
                "Login Successful",
                "Welcome, Administrator!"
            )

            show_dashboard()

        else:

            messagebox.showerror(
                "Login Failed",
                "Incorrect username or password."
            )

            password_entry.delete(0, tk.END)

    # Login button
    tk.Button(
        right_frame,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        bg=NAVY,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=WHITE,
        width=30,
        height=2,
        bd=0,
        cursor="hand2",
        command=login
    ).place(x=57, y=335)

    root.bind("<Return>", lambda event: login())

    username_entry.focus()


# ==============================
# DASHBOARD PAGE
# ==============================

def show_dashboard():

    clear_window()

    root.unbind("<Return>")
    root.configure(bg=LIGHT_BG)

    # Main sidebar
    sidebar = tk.Frame(root, bg=NAVY)
    sidebar.place(x=0, y=0, width=235, height=700)

    # System title
    tk.Label(
        sidebar,
        text="CAMPUS",
        font=("Arial", 22, "bold"),
        fg=WHITE,
        bg=NAVY
    ).place(x=25, y=35)

    tk.Label(
        sidebar,
        text="LOST AND FOUND",
        font=("Arial", 12, "bold"),
        fg="#B9D0E8",
        bg=NAVY
    ).place(x=27, y=70)

    # Sidebar separator
    tk.Frame(
        sidebar,
        bg="#426080",
        height=1,
        width=195
    ).place(x=20, y=115)

    # Navigation function
    def coming_soon(section):

        messagebox.showinfo(
            section,
            section + " will be developed in the next steps."
        )

    # Sidebar navigation buttons
    navigation = [
        ("Dashboard", show_dashboard),
        ("Item Management", lambda: coming_soon("Item Management")),
        ("Search Items", lambda: coming_soon("Search Items")),
        ("Claim Management", lambda: coming_soon("Claim Management")),
        ("Reports", lambda: coming_soon("Reports"))
    ]

    nav_y = 145

    for name, command in navigation:

        tk.Button(
            sidebar,
            text=name,
            font=("Arial", 11, "bold"),
            fg=WHITE,
            bg=BLUE if name == "Dashboard" else NAVY,
            activebackground=BLUE,
            activeforeground=WHITE,
            anchor="w",
            padx=20,
            bd=0,
            cursor="hand2",
            command=command
        ).place(x=12, y=nav_y, width=210, height=45)

        nav_y += 55

    # Logout button
    def logout():

        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if answer:
            show_login()

    tk.Button(
        sidebar,
        text="Logout",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg="#A93232",
        activebackground="#862727",
        activeforeground=WHITE,
        bd=0,
        cursor="hand2",
        command=logout
    ).place(x=20, y=630, width=195, height=40)

    # ==============================
    # DASHBOARD CONTENT
    # ==============================

    content = tk.Frame(root, bg=LIGHT_BG)
    content.place(x=235, y=0, width=865, height=700)

    # Top header
    header = tk.Frame(content, bg=WHITE, height=90)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Dashboard",
        font=("Arial", 22, "bold"),
        fg=NAVY,
        bg=WHITE
    ).place(x=30, y=20)

    tk.Label(
        header,
        text="Welcome back, Administrator!",
        font=("Arial", 10),
        fg=GRAY,
        bg=WHITE
    ).place(x=32, y=53)

    # Dashboard heading
    tk.Label(
        content,
        text="System Overview",
        font=("Arial", 17, "bold"),
        fg=TEXT,
        bg=LIGHT_BG
    ).place(x=30, y=115)

    tk.Label(
        content,
        text="Summary of lost and found records",
        font=("Arial", 10),
        fg=GRAY,
        bg=LIGHT_BG
    ).place(x=30, y=145)

    # ==============================
    # SUMMARY CARDS
    # ==============================

    def create_card(title, number, color, x_position):

        card = tk.Frame(
            content,
            bg=WHITE,
            highlightbackground="#E1E7EF",
            highlightthickness=1
        )

        card.place(
            x=x_position,
            y=190,
            width=245,
            height=125
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 11, "bold"),
            fg=GRAY,
            bg=WHITE
        ).place(x=18, y=20)

        tk.Label(
            card,
            text=number,
            font=("Arial", 29, "bold"),
            fg=color,
            bg=WHITE
        ).place(x=18, y=55)

    create_card("Total Lost Items", "0", "#D97706", 30)
    create_card("Total Found Items", "0", "#23865A", 300)
    create_card("Claimed Items", "0", "#24558A", 570)

    # ==============================
    # RECENT ITEMS TABLE
    # ==============================

    tk.Label(
        content,
        text="Recent Item Records",
        font=("Arial", 16, "bold"),
        fg=TEXT,
        bg=LIGHT_BG
    ).place(x=30, y=355)

    table_frame = tk.Frame(
        content,
        bg=WHITE,
        highlightbackground="#E1E7EF",
        highlightthickness=1
    )

    table_frame.place(
        x=30,
        y=395,
        width=805,
        height=230
    )

    # Table style
    style = ttk.Style()

    style.theme_use("default")

    style.configure(
        "Treeview",
        background=WHITE,
        foreground=TEXT,
        rowheight=35,
        fieldbackground=WHITE,
        font=("Arial", 10)
    )

    style.configure(
        "Treeview.Heading",
        background="#E8EEF5",
        foreground=NAVY,
        font=("Arial", 10, "bold"),
        relief="flat"
    )

    columns = (
        "item_name",
        "category",
        "location",
        "date",
        "status"
    )

    item_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    item_table.heading("item_name", text="Item Name")
    item_table.heading("category", text="Category")
    item_table.heading("location", text="Location")
    item_table.heading("date", text="Date")
    item_table.heading("status", text="Status")

    item_table.column("item_name", width=170)
    item_table.column("category", width=120)
    item_table.column("location", width=160)
    item_table.column("date", width=140)
    item_table.column("status", width=140)

    item_table.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    tk.Label(
        content,
        text="No item records available yet.",
        font=("Arial", 9),
        fg=GRAY,
        bg=LIGHT_BG
    ).place(x=30, y=645)


# ==============================
# START APPLICATION
# ==============================

show_login()

root.mainloop()