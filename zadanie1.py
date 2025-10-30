import tkinter as tk
from tkinter import messagebox

def submit_form():
    imie = entry_imie.get()
    email = entry_email.get()
    wiek = var_wiek.get()
    zainteresowania = []
    if var_sport.get() == 1:
        zainteresowania.append("Sport")
    if var_ksiazki.get() == 1:
        zainteresowania.append("Książki")
    uwagi = text_uwagi.get("1.0", "end-1c")

    komunikat = f"Imię: {imie}\nEmail: {email}\nWiek: {wiek}\nZainteresowania: {', '.join(zainteresowania)}\nUwagi: {uwagi}"

    messagebox.showinfo("Dane Rejestracyjne", komunikat)

root = tk.Tk()
root.title("Formularz Rejestracyjny")
root.geometry("400x500")

var_wiek = tk.StringVar(value="18-30")
var_sport = tk.IntVar()
var_ksiazki = tk.IntVar()

tk.Label(root, text="Imię:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_imie = tk.Entry(root, width=30)
entry_imie.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_email = tk.Entry(root, width=30)
entry_email.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Wiek (Kategoria):").grid(row=2, column=0, padx=10, pady=5, sticky="w")
tk.Radiobutton(root, text="18-30", variable=var_wiek, value="18-30").grid(row=3, column=0, sticky="w", padx=20)
tk.Radiobutton(root, text="31-50", variable=var_wiek, value="31-50").grid(row=4, column=0, sticky="w", padx=20)
tk.Radiobutton(root, text="50+", variable=var_wiek, value="50+").grid(row=5, column=0, sticky="w", padx=20)

tk.Label(root, text="Zainteresowania:").grid(row=6, column=0, padx=10, pady=5, sticky="w")
tk.Checkbutton(root, text="Sport", variable=var_sport).grid(row=7, column=0, sticky="w", padx=20)
tk.Checkbutton(root, text="Książki", variable=var_ksiazki).grid(row=8, column=0, sticky="w", padx=20)

tk.Label(root, text="Uwagi:").grid(row=9, column=0, padx=10, pady=5, sticky="w")
text_uwagi = tk.Text(root, width=30, height=5)
text_uwagi.grid(row=9, column=1, padx=10, pady=5)

tk.Button(root, text="Zarejestruj", command=submit_form, bg="#4CAF50", fg="white").grid(row=10, column=0, columnspan=2, pady=20)

root.mainloop()
