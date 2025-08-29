import tkinter as tk

def limpiar():
    tbcelsius.delete(0, tk.END)
    tbfahrenheit.delete(0, tk.END)
    tbkelvin.delete(0, tk.END)
    
def calcular_temp():
    if tbcelsius.get() or tbfahrenheit.get() or tbkelvin.get():
        try:
            if tbcelsius.get():
                ce=float(tbcelsius.get())
                fa=(ce*9/5)+32
                tbfahrenheit.delete(0, tk.END)  
                tbfahrenheit.insert(0,f"{fa:.2f}") 
                ke=ce+273.15
                tbkelvin.delete(0, tk.END) 
                tbkelvin.insert(0,f"{ke:.2f}") 
            elif tbfahrenheit.get():
                fa=float(tbfahrenheit.get())
                ce=(fa-32)*5/9
                tbcelsius.delete(0, tk.END)
                tbcelsius.insert(0,f"{ce:.2f}")
                ke=(fa-32)*5/9 + 273.15
                tbkelvin.delete(0, tk.END)
                tbkelvin.insert(0,f"{ke:.2f}") 
                
            elif tbkelvin.get():
                ke=float(tbkelvin.get())
                ce=ke-273.15
                tbcelsius.delete(0, tk.END)
                tbcelsius.insert(0,f"{ce:.2f}")
                fa=(ke-273.15)*9/5 + 32
                tbfahrenheit.delete(0, tk.END)
                tbfahrenheit.insert(0,f"{fa:.2f}")
        except ValueError:
            messagebox.showerror("error", "ingrese algo al menos un numero")
    else:
        messagebox.showwarning("advertencia", "ingrese algo")

from tkinter import messagebox
window = tk.Tk()
window.title("conversoin temperatura")

lbcelsius=tk.Label(window, text= "celsius")
lbcelsius.grid(row=1, column=0, padx=10, pady=10)


lbkelvin=tk.Label(window, text= "kelvin")
lbkelvin.grid(row=2, column=0, padx=10, pady=10)

lbfahrenheit=tk.Label(window, text= "fahrenheit")
lbfahrenheit.grid(row=3, column=0, padx=10, pady=10)

tbcelsius=tk.Entry(window)
tbfahrenheit=tk.Entry(window)
tbkelvin=tk.Entry(window)

tbcelsius.grid(row=1, column=1, padx=10, pady=10)
tbfahrenheit.grid(row=2, column=1, padx=10, pady=10)
tbkelvin.grid(row=3, column=1, padx=10, pady=10)

btncalc= tk.Button(window, text="calcular", command=calcular_temp)
btnclear= tk.Button(window, text="limpiar", command=limpiar)

btncalc.grid(row=4, column=0, pady=10)

btnclear.grid(row=5, column=0, pady=10)

window.mainloop()
