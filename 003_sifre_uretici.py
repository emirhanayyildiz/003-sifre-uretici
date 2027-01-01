import secrets
import string


def generate_password(length: int = 16) -> str:
    """Generate a password using Python's cryptographically secure RNG."""
    if isinstance(length, bool) or not isinstance(length, int):
        raise ValueError("Şifre uzunluğu tam sayı olmalıdır.")
    if not 8 <= length <= 64:
        raise ValueError("Şifre uzunluğu 8 ile 64 arasında olmalıdır.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def run_app():
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("003 - Şifre Üretici")
    root.geometry("340x230")
    tk.Label(root, text="Şifre uzunluğu (8–64)").pack(pady=(12, 2))
    length_input = tk.Spinbox(root, from_=8, to=64, width=5)
    length_input.delete(0, tk.END)
    length_input.insert(0, "16")
    length_input.pack(pady=6)
    output = tk.Entry(root, width=34, justify="center", font=("Arial", 12))
    output.pack(pady=10)

    def generate():
        try:
            password = generate_password(int(length_input.get()))
        except ValueError as exc:
            messagebox.showerror("Hata", str(exc))
            return
        output.delete(0, tk.END)
        output.insert(0, password)

    tk.Button(
        root,
        text="Şifre Üret",
        command=generate,
        bg="#2196F3",
        fg="white",
    ).pack(pady=5)
    root.mainloop()


if __name__ == "__main__":
    run_app()
