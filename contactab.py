import tkinter as tk
from tkinter import messagebox, ttk
import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# ================= COLORS & FONTS =================
BG_COLOR = "#f4f6f9"
CARD_COLOR = "#ffffff"
PRIMARY = "#2854b4"
SUCCESS = "#16a34a"
DANGER = "#dc2626"
SECONDARY = "#6b7280"
TEXT = "#1f2937"
ENTRY_BG = "#f9fafb"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SUBTITLE = ("Segoe UI", 11)
FONT_LABEL = ("Segoe UI", 10, "bold")
FONT_ENTRY = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")
FONT_TABLE = ("Segoe UI", 10)

# ================= BUTTON HOVER EFFECT =================
def on_enter(e, color):
    e.widget["background"] = color

def on_leave(e, color):
    e.widget["background"] = color

""" # ================= LOGIN & REGISTER =================
def register_user():
    user = entry_user.get().strip()
    pw = entry_pw.get().strip()

    if not user or not pw:
        messagebox.showwarning("Dogoggora", "Maaloo maqaa fi password guuti!")
        return

    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 2 and parts[0] == user:
                        messagebox.showwarning(
                            "Dogoggora",
                            "Maqaan fayyadamaa kun kanaan dura jira!"
                        )
                        return

    with open("users.txt", "a") as f:
        f.write(f"{user},{pw}\n")

    messagebox.showinfo("Milkaa'ina", "Galmeeffamuun kee milkaa'eera!")
    clear_login_fields()
  """



def login():
    user = entry_user.get().strip()
    pw = entry_pw.get().strip()

    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")

                    if len(parts) == 2 and parts[0] == user and parts[1] == pw:
                        open_contact_manager()
                        return

        messagebox.showerror(
            "Dogoggora",
            "Maqaa ykn password dogoggora!"
        )

    else:
        messagebox.showerror(
            "Error",
            "Fayyadamaan hin jiru, dura register godhaa."
        )


def clear_login_fields():
    entry_user.delete(0, tk.END)
    entry_pw.delete(0, tk.END)


