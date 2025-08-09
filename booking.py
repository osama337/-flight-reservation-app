import sqlite3
from home import *
from tkinter import messagebox
from tkcalendar import DateEntry

def book_flight():
    def send():
        db = sqlite3.connect("Flights.db")
        cr = db.cursor()
        cr.execute("INSERT INTO reservation (name, destination, date, flight_no,departure,Seat_no) VALUES (?, ?, ?, ?, ?, ?)",
               (name_input.get(), destination.get(), date_picker.get(), number_of_destination.get(),departure.get(),seat_number.get()))
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Booking submit successfully.")


    booking_window =Tk()
    booking_window.title("Book Flight")
    booking_window.geometry("600x650")

    the_text = Label(booking_window, text="name", height=1, font=("Arial", 30))
    the_text.grid(row=0, column=0, pady=20)
    name_input = Entry(booking_window, width=10, font=("Arial", 30))
    name_input.grid(row=0, column=1, pady=20)

    the_text = Label(booking_window, text="destination", height=1, font=("Arial", 30))
    the_text.grid(row=2, column=0, pady=20)
    destination = Entry(booking_window, width=10, font=("Arial", 30))
    destination.grid(row=2, column=1, pady=20)

    the_text = Label(booking_window,text= "departure" , height=1,font=("Arial",30))
    the_text.grid(row=4, column=0, pady=20)
    departure = Entry(booking_window, width = 10, font=("Arial",30))
    departure.grid(row=4, column=1, pady=20)

    the_text = Label(booking_window,text= "Flight number" , height=1,font=("Arial",30))
    the_text.grid(row=6, column=0, pady=20)
    number_of_destination = Entry(booking_window, width = 10, font=("Arial",30))
    number_of_destination.grid(row=6, column=1, pady=20)

    the_text = Label(booking_window,text= "Seat Number" , height=1,font=("Arial",30))
    the_text.grid(row=8, column=0, pady=20)
    seat_number = Entry(booking_window, width = 10, font=("Arial",30))
    seat_number.grid(row=8, column=1, pady=20)


    the_text = Label(booking_window, text="date", height=1, font=("Arial", 30), width=10)
    the_text.grid(row=10, column=0, pady=20)
    date_picker = DateEntry(booking_window, width=20, background='darkblue',height = 2,
                            foreground='white', borderwidth=2, date_pattern='y-mm-dd')
    date_picker.grid(row=10, column=1, pady=20)

    button = Button(booking_window, text="Submit", font=("Arial", 16), bg="#2196F3", fg="white", command= send)
    button.grid(row=12,column=1 ,pady=20)


