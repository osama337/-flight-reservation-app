import sqlite3
from tkinter import *
from tkinter import ttk, messagebox
from edit_reservation import edit_reservation

def reservation():
    window = Tk()
    window.title("Reservation")
    window.geometry("845x280")

    tree = ttk.Treeview(window, columns=("ID", "Name", "Flight", "Departure", "Destination", "Date", "Seat"), show="headings")
    for col in tree["columns"]:
        tree.heading(col, text=col)
        tree.column(col, width=120)
    tree.grid(row=0, column=0, columnspan=3)

    def load_data():
        tree.delete(*tree.get_children())
        db = sqlite3.connect("flights.db")
        cr = db.cursor()
        cr.execute("SELECT * FROM reservation")
        rows = cr.fetchall()
        db.close()
        for row in rows:
            tree.insert("", "end", values=row)

    def delete_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a reservation to delete.")
            return
        item = tree.item(selected)
        reservation_id = item["values"][0]

        db = sqlite3.connect("flights.db")
        cr = db.cursor()
        cr.execute("DELETE FROM reservation WHERE id=?", (reservation_id,))
        db.commit()
        db.close()
        load_data()

    def edit_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a reservation to edit.")
            return
        item = tree.item(selected)
        row = item["values"]
        edit_reservation(window, row)

    btn = Button(window, text="Edit Selected", command=edit_selected)
    btn.grid(row=1, column=0, pady=10)
    btn = Button(window, text="Delete Selected", command=delete_selected)
    btn.grid(row=1, column=1, pady=10)
    btn = Button(window, text="Refresh", command=load_data)
    btn.grid(row=1, column=2, pady=10)

    load_data()
    window.mainloop()
