import tkinter as tk

def konwertuj():
    try:
        metry = float(entry_metry.get())
        stopy = metry * 3.28084
        label_wynik.config(text=f"Wynik: {stopy:.2f} stóp")
    except ValueError:
        label_wynik.config(text="Wynik: Błąd - wprowadź liczbę")

root = tk.Tk()
root.title("Konwerter Jednostek")

tk.Label(root, text="Wprowadź wartość (metry):").pack(pady=10)
entry_metry = tk.Entry(root)
entry_metry.pack(pady=5)

tk.Button(root, text="Konwertuj na stopy", command=konwertuj).pack(pady=10)

label_wynik = tk.Label(root, text="Wynik: 0.0 stóp")
label_wynik.pack(pady=10)

root.mainloop()
