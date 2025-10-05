from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox

w, h = 500, 500
screen = Tk()

screen.config(background="red")
screen.geometry(f"{w}x{h}")
screen.title("Pizza Order")

Label(screen, text="Supreme Pizza", foreground="black", background="red", font="Consalas 30 bold underline").place(x=w/2, y=40, anchor="center")

frame1 = Frame(screen, width=1000, height=500, border=12)
frame1.place(x=200, y=100)

Label(frame1, text="Select your pizza", foreground="black", background="red", font="Consalas 20 bold").grid(row=0, column=1, padx=10, pady=5)

pizzaCombo = Combobox(frame1, values=["Magarita", "Pepperoni", "Stuffed Crust", "Tandoori Chicken", "Pineapple", "Mushroom", "Vegetable"])
pizzaCombo.grid(row=1, column=2)

Label(frame1, text="Enter Quantity:", background="white", font=("Arial", 14)).grid(row=1, column=0, padx=20, pady=10, sticky="w")
qty_options = list(range(1, 11))
qty_combo = Combobox(frame1, values=qty_options, state="readonly", font=("Arial", 12), width=20)
qty_combo.current(0)
qty_combo.grid(row=1, column=1, padx=20)

size = StringVar(value="S")
Radiobutton(frame1, text="S", value="S", variable=size).grid(row=3, column=1)
Radiobutton(frame1, text="M", value="M", variable=size).grid(row=4, column=1)
Radiobutton(frame1, text="L", value="L", variable=size).grid(row=5, column=1)

Label(frame1, text="Toppings").grid(row=6, column=1)
mushroom = BooleanVar()
jalapeno = BooleanVar()
cheese = BooleanVar()
Checkbutton(frame1, text="Mushroom", variable=mushroom).grid(row=3, column=2)
Checkbutton(frame1, text="Jalapeno", variable=jalapeno).grid(row=4, column=2)
Checkbutton(frame1, text = "Cheese", variable=cheese).grid(row=5, column=2)

def placeOrder():
    pizzaOrder = pizzaCombo.get()
    qty = qty_combo.get()
    sizeOrder = size.get()
    toppings = []
    
    if mushroom.get():
        toppings.append("Mushroom")
    if jalapeno.get():
        toppings.append("Jalapeno")
    if cheese.get():
        toppings.append("Cheese")
    if not toppings:
        toppings.append("No toppings") 

    fullSize = {"S": "small", "M": "medium", "L": "large"}.get(sizeOrder, "small")
    
    order_summary = f"You have ordered {qty} {pizzaOrder} pizza(s), size {fullSize}, with {', '.join(toppings)}."
    Label(frame1, text=order_summary, foreground="black", background="red", font=("Consalas", 14, "bold")).grid(row=7, column=1, padx=10, pady=10)

order_button = Button(screen, text="Place Order", command=placeOrder)
order_button.pack(side=BOTTOM, pady=20)

screen.mainloop()
