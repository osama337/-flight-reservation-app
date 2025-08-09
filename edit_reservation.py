from tkinter import  Label, Entry, Button ,Toplevel ,END, messagebox
import sqlite3


def edit_reservation(root ,reservation):
    window =Toplevel()
    window.title("Edit Reservation")
    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = []

    for i, label in enumerate(labels):
        Label(window, text=label).grid(row=i, column=0)
        entry = Entry(window)
        entry.insert(0, reservation[i+1])
        entry.grid(row=i, column=1)
        entries.append(entry)

    def update():

        values = [entry.get() for entry in entries] + [reservation[0]]

        try:
            db = sqlite3.connect("flights.db")
            cr = db.cursor()
            cr.execute("""
                UPDATE reservation SET name=?, flight_no=?, departure=?, destination=?, date=?, Seat_no=?
                WHERE id=?
            """, values)
            db.commit()
            db.close()


            for entry in entries:
                entry.delete(0, END)

            messagebox.showinfo("Success", "Reservation updated successfully.")
            window.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation:\n{e}")

    btn = (Button(window, text="Update", command=update))
    btn.grid(row=len(labels), columnspan=2)