# ================= CONTACT MANAGEMENT =================
def open_contact_manager(demo=False):
    login_win.destroy()

    global cm_win, contact_tree, e_fname, e_lname, e_address, e_phone, e_email
    global e_birthdate, e_age, e_program, e_modality, e_idnumber
    global var_disability, var_center, var_gender, report_frame

    cm_win = tk.Tk()
    cm_win.title("Contact Management System")
    cm_win.geometry("1400x750")
    cm_win.configure(bg=BG_COLOR)

    # ================= STYLE =================
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        background="white",
        foreground=TEXT,
        rowheight=32,
        fieldbackground="white",
        font=FONT_TABLE,
        borderwidth=0
    )

    style.configure(
        "Treeview.Heading",
        background=PRIMARY,
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat"
    )

    style.map(
        "Treeview",
        background=[("selected", "#bfdbfe")],
        foreground=[("selected", "black")]
    )

    # ================= HEADER =================
    header = tk.Frame(cm_win, bg=PRIMARY, height=70)
    header.pack(fill=tk.X, side=tk.TOP)

    tk.Label(
        header,
        text="Oromia State University Contact Management System",
        bg=PRIMARY,
        fg="white",
        font=("Segoe UI", 22, "bold")
    ).pack(side=tk.LEFT, padx=25, pady=15)

    
    # ================= MAIN CONTAINER =================
    main_container = tk.Frame(cm_win, bg=BG_COLOR)
    main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
    main_container.grid_rowconfigure(0, weight=1)
    main_container.grid_columnconfigure(0, weight=1)
    main_container.grid_columnconfigure(1, weight=0)

    # ================= LEFT SIDE (FORM & TABLE) =================
    left_frame = tk.Frame(main_container, bg=BG_COLOR)
    left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
    left_frame.grid_rowconfigure(0, weight=1)
    left_frame.grid_columnconfigure(0, weight=1)

    # ================= FORM CARD =================
    form_card = tk.Frame(
        left_frame,
        bg=CARD_COLOR,
        bd=0,
        relief=tk.FLAT
    )
    form_card.grid(row=0, column=0, sticky="nsew", pady=(0, 12))

    # Configure form card grid
    form_card.grid_rowconfigure(100, weight=1)  # Add weight to last row for expansion
    for c in range(0, 10):
        if c % 2 == 0:
            form_card.grid_columnconfigure(c, weight=0, minsize=100)
        else:
            form_card.grid_columnconfigure(c, weight=1, minsize=80)

    layout_state = {"mode": "grid"}

    program_options = [
        "Computer Science",
        "Information Technology",
        "Economics",
        "Accounting and Finance",
        "Law",
        "Oromo Folklore and Afaan Oromo",
        "Public Finance"
    ]

    center_options = ["Batu", "Burayu", "Adama", "Bishoftu", "Laga tafo", "Meqi", "Sebeta", "Shashamane", "Sululta"]

    def build_form_layout(mode="grid"):
        global e_fname, e_lname, e_address, e_phone, e_email
        global e_birthdate, e_age, e_program, e_modality, e_idnumber
        global var_disability, var_center, var_gender, center_menu, gender_frame

        # Clear existing children
        for w in form_card.winfo_children():
            w.destroy()

        tk.Label(
            form_card,
            text="Student Information",
            bg=CARD_COLOR,
            fg=TEXT,
            font=("Segoe UI", 14, "bold")
        ).grid(row=0, column=0, columnspan=10, sticky="w", padx=20, pady=(15, 12))

        if mode == "grid":
            # Grid layout (multiple columns)
            current_row = 1

            # Row 1: First Name, Last Name, ID Number, Phone
            tk.Label(form_card, text="First Name", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=0, padx=12, pady=8, sticky="w")
            e_fname = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_fname.grid(row=current_row, column=1, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Last Name", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=2, padx=12, pady=8, sticky="w")
            e_lname = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_lname.grid(row=current_row, column=3, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="ID Number", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=4, padx=12, pady=8, sticky="w")
            e_idnumber = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_idnumber.grid(row=current_row, column=5, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Phone", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=6, padx=12, pady=8, sticky="w")
            e_phone = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_phone.grid(row=current_row, column=7, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Email", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=8, padx=12, pady=8, sticky="w")
            e_email = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_email.grid(row=current_row, column=9, padx=8, pady=8, ipady=6, sticky="ew")

            # Row 2: Address, Birth Date, Gender, Age
            current_row += 1
            tk.Label(form_card, text="Address", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=0, padx=12, pady=8, sticky="w")
            e_address = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_address.grid(row=current_row, column=1, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Birth Date (DD/MM/YYYY)", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=2, padx=12, pady=8, sticky="w")
            e_birthdate = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_birthdate.grid(row=current_row, column=3, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Gender", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=4, padx=12, pady=8, sticky="w")
            var_gender = tk.StringVar()
            gender_frame = tk.Frame(form_card, bg=CARD_COLOR)
            gender_frame.grid(row=current_row, column=5, padx=8, pady=8, sticky="w")
            tk.Radiobutton(gender_frame, text="M", variable=var_gender, value="Male", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            tk.Radiobutton(gender_frame, text="F", variable=var_gender, value="Female", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            tk.Radiobutton(gender_frame, text="O", variable=var_gender, value="Other", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)

            tk.Label(form_card, text="Age", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=6, padx=12, pady=8, sticky="w")
            e_age = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT, width=5)
            e_age.grid(row=current_row, column=7, padx=8, pady=8, ipady=6, sticky="w")

            # Row 3: Program, Modality, Center, Disability
            current_row += 1
            tk.Label(form_card, text="Program", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=0, padx=12, pady=8, sticky="w")
            e_program = ttk.Combobox(form_card, values=program_options, state="readonly", font=FONT_ENTRY, width=15)
            e_program.grid(row=current_row, column=1, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Modality", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=2, padx=12, pady=8, sticky="w")
            e_modality = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            e_modality.grid(row=current_row, column=3, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Center", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=4, padx=12, pady=8, sticky="w")
            var_center = tk.StringVar()
            center_menu = ttk.Combobox(form_card, textvariable=var_center, values=center_options, font=FONT_ENTRY, state="readonly", width=12)
            center_menu.grid(row=current_row, column=5, padx=8, pady=8, ipady=6, sticky="ew")

            tk.Label(form_card, text="Disability", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=current_row, column=6, padx=12, pady=8, sticky="w")
            var_disability = tk.StringVar(value="No")
            dis_frame = tk.Frame(form_card, bg=CARD_COLOR)
            dis_frame.grid(row=current_row, column=7, padx=8, pady=8, sticky="w")
            tk.Radiobutton(dis_frame, text="Yes", variable=var_disability, value="Yes", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            tk.Radiobutton(dis_frame, text="No", variable=var_disability, value="No", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)

        else:
            # Stacked single-column layout
            row = 1
            def add_field(label_text, widget):
                nonlocal row
                tk.Label(form_card, text=label_text, bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                    row=row, column=0, sticky="w", padx=15, pady=(8, 2))
                widget.grid(row=row+1, column=0, sticky="ew", padx=15, pady=(0, 8), ipady=6)
                row += 2

            e_fname = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("First Name", e_fname)

            e_lname = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Last Name", e_lname)

            e_idnumber = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("ID Number", e_idnumber)

            e_address = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Address", e_address)

            e_phone = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Phone", e_phone)

            e_email = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Email", e_email)

            e_birthdate = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Birth Date (DD/MM/YYYY)", e_birthdate)

            var_gender = tk.StringVar()
            tk.Label(form_card, text="Gender", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=row, column=0, sticky="w", padx=15, pady=(8, 2))
            gender_frame = tk.Frame(form_card, bg=CARD_COLOR)
            gender_frame.grid(row=row+1, column=0, sticky="w", padx=15, pady=(0, 8))
            tk.Radiobutton(gender_frame, text="Male", variable=var_gender, value="Male", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            tk.Radiobutton(gender_frame, text="Female", variable=var_gender, value="Female", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            tk.Radiobutton(gender_frame, text="Other", variable=var_gender, value="Other", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
            row += 2

            e_age = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Age", e_age)

            e_program = ttk.Combobox(form_card, values=program_options, state="readonly", font=FONT_ENTRY)
            add_field("Program", e_program)

            e_modality = tk.Entry(form_card, font=FONT_ENTRY, bg=ENTRY_BG, relief=tk.FLAT)
            add_field("Modality", e_modality)

            var_center = tk.StringVar()
            center_menu = ttk.Combobox(form_card, textvariable=var_center, values=center_options, font=FONT_ENTRY, state="readonly")
            add_field("Center", center_menu)

            var_disability = tk.StringVar(value="No")
            tk.Label(form_card, text="Disability", bg=CARD_COLOR, fg=TEXT, font=FONT_LABEL).grid(
                row=row, column=0, sticky="w", padx=15, pady=(8, 2))
            dis_frame = tk.Frame(form_card, bg=CARD_COLOR)
            dis_frame.grid(row=row+1, column=0, sticky="w", padx=15, pady=(0, 8))
            tk.Radiobutton(dis_frame, text="Yes", variable=var_disability, value="Yes", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=4)
            tk.Radiobutton(dis_frame, text="No", variable=var_disability, value="No", bg=CARD_COLOR, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=4)

        layout_state["mode"] = mode

    # Build initial layout
    build_form_layout(layout_state["mode"])

    # ================= TABLE CARD =================
    table_card = tk.Frame(left_frame, bg=CARD_COLOR)
    table_card.grid(row=1, column=0, sticky="nsew")

    tk.Label(
        table_card,
        text="Saved Students",
        bg=CARD_COLOR,
        fg=TEXT,
        font=("Segoe UI", 14, "bold")
    ).pack(anchor="w", padx=20, pady=(15, 10))

    table_frame = tk.Frame(table_card, bg=CARD_COLOR)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

    columns = ("Display",)

    contact_tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        selectmode="browse",
        height=8
    )

    contact_tree.heading("Display", text="Student (Double-click for report)")
    contact_tree.column("Display", anchor="w")

    scrollbar_y = ttk.Scrollbar(
        table_frame,
        orient=tk.VERTICAL,
        command=contact_tree.yview
    )

    contact_tree.configure(yscrollcommand=scrollbar_y.set)

    contact_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

    contact_tree.bind("<<TreeviewSelect>>", on_tree_select)
    
    def show_contacts_panel():
        if not table_card.winfo_ismapped():
            table_card.pack(fill=tk.BOTH, expand=True)
        load_contacts()
    
    contact_tree.bind("<Double-1>", lambda e: show_report())

    # ================= RIGHT BUTTON PANEL =================
    right_panel = tk.Frame(
        main_container,
        bg=CARD_COLOR,
        relief=tk.FLAT
    )
    right_panel.grid(row=0, column=1, sticky="nsew", padx=(0, 0))

    tk.Label(
        right_panel,
        text="Actions",
        bg=CARD_COLOR,
        fg=TEXT,
        font=("Segoe UI", 14, "bold")
    ).pack(pady=(12, 8), padx=10)

    # Buttons frame
    buttons_frame = tk.Frame(right_panel, bg=CARD_COLOR)
    buttons_frame.pack(fill=tk.X, pady=(0, 8), padx=8)

    def create_btn(text, color, command):
        btn = tk.Button(
            buttons_frame,
            text=text,
            bg=color,
            fg="white",
            font=FONT_BUTTON,
            relief=tk.FLAT,
            cursor="hand2",
            width=18,
            command=command
        )
        btn.pack(pady=5, padx=2, fill=tk.X)
        btn.bind("<Enter>", lambda e: btn.config(relief=tk.SUNKEN))
        btn.bind("<Leave>", lambda e: btn.config(relief=tk.FLAT))
        return btn

    create_btn("Add New", PRIMARY, add_c)
    create_btn("Display", SECONDARY, show_contacts_panel)
    create_btn("Search", PRIMARY, search_c)
    create_btn("Update", SUCCESS, update_c)
    create_btn("Delete", DANGER, delete_c)
    create_btn("Clear", SECONDARY, clear_f)
    create_btn("Exit", "#111827", cm_win.destroy)

    # Report area
    report_frame = tk.Frame(right_panel, bg=CARD_COLOR, relief=tk.SUNKEN, bd=1)
    report_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(8, 12))

    # Demo automation
    if demo:
        demo_id = f"DM{int(time.time())}"

        def demo_add():
            e_idnumber.delete(0, tk.END)
            e_idnumber.insert(0, demo_id)
            e_fname.delete(0, tk.END)
            e_fname.insert(0, "Demo")
            e_lname.delete(0, tk.END)
            e_lname.insert(0, "Student")
            e_address.delete(0, tk.END)
            e_address.insert(0, "Demo Address")
            e_phone.delete(0, tk.END)
            e_phone.insert(0, "0912345678")
            e_email.delete(0, tk.END)
            e_email.insert(0, f"demo{demo_id}@example.com")
            e_birthdate.delete(0, tk.END)
            e_birthdate.insert(0, "01/01/2000")
            var_gender.set("Male")
            e_age.delete(0, tk.END)
            e_age.insert(0, "26")
            try:
                e_program.set("Computer Science")
            except Exception:
                pass
            e_modality.delete(0, tk.END)
            e_modality.insert(0, "Full-time")
            var_center.set("Adama")
            var_disability.set("No")
            add_c()
            msg = f"Demo: added {demo_id}\n"
            print(msg.strip())
            with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                lf.write(msg)

        def demo_display():
            show_contacts_panel()
            msg = "Demo: displayed contacts\n"
            print(msg.strip())
            with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                lf.write(msg)

        def demo_select_and_report():
            try:
                contact_tree.selection_set(demo_id)
                contact_tree.focus(demo_id)
                on_tree_select(None)
                show_report()
                msg = f"Demo: showed report for {demo_id}\n"
                print(msg.strip())
                with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                    lf.write(msg)
            except Exception as e:
                print("Demo select error:", e)

        def demo_update():
            e_fname.delete(0, tk.END)
            e_fname.insert(0, "DemoUpdated")
            update_c()
            msg = "Demo: updated\n"
            print(msg.strip())
            with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                lf.write(msg)

        def demo_report_after_update():
            show_report()
            msg = "Demo: report after update\n"
            print(msg.strip())
            with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                lf.write(msg)

        def demo_delete():
            delete_c()
            msg = "Demo: deleted\n"
            print(msg.strip())
            with open(os.path.join(BASE_DIR, "demo_log.txt"), "a") as lf:
                lf.write(msg)

        cm_win.after(800, demo_add)
        cm_win.after(1600, demo_display)
        cm_win.after(2400, demo_select_and_report)
        cm_win.after(3600, demo_update)
        cm_win.after(4600, demo_report_after_update)
        cm_win.after(5600, demo_delete)
        cm_win.after(7000, cm_win.destroy)


# ================= CRUD FUNCTIONS =================
def add_c():
    fname = e_fname.get().strip()
    lname = e_lname.get().strip()
    idnumber = e_idnumber.get().strip()
    address = e_address.get().strip()
    phone = e_phone.get().strip()
    email = e_email.get().strip()
    birthdate = e_birthdate.get().strip()
    gender = var_gender.get().strip()
    age = e_age.get().strip()
    program = e_program.get().strip()
    modality = e_modality.get().strip()
    center = var_center.get().strip()
    disability = var_disability.get()

    if not fname or not lname or not idnumber or not address or not phone or not email or not birthdate or not gender or not age or not program or not modality or not center:
        messagebox.showwarning("Dogoggora", "Maaloo unka hunda guuti!")
        return

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) >= 6:
                        if parts[0] == idnumber:
                            messagebox.showwarning("Dogoggora", "ID number dursee galmaa'eera!")
                            return
                        if parts[5].lower() == email.lower():
                            messagebox.showwarning("Dogoggora", "Email dursee fayyadamee jira!")
                            return
                        if parts[4] == phone:
                            messagebox.showwarning("Dogoggora", "Phone number dursee galmaa'eera!")
                            return

    data = f"{idnumber},{fname},{lname},{address},{phone},{email},{birthdate},{gender},{age},{program},{modality},{center},{disability}"

    with open("contacts.txt", "a") as f:
        f.write(data + "\n")

    load_contacts()
    clear_f()

    messagebox.showinfo(
        "Milkaa'ina",
        "Contact haaraan galmaa'era!"
    )


def load_contacts():
    for item in contact_tree.get_children():
        contact_tree.delete(item)

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 13:
                        display = f"{parts[1]} {parts[2]} ({parts[0]})"
                        contact_tree.insert(
                            "",
                            tk.END,
                            iid=parts[0],
                            values=(display,)
                        )


def show_report():
    selected = contact_tree.focus()
    if not selected:
        return

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 13 and parts[0] == selected:
                        for w in report_frame.winfo_children():
                            w.destroy()

                        title = tk.Label(report_frame, text=f"Student Report", bg=CARD_COLOR, fg=TEXT, font=("Segoe UI", 12, "bold"))
                        title.pack(anchor="w", padx=6, pady=(6, 4))

                        text = (
                            f"ID: {parts[0]}\n"
                            f"Name: {parts[1]} {parts[2]}\n"
                            f"Address: {parts[3]}\n"
                            f"Phone: {parts[4]}\n"
                            f"Email: {parts[5]}\n"
                            f"Birth Date: {parts[6]}\n"
                            f"Gender: {parts[7]}\n"
                            f"Age: {parts[8]}\n"
                            f"Program: {parts[9]}\n"
                            f"Modality: {parts[10]}\n"
                            f"Center: {parts[11]}\n"
                            f"Disability: {parts[12]}\n"
                        )
                        lbl = tk.Label(report_frame, text=text, bg=CARD_COLOR, fg=TEXT, justify=tk.LEFT, font=FONT_SUBTITLE)
                        lbl.pack(anchor="w", padx=6, pady=6)
                        return


def on_tree_select(event):
    selected = contact_tree.focus()
    if selected:
        student_id = selected
        if os.path.exists("contacts.txt"):
            with open("contacts.txt", "r") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split(",")
                        if len(parts) == 13 and parts[0] == student_id:
                            e_idnumber.delete(0, tk.END)
                            e_idnumber.insert(0, parts[0])

                            e_fname.delete(0, tk.END)
                            e_fname.insert(0, parts[1])

                            e_lname.delete(0, tk.END)
                            e_lname.insert(0, parts[2])

                            e_address.delete(0, tk.END)
                            e_address.insert(0, parts[3])

                            e_phone.delete(0, tk.END)
                            e_phone.insert(0, parts[4])

                            e_email.delete(0, tk.END)
                            e_email.insert(0, parts[5])

                            e_birthdate.delete(0, tk.END)
                            e_birthdate.insert(0, parts[6])

                            var_gender.set(parts[7])

                            e_age.delete(0, tk.END)
                            e_age.insert(0, parts[8])

                            e_program.set(parts[9])

                            e_modality.delete(0, tk.END)
                            e_modality.insert(0, parts[10])

                            var_center.set(parts[11])

                            var_disability.set(parts[12])
                            break


def update_c():
    selected = contact_tree.focus()

    if not selected:
        messagebox.showwarning(
            "Dogoggora",
            "Maaloo dursee row sirreessuu barbaadde Table keessaa filadhu!"
        )
        return

    new_idnumber = e_idnumber.get().strip()
    new_fname = e_fname.get().strip()
    new_lname = e_lname.get().strip()
    new_address = e_address.get().strip()
    new_phone = e_phone.get().strip()
    new_email = e_email.get().strip()
    new_birthdate = e_birthdate.get().strip()
    new_gender = var_gender.get().strip()
    new_age = e_age.get().strip()
    new_program = e_program.get().strip()
    new_modality = e_modality.get().strip()
    new_center = var_center.get().strip()
    new_disability = var_disability.get()

    if not new_fname or not new_lname or not new_idnumber or not new_address or not new_phone or not new_email or not new_birthdate or not new_gender or not new_age or not new_program or not new_modality or not new_center:
        messagebox.showwarning("Dogoggora", "Maaloo unka hunda guuti!")
        return

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            lines = f.readlines()

        old_id = selected
        
        new_line = f"{new_idnumber},{new_fname},{new_lname},{new_address},{new_phone},{new_email},{new_birthdate},{new_gender},{new_age},{new_program},{new_modality},{new_center},{new_disability}\n"

        with open("contacts.txt", "w") as f:
            for line in lines:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 13 and parts[0] == old_id:
                        f.write(new_line)
                    else:
                        f.write(line)

        load_contacts()
        clear_f()

        messagebox.showinfo(
            "Milkaa'ina",
            "Contact sirreeffameera!"
        )


def search_c():
    query = e_fname.get().strip()

    if not query:
        messagebox.showwarning(
            "Dogoggora",
            "Maaloo maqaa ykn ID number barbaaddu 'First Name' irratti barreessi!"
        )
        return

    for item in contact_tree.get_children():
        contact_tree.delete(item)

    if os.path.exists("contacts.txt"):
        with open("contacts.txt", "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 13:
                        if (query.lower() in parts[0].lower()
                                or query.lower() in parts[1].lower()
                                or query.lower() in parts[2].lower()
                                or query.lower() in parts[5].lower()
                                or query.lower() in parts[4].lower()):
                            display = f"{parts[1]} {parts[2]} ({parts[0]})"
                            contact_tree.insert("", tk.END, iid=parts[0], values=(display,))


def delete_c():
    selected = contact_tree.focus()

    if not selected:
        messagebox.showwarning(
            "Dogoggora",
            "Maaloo dursee row haquu barbaadde Table keessaa filadhu!"
        )
        return

    name_display = contact_tree.item(selected, 'values')[0] if contact_tree.item(selected, 'values') else selected
    ans = messagebox.askyesno(
        "Mirkaneessi",
        f"Dhuguma '{name_display}' haquu barbaaddaa?"
    )

    if ans:
        if os.path.exists("contacts.txt"):
            with open("contacts.txt", "r") as f:
                lines = f.readlines()

            with open("contacts.txt", "w") as f:
                for line in lines:
                    if line.strip():
                        parts = line.strip().split(",")
                        if len(parts) == 13 and parts[0] != selected:
                            f.write(line)

            load_contacts()
            clear_f()

            messagebox.showinfo(
                "Milkaa'ina",
                "Contact haqameera!"
            )


def clear_f():
    e_fname.delete(0, tk.END)
    e_lname.delete(0, tk.END)
    e_address.delete(0, tk.END)
    e_phone.delete(0, tk.END)
    e_email.delete(0, tk.END)
    e_birthdate.delete(0, tk.END)
    var_gender.set("")
    e_age.delete(0, tk.END)
    try:
        e_program.set("")
    except Exception:
        e_program.delete(0, tk.END)
    e_modality.delete(0, tk.END)
    e_idnumber.delete(0, tk.END)
    var_center.set("")
    var_disability.set("No")


# ================= LOGIN WINDOW =================
login_win = tk.Tk()
login_win.title("Login System")
login_win.attributes("-fullscreen", True)
login_win.configure(bg=BG_COLOR)

photo_path = os.path.join(BASE_DIR, "bg1.png")
if os.path.exists(photo_path):
    photo = tk.PhotoImage(file=photo_path)
    image_label = ttk.Label(login_win, image=photo)
    image_label.image = photo
    image_label.pack(fill="both", expand=True)

# Center Frame
login_frame = tk.Frame(
    login_win,
    bg=CARD_COLOR,
    bd=2,relief=tk.GROOVE,
    highlightthickness=1,
    highlightbackground="#e5e7eb")

login_frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=650)

# logo
photo_path = os.path.join(BASE_DIR, "osulogo.png")
if os.path.exists(photo_path):
    photo = tk.PhotoImage(file=photo_path)
    image_label = ttk.Label(login_frame,
                            background="#FFFFFF",
                            image=photo, padding=5)
    image_label.image = photo
    image_label.pack()
    
# Header
tk.Label(
    login_frame,
    text="Login Page",
    bg=CARD_COLOR,
    fg=TEXT,
    font=FONT_TITLE
).pack(pady=(35, 8))

# Username
tk.Label(
    login_frame,
    text="Username",
    bg=CARD_COLOR,
    fg=TEXT,
    font=FONT_LABEL
).pack(anchor="w", padx=35)

entry_user = tk.Entry(
    login_frame,
    font=FONT_ENTRY,
    bg=ENTRY_BG,
    relief=tk.FLAT
)
entry_user.pack(fill=tk.X, padx=35, pady=(5, 18), ipady=8)

# Password
tk.Label(
    login_frame,
    text="Password",
    bg=CARD_COLOR,
    fg=TEXT,
    font=FONT_LABEL
).pack(anchor="w", padx=35)

entry_pw = tk.Entry(
    login_frame,
    show="*",
    font=FONT_ENTRY,
    bg=ENTRY_BG,
    relief=tk.FLAT
)
entry_pw.pack(fill=tk.X, padx=35, pady=(5, 30), ipady=8)

# Buttons
login_btn = tk.Button(
    login_frame,
    text="Login",
    bg=PRIMARY,
    fg="white",
    font=FONT_BUTTON,
    relief=tk.FLAT,
    cursor="hand2",
    command=login
)
login_btn.pack(fill=tk.X, padx=35, ipady=10, pady=8)


if __name__ == "__main__":
    if "demo" in sys.argv:
        open_contact_manager(demo=True)
        try:
            cm_win.mainloop()
        except Exception:
            pass
    else:
        login_win.mainloop()
