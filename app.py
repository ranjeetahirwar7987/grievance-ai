import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from collections import Counter
from ai_engine import complete_analysis, get_repeat_patterns
# ================= DATABASE =================

def create_database():
    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            location TEXT,
            complaint TEXT
        )
    """)

    conn.commit()
    conn.close()


# ================= COLORS =================

BG = "#F3F6FB"
NAVY = "#14213D"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#263449"
MUTED = "#718096"
GREEN = "#15966B"
ORANGE = "#E69A25"
RED = "#DC5353"


# ================= MAIN WINDOW =================

create_database()

root = tk.Tk()
root.title("GrievanceAI - Intelligence Dashboard")
root.geometry("1250x780")
root.minsize(1000, 650)
root.configure(bg=BG)


# ================= STYLE =================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT,
    rowheight=36,
    fieldbackground=WHITE,
    font=("Segoe UI", 10),
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background="#E8EEF8",
    foreground=NAVY,
    font=("Segoe UI", 10, "bold"),
    padding=12
)

style.map(
    "Treeview",
    background=[("selected", "#DBEAFE")],
    foreground=[("selected", NAVY)]
)


# ================= SIDEBAR =================

sidebar = tk.Frame(root, bg=NAVY, width=225)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="✦ GrievanceAI",
    font=("Segoe UI", 21, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(pady=(30, 5), padx=15, anchor="w")

tk.Label(
    sidebar,
    text="INTELLIGENCE SYSTEM",
    font=("Segoe UI", 8, "bold"),
    bg=NAVY,
    fg="#91A4C4"
).pack(padx=18, anchor="w", pady=(0, 35))

def side_item(text):
    tk.Label(
        sidebar,
        text=text,
        font=("Segoe UI", 11),
        bg=NAVY,
        fg="#D7E1F2",
        padx=20,
        pady=13,
        anchor="w"
    ).pack(fill="x", padx=8)

side_item("▣   Dashboard")
side_item("▤   Complaints")
side_item("◈   Root Cause Analysis")
side_item("↻   Repeat Prevention")
side_item("▧   Reports")

tk.Label(
    sidebar,
    text="VERSION 1.0",
    font=("Segoe UI", 9),
    bg=NAVY,
    fg="#91A4C4"
).pack(side="bottom", pady=20)


# ================= MAIN CONTENT =================

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

header = tk.Frame(main, bg=BG)
header.pack(fill="x")

tk.Label(
    header,
    text="Dashboard Overview",
    font=("Segoe UI", 23, "bold"),
    bg=BG,
    fg=NAVY
).pack(side="left")

tk.Label(
    header,
    text="GRIEVANCE MANAGEMENT",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=MUTED
).pack(side="right", pady=10)


tk.Label(
    main,
    text="Monitor complaints, identify patterns and prevent repeated issues.",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=(5, 20))


# ================= STAT CARDS =================

stats = tk.Frame(main, bg=BG)
stats.pack(fill="x", pady=5)

def make_card(title, color):
    card = tk.Frame(
        stats,
        bg=WHITE,
        highlightbackground="#E1E7F0",
        highlightthickness=1
    )
    card.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 10),
        bg=WHITE,
        fg=MUTED
    ).pack(anchor="w", padx=16, pady=(15, 5))

    value = tk.Label(
        card,
        text="0",
        font=("Segoe UI", 25, "bold"),
        bg=WHITE,
        fg=color
    )
    value.pack(anchor="w", padx=16, pady=(0, 15))

    return value


total_value = make_card("Total Complaints", BLUE)
repeat_value = make_card("Repeated Patterns", RED)
category_value = make_card("Categories", GREEN)
location_value = make_card("Locations", ORANGE)


# ================= INSIGHTS =================

insight_frame = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground="#E1E7F0",
    highlightthickness=1
)
insight_frame.pack(fill="x", pady=15)

tk.Label(
    insight_frame,
    text="AI INSIGHTS",
    font=("Segoe UI", 12, "bold"),
    bg=WHITE,
    fg=NAVY
).pack(anchor="w", padx=16, pady=(12, 5))

insight_label = tk.Label(
    insight_frame,
    text="Register complaints to view problem patterns.",
    font=("Segoe UI", 10),
    bg=WHITE,
    fg=TEXT,
    justify="left",
    wraplength=850
)
insight_label.pack(anchor="w", padx=16, pady=(0, 15))


# ================= COMPLAINT FORM =================

form = tk.LabelFrame(
    main,
    text="  Register New Complaint  ",
    font=("Segoe UI", 12, "bold"),
    bg=WHITE,
    fg=NAVY,
    padx=15,
    pady=12
)
form.pack(fill="x", pady=8)

tk.Label(form, text="Full Name", bg=WHITE, fg=TEXT).grid(
    row=0, column=0, sticky="w", padx=8, pady=6
)

name_entry = ttk.Entry(form, width=27)
name_entry.grid(row=1, column=0, padx=8, pady=5, sticky="ew")

tk.Label(form, text="Category", bg=WHITE, fg=TEXT).grid(
    row=0, column=1, sticky="w", padx=8, pady=6
)

category_box = ttk.Combobox(
    form,
    values=["Water", "Electricity", "Road", "Education", "Other"],
    state="readonly",
    width=25
)
category_box.grid(row=1, column=1, padx=8, pady=5, sticky="ew")

tk.Label(form, text="Location", bg=WHITE, fg=TEXT).grid(
    row=0, column=2, sticky="w", padx=8, pady=6
)

location_entry = ttk.Entry(form, width=27)
location_entry.grid(row=1, column=2, padx=8, pady=5, sticky="ew")

tk.Label(form, text="Complaint Details", bg=WHITE, fg=TEXT).grid(
    row=2, column=0, sticky="w", padx=8, pady=8
)

complaint_entry = tk.Text(
    form,
    height=3,
    font=("Segoe UI", 10),
    bg="#F8FAFC",
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#DCE4EF"
)
complaint_entry.grid(
    row=3, column=0, columnspan=3,
    sticky="ew", padx=8, pady=5
)

form.columnconfigure(0, weight=1)
form.columnconfigure(1, weight=1)
form.columnconfigure(2, weight=1)


# ================= COMPLAINT TABLE =================

table_frame = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground="#E1E7F0",
    highlightthickness=1
)
table_frame.pack(fill="both", expand=True, pady=12)

table_header = tk.Frame(table_frame, bg=WHITE)
table_header.pack(fill="x", padx=15, pady=12)

tk.Label(
    table_header,
    text="All Complaints",
    font=("Segoe UI", 13, "bold"),
    bg=WHITE,
    fg=NAVY
).pack(side="left")

search_entry = ttk.Entry(table_header, width=25)
search_entry.pack(side="right", padx=5)

columns = ("ID", "Name", "Category", "Location", "Complaint")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

widths = [55, 130, 120, 130, 350]

for col, width in zip(columns, widths):
    table.heading(col, text=col)
    table.column(col, width=width, minwidth=50)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(yscrollcommand=scrollbar.set)

table.pack(side="left", fill="both", expand=True, padx=(12, 0), pady=(0, 12))
scrollbar.pack(side="right", fill="y", pady=(0, 12), padx=(0, 10))


# ================= LOAD DATA =================

def load_complaints(search=""):

    for item in table.get_children():
        table.delete(item)

    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM complaints
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    visible = []

    for record in records:
        if search.lower() in " ".join(
            str(x) for x in record
        ).lower():
            table.insert("", "end", values=record)
            visible.append(record)

    categories = Counter(
        str(row[2]).lower() for row in records
    )

    locations = Counter(
        str(row[3]).lower() for row in records
    )

    patterns = Counter(
        (str(row[2]).lower(), str(row[3]).lower())
        for row in records
    )

    repeated = sum(
        1 for count in patterns.values() if count >= 2
    )

    total_value.config(text=str(len(records)))
    repeat_value.config(text=str(repeated))
    category_value.config(text=str(len(categories)))
    location_value.config(text=str(len(locations)))

    if records:
        common_category, category_count = categories.most_common(1)[0]
        common_location, location_count = locations.most_common(1)[0]

        insight_label.config(
            text=(
                f"Most reported category: {common_category.title()} "
                f"({category_count} complaints)\n"
                f"Most reported location: {common_location.title()} "
                f"({location_count} complaints)\n"
                f"Repeated category-location patterns: {repeated}"
            )
        )
    else:
        insight_label.config(
            text="No complaints available. Register a complaint to begin."
        )


# ================= REGISTER =================

def register_complaint():

    name = name_entry.get().strip()
    category = category_box.get()
    location = location_entry.get().strip()
    complaint = complaint_entry.get("1.0", tk.END).strip()
    ai_result = complete_analysis(
        category,
        location,
        complaint
    )

    root_cause = ai_result["root_cause"]
    similar = ai_result["similar_complaints"]

    if not name or not category or not location or not complaint:
        messagebox.showwarning(
            "Missing Information",
            "Please fill all fields."
        )
        return

    conn = sqlite3.connect("grievance.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (name, category, location, complaint)
        VALUES (?, ?, ?, ?)
    """, (name, category, location, complaint))

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Success",
        "Complaint registered successfully!"
    )

    name_entry.delete(0, tk.END)
    category_box.set("")
    location_entry.delete(0, tk.END)
    complaint_entry.delete("1.0", tk.END)

    load_complaints()


# ================= BUTTONS =================

button_frame = tk.Frame(form, bg=WHITE)
button_frame.grid(row=4, column=0, columnspan=3, sticky="w", padx=8, pady=10)

tk.Button(
    button_frame,
    text="＋  Register Complaint",
    command=register_complaint,
    bg=BLUE,
    fg=WHITE,
    activebackground="#1D4ED8",
    activeforeground=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
).pack(side="left", padx=(0, 10))

tk.Button(
    button_frame,
    text="Search",
    command=lambda: load_complaints(search_entry.get()),
    bg="#E8EEF8",
    fg=NAVY,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
).pack(side="left")

tk.Button(
    button_frame,
    text="Show All",
    command=lambda: (
        search_entry.delete(0, tk.END),
        load_complaints()
    ),
    bg="#E8EEF8",
    fg=NAVY,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
).pack(side="left", padx=10)


# ================= START =================

load_complaints()

root.mainloop()