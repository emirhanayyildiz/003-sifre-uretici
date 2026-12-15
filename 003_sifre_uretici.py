import random, string, tkinter as tk

root = tk.Tk()
root.title("003 - Şifre Üretici")
root.geometry("320x220")
uzunluk = tk.Spinbox(root, from_=8, to=32, width=5)
uzunluk.pack(pady=10)
ent = tk.Entry(root, width=28, justify="center", font=("Arial", 12))
ent.pack(pady=10)

def uret():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    s = "".join(random.choice(chars) for _ in range(int(uzunluk.get())))
    ent.delete(0, tk.END)
    ent.insert(0, s)

tk.Button(root, text="Şifre Üret", command=uret, bg="#2196F3", fg="white").pack(pady=5)
root.mainloop()