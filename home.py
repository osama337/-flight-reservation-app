from tkinter import *
from  booking import book_flight
from reservation import reservation

def HomePage(root):
    root.title("Flight Reservation System")
    root.geometry("400x300")

    text = Label(root, text="Welcome to Flight Reservation System", font=("Arial", 14))
    text.pack()

    btn = Button(root, text="Book Flight", width=31, height=2,
                 bg="#e91e63", fg="white", borderwidth=0, pady=20, command=book_flight)
    btn.pack(pady=10)

    btn = Button(root, text="Reservation", width=31, height=2,
                 bg="#e91e63", fg="white", borderwidth=0, pady=20, command= reservation)
    btn.pack(pady=10)

