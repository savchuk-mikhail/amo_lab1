import tkinter as tk
from tkinter import ttk, messagebox
import linear, branching, cyclic  # Імпорт ваших модулів


def load_data():
    """Функція для зчитування даних з input.txt"""
    try:
        with open("input.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
            if len(lines) >= 8:
                # Очищення та заповнення основних полів
                for entry, val in zip([e_a, e_b, e_c, e_d], lines[:4]):
                    entry.delete(0, tk.END)
                    entry.insert(0, val)

                # Заповнення полів циклу
                e_n.delete(0, tk.END);
                e_n.insert(0, lines[4])
                e_a_lst.delete(0, tk.END);
                e_a_lst.insert(0, lines[5])
                e_b_lst.delete(0, tk.END);
                e_b_lst.insert(0, lines[6])
                e_c_lst.delete(0, tk.END);
                e_c_lst.insert(0, lines[7])
                e_d_lst.delete(0, tk.END);
                e_d_lst.insert(0, lines[8])
                messagebox.showinfo("Успіх", "Дані з input.txt завантажено успішно!")
    except FileNotFoundError:
        messagebox.showerror("Помилка", "Файл input.txt не знайдено!")
    except Exception as e:
        messagebox.showerror("Помилка файлу", f"Не вдалося прочитати дані: {e}")


def run_linear():
    try:
        res = linear.calculate_y1(float(e_a.get()), float(e_b.get()), float(e_c.get()))
        lbl_res.config(text=f"Результат Y1: {res:.4f}", fg="green")
    except Exception as e:
        messagebox.showerror("Помилка", str(e))


def run_branching():
    try:
        val, msg = branching.calculate_y(float(e_a.get()), float(e_b.get()),
                                         float(e_c.get()), float(e_d.get()))
        lbl_res.config(text=f"Результат y: {val:.4f}\n{msg}", fg="blue")
    except Exception:
        messagebox.showerror("Помилка", "Перевірте дані")


def run_cyclic():
    try:
        n = int(e_n.get())
        a = [float(x) for x in e_a_lst.get().split()]
        b = [float(x) for x in e_b_lst.get().split()]
        c = [float(x) for x in e_c_lst.get().split()]
        d = [float(x) for x in e_d_lst.get().split()]
        res = cyclic.calculate_f(n, a, b, c, d)
        lbl_res.config(text=f"Сума f: {res:.4f}", fg="darkgreen")
    except Exception as e:
        messagebox.showerror("Помилка", f"Помилка: {e}")


# Вікно
root = tk.Tk()
root.title("Лабораторна робота №1 - ІО-45")
root.geometry("450x700")

# --- ВЕРХНЄ МЕНЮ (як у прикладі) ---
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Завантажити дані з файлу...", command=load_data)
file_menu.add_separator()
file_menu.add_command(label="Вихід", command=root.quit)
menu_bar.add_cascade(label="Файл", menu=file_menu)
root.config(menu=menu_bar)

# Вкладки
tabs = ttk.Notebook(root)
t1, t2, t3 = ttk.Frame(tabs), ttk.Frame(tabs), ttk.Frame(tabs)
tabs.add(t1, text="Лінійний");
tabs.add(t2, text="Розгалуження");
tabs.add(t3, text="Циклічний")
tabs.pack(expand=1, fill="both")

# Спільні поля (a, b, c, d)
header = tk.Label(root, text="Основні значення (a, b, c, d):", font=("Arial", 10, "bold"))
header.pack(pady=5)
e_a = tk.Entry(root);
e_a.pack();
e_b = tk.Entry(root);
e_b.pack()
e_c = tk.Entry(root);
e_c.pack();
e_d = tk.Entry(root);
e_d.pack()

# --- ВКЛАДКА ЛІНІЙНИЙ ---
tk.Label(t1, text="Y1 = (a/b)³ + (c/2)²", font=("Courier", 12, "bold"), fg="brown").pack(pady=20)
tk.Button(t1, text="Обчислити Y1", command=run_linear, width=15).pack()

# --- ВКЛАДКА РОЗГАЛУЖЕННЯ ---
tk.Label(t2, text="Обчислення за умовами варіанта", font=("Arial", 11)).pack(pady=20)
tk.Button(t2, text="Обчислити y", command=run_branching, width=15).pack()

# --- ВКЛАДКА ЦИКЛІЧНИЙ ---
tk.Label(t3, text="n (кількість):").pack(pady=(10, 0))
e_n = tk.Entry(t3);
e_n.pack()
tk.Label(t3, text="Списки чисел через пробіл (a, b, c, d):", font=("Arial", 9, "italic")).pack(pady=5)
e_a_lst = tk.Entry(t3);
e_a_lst.pack();
e_b_lst = tk.Entry(t3);
e_b_lst.pack()
e_c_lst = tk.Entry(t3);
e_c_lst.pack();
e_d_lst = tk.Entry(t3);
e_d_lst.pack()
tk.Button(t3, text="Обчислити суму f", command=run_cyclic, bg="#e1e1e1").pack(pady=15)

# Поле результату (в нижній частині вікна)
lbl_res = tk.Label(root, text="Результат з'явиться тут", font=("Arial", 11, "bold"), relief="sunken", bd=1, width=40)
lbl_res.pack(pady=20, padx=10)

root.mainloop()