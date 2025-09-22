import tkinter as tk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from Models import *
from tkinter import messagebox, ttk, filedialog

# nauczyciele
teachers = [
    Teacher("Jan", "Kowalski", "Matematyka"),
    Teacher("Anna", "Nowak", "Fizyka"),
    Teacher("Piotr", "Zieliński", "Informatyka")
]

# grupy
groups = [
    School_Group("1A"),
    School_Group("1B"),
    School_Group("2A"),
]

# 1a
groups[0].students = [
    Student("Kasia", "Nowak", "12345678901"),
    Student("Bartek", "Zieliński", "12345678902"),
    Student("Ola", "Kowalczyk", "12345678903"),
    Student("Anna", "Mazur", "12345678910"),
    Student("Piotr", "Kamiński", "12345678911"),
    Student("Tymon", "Maj", "12345678917"),
    Student("Milena", "Król", "12345678918"),
    Student("Jan", "Pawlak", "12345678919"),
    Student("Weronika", "Górska", "12345678920"),
    Student("Maciej", "Sikora", "12345678921")
]

# 1b
groups[1].students = [
    Student("Michał", "Lewandowski", "12345678904"),
    Student("Karolina", "Jankowska", "12345678905"),
    Student("Tomek", "Wójcik", "12345678906"),
    Student("Zuzanna", "Witkowska", "12345678912"),
    Student("Kacper", "Dąbrowski", "12345678913"),
    Student("Amelia", "Szymańska", "12345678914"),
    Student("Natalia", "Wróbel", "12345678922"),
    Student("Dominik", "Kubiak", "12345678923"),
    Student("Igor", "Lis", "12345678924"),
    Student("Martyna", "Sadowska", "12345678925")
]

# 2a
groups[2].students = [
    Student("Natalia", "Krawczyk", "12345678907"),
    Student("Wiktor", "Zając", "12345678908"),
    Student("Julia", "Piotrowska", "12345678909"),
    Student("Igor", "Kaczmarek", "12345678915"),
    Student("Lena", "Baran", "12345678916"),
    Student("Paulina", "Czarnecka", "12345678926"),
    Student("Oskar", "Głowacki", "12345678927"),
    Student("Alicja", "Michalak", "12345678928"),
    Student("Jakub", "Kowal", "12345678929"),
    Student("Helena", "Wilk", "12345678930")
]

# losowe dodwanie ocen i frekfencji
grade_numbers = [2, 3, 4, 5, 6]
grade_descriptions = ["sprawdzian", "kartkówka", "praca domowa"]
attendance_statuses = ["obecny", "nieobecny", "spóźniony", "usprawiedliwiony"]

for group in groups:
    for student in group.students:
        for i in range(5):
            number = random.choice(grade_numbers)
            description = random.choice(grade_descriptions)
            student.grades.append(Grade(number, description))

        student.add_Attendance("20-05-2025", random.choice(attendance_statuses))
        student.add_Attendance("21-05-2025", random.choice(attendance_statuses))
        student.add_Attendance("22-05-2025", random.choice(attendance_statuses))


def show_groups(teacher):
    global grbox, studenttree
    clear_window()

def logIn():
    login = entry_login.get()
    password = entry_haslo.get()

    for teacher in teachers:
        if teacher.login == login:
            if teacher.check_password(password):
                show_groups(teacher)
                return messagebox.showinfo("Sukces", f"Zalogowano jako {teacher.name} ({teacher.subject_name})")
            else:
               return  messagebox.showerror("Błąd", "Nieprawidłowe hasło")
    return messagebox.showerror("Błąd", "Nie znaleziono loginu")

def load_students(event=None):
    selected_name = grbox.get()
    for group in groups:
        if group.group_name == selected_name:
            studenttree.delete(*studenttree.get_children())
            for student in group.students:
                studenttree.insert("", "end", values=(student.name, student.surname, student.pesel, 'tak' if student.is_at_risk() else "nie" )) #!
            break


def show_groups(teacher):
    global grbox, studenttree, button_frame  # Dodaj button_frame do zmiennych globalnych
    clear_window()
    root.title(f"Lebabrus – {teacher.name}, wybierz klasę")

    tk.Label(root, text=f"Witaj {teacher.name}!").pack(pady=5)
    tk.Label(root, text="Wybierz grupę:").pack(pady=5)

    grbox = ttk.Combobox(root, values=[group.group_name for group in groups])
    grbox.pack(pady=5)
    grbox.bind("<<ComboboxSelected>>", load_students)

    columns = ("imie", "nazwisko", "pesel", "Czy zagrożony?")
    studenttree = ttk.Treeview(root, columns=columns, show="headings", selectmode='browse')
    for col in columns:
        studenttree.heading(col, text=col)
    studenttree.pack(fill='both', pady=10)

    button_frame = ttk.Frame(root)
    button_frame.pack(pady=10)

    ttk.Button(button_frame, text="Oceny", command=show_grades).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Obecność", command=show_attendance).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Statystyki", command=show_stats).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Raport", command=export_to_excel).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Dodaj studenta", command=add_student).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Usuń studenta", command=delete_student).pack(side='left', padx=5)
    ttk.Button(button_frame, text="Edytuj studenta", command=edit_student).pack(side='left', padx=5)

def add_student():
    group_name = grbox.get()
    selected_group = next((g for g in groups if g.group_name == group_name), None)
    if not selected_group:
        messagebox.showwarning("Błąd", "Wybierz grupę")
        return

    window = tk.Toplevel(root)
    window.title("Dodaj studenta")

    tk.Label(window, text = "Imię:").grid(row=0, column=0, padx=5, pady=5)
    name = tk.Entry(window)
    name.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(window, text = "Nazwisko:").grid(row=1, column=0, padx=5, pady=5)
    nazwisko = tk.Entry(window)
    nazwisko.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(window, text = "Pesel:").grid(row=2, column=0, padx=5, pady=5)
    pesel = tk.Entry(window)
    pesel.grid(row=2, column=1, padx=5, pady=5)

    def save():
        try:
            selected_group.add_Student(name.get(), nazwisko.get(), pesel.get())
            load_students()
            window.destroy()
        except ValueError as e:
            messagebox.showwarning("błąd, wprowadzone dane mogą być nieprawidłowe", str(e))

    ttk.Button(window, text="Zapisz", command=save).grid(row=3, columnspan=2, pady=10)
def delete_student():
    selected_person = studenttree.selection()
    if not selected_person:
        messagebox.showwarning("Błąd", "Wybierz studenta")
        return

    pesel = studenttree.item(selected_person[0])["values"][2]
    group_name = grbox.get()
    selected_group = next((g for g in groups if g.group_name == group_name), None)

    try:
        selected_group.remove_Student(pesel)
        load_students()
    except ValueError as e:
        messagebox.showerror("błąd usuwania", str(e))

def edit_student():
    selected_person = studenttree.selection()
    if not selected_person:
        messagebox.showwarning("Błąd", "Wybierz studenta")
        return
    pesel = studenttree.item(selected_person[0])["values"][2]
    group_name = grbox.get()
    selected_group = next((g for g in groups if g.group_name == group_name), None)

    window = tk.Toplevel(root)
    window.title("Edytuj studenta")

    tk.Label(window, text="Nowe imię:").grid(row=0, column=0, padx=5, pady=5)
    name_entry = tk.Entry(window)
    name_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(window, text="Nowe nazwisko:").grid(row=1, column=0, padx=5, pady=5)
    surname_entry = tk.Entry(window)
    surname_entry.grid(row=1, column=1, padx=5, pady=5)

    def save():
        try:
            selected_group.edit_Student(pesel, name_entry.get(), surname_entry.get())
            load_students()
            window.destroy()
        except ValueError as e:
            messagebox.showerror("Błąd zapisu, wprowadzone dane mogą być nieprawidłowe", str(e))

    ttk.Button(window, text="Zapisz", command=save).grid(row=2, columnspan=2, pady=10)


def get_selected_student() -> str:
    selected_item = studenttree.selection()
    if not selected_item:
        messagebox.showwarning("Błąd", "Wybierz studenta z listy.")
        return None

    pesel = str(studenttree.item(selected_item[0])["values"][2])
    return pesel


def show_grades():
    pesel = get_selected_student()
    group_name = grbox.get()

    for group in groups:
        if group.group_name == group_name:
            for student in group.students:
                if student.pesel == pesel:
                    window = tk.Toplevel(root)
                    window.title("Oceny")

                    def update_average():
                        avg = student.grade_average()
                        avg_label.config(text=f"Średnia ocen: {avg:.2f}")

                    def add_grade():
                        add_window = tk.Toplevel(window)
                        add_window.title("Dodaj ocenę")

                        tk.Label(add_window, text="Ocena (1-6):").grid(row=0, column=0, padx=5, pady=5)
                        grade_var = tk.IntVar()
                        ttk.Combobox(add_window, textvariable=grade_var, values=list(range(1,7))).grid(row=0, column=1, padx=5, pady=5)

                        tk.Label(add_window, text="Typ oceny:").grid(row=1, column=0, padx=5, pady=5)
                        type_var = tk.StringVar()
                        ttk.Combobox(add_window, textvariable=type_var, values=Grade.allowed_descriptions).grid(row=1, column=1, padx=5, pady=5)

                        def save():
                            try:
                                student.add_Grade(grade_var.get(), type_var.get())
                                grades_listbox.insert("end", f"{grade_var.get()} - {type_var.get()}")
                                update_average()
                                add_window.destroy()
                            except Exception as e:
                                messagebox.showerror("Błąd", str(e))

                        ttk.Button(add_window, text="Zapisz", command=save).grid(row=2, columnspan=2, pady=10)

                    def delete_grade():
                        selected = grades_listbox.curselection()
                        if not selected:
                            return messagebox.showwarning("Błąd", "Wybierz ocenę do usunięcia.")

                        index = selected[0]
                        student.grades.pop(index)
                        grades_listbox.delete(index)
                        update_average()

                    def edit_grade():
                        selected = grades_listbox.curselection()
                        if not selected:
                            return messagebox.showwarning("Błąd", "Wybierz ocenę do edycji.")

                        index = selected[0]
                        old_grade = student.grades[index]

                        edit_window = tk.Toplevel(window)
                        edit_window.title("Edytuj ocenę")

                        tk.Label(edit_window, text="Ocena (1-6):").grid(row=0, column=0, padx=5, pady=5)
                        grade_var = tk.IntVar(value=old_grade.number)
                        ttk.Combobox(edit_window, textvariable=grade_var, values=list(range(1,7))).grid(row=0, column=1, padx=5, pady=5)

                        tk.Label(edit_window, text="Typ oceny:").grid(row=1, column=0, padx=5, pady=5)
                        type_var = tk.StringVar(value=old_grade.description)
                        ttk.Combobox(edit_window, textvariable=type_var, values=Grade.allowed_descriptions).grid(row=1, column=1, padx=5, pady=5)

                        def save():
                            try:
                                student.edit_Grade(index, grade_var.get(), type_var.get())
                                grades_listbox.delete(index)
                                grades_listbox.insert(index, f"{grade_var.get()} - {type_var.get()}")
                                update_average()
                                edit_window.destroy()
                            except Exception as e:
                                messagebox.showerror("Błąd", str(e))

                        ttk.Button(edit_window, text="Zapisz", command=save).grid(row=2, columnspan=2, pady=10)

                    top_frame = ttk.Frame(window)
                    top_frame.pack(pady=5)

                    ttk.Button(top_frame, text="Dodaj", command=add_grade).pack(side='left', padx=5)
                    ttk.Button(top_frame, text="Usuń", command=delete_grade).pack(side='left', padx=5)
                    ttk.Button(top_frame, text="Edytuj", command=edit_grade).pack(side='left', padx=5)

                    mid_frame = ttk.Frame(window)
                    mid_frame.pack(fill='both', expand=True)

                    grades_listbox = tk.Listbox(mid_frame)
                    grades_listbox.pack(fill='both', expand=True, padx=5, pady=5)

                    for grade in student.grades:
                        grades_listbox.insert("end", f"{grade.number} - {grade.description}")

                    bottom_frame = ttk.Frame(window)
                    bottom_frame.pack(pady=5)
                    avg_label = ttk.Label(bottom_frame, text=f"Średnia ocen: {student.grade_average():.2f}")
                    avg_label.pack()

                    break

def show_attendance():
    pesel = get_selected_student()
    group_name = grbox.get()

    for group in groups:
        if group.group_name == group_name:
            for student in group.students:
                if student.pesel == pesel:
                    window = tk.Toplevel(root)
                    window.title(f"Frekwencja {student.name} {student.surname}")

                    columns = ("data", "status")
                    tree = ttk.Treeview(window, columns=columns, show="headings")
                    tree.heading("data", text="Data")
                    tree.heading("status", text="Status")
                    tree.pack(fill='both', expand=True)

                    def add_attendance():
                        add_window = tk.Toplevel(window)
                        add_window.title("Dodaj obecność")

                        tk.Label(add_window, text="Typ:").grid(row=0, column=1, padx=5, pady=5)
                        type = tk.StringVar()
                        ttk.Combobox(add_window, textvariable=type, values= ["obecny", "nieobecny", "spóźniony", "usprawiedliwiony"]).grid(row=1, column=1, padx=5, pady=5)

                        tk.Label(add_window, text="Data:").grid(row=0, column=0, padx=5, pady=5)
                        date = tk.StringVar()
                        tk.Entry(add_window, textvariable=date).grid(row=1, column=0, padx=5, pady=5)

                        def save():
                            try:
                                datetime.datetime.strptime(date.get(), "%d-%m-%Y")
                                student.add_Attendance(date.get(), type.get())
                                tree.insert("", "end", values=(date.get(), type.get()))
                                add_window.destroy()
                            except ValueError:
                                messagebox.showerror("Błąd", "Data musi być w formacie DD-MM-RRRR (np. 20-05-2025)")

                        ttk.Button(add_window, text="Zapisz", command=save).grid(row=2, columnspan=2, pady=10)

                    def edit_attendence():
                        selected_attendence = tree.selection()
                        if not selected_attendence:
                            return messagebox.showerror("Błąd", "Nie zaznaczono żadnej obecności do edycji.")


                        values = tree.item(selected_attendence[0])["values"]
                        selected_date = values[0]
                        selected_status = values[1]

                        add_window = tk.Toplevel(window)
                        add_window.title(f"Edytuj obecność z {selected_date}")

                        tk.Label(add_window, text="Typ:").grid(row=0, column=0, padx=5, pady=5)
                        type_var = tk.StringVar(value=selected_status)
                        ttk.Combobox(add_window, textvariable=type_var,values=["obecny", "nieobecny", "spóźniony", "usprawiedliwiony"]).grid(row=0,column=1,padx=5,pady=5)

                        def save_edit():
                            new_type = type_var.get()
                            tree.item(selected_attendence[0], values=(selected_date, new_type))
                            student.attendance[selected_date] = new_type
                            add_window.destroy()

                        ttk.Button(add_window, text="Zapisz", command=save_edit).grid(row=1, columnspan=2, pady=10)

                    def delete_attendance():
                        selected = tree.selection()
                        if not selected:
                            return messagebox.showerror("Błąd", "Najpierw zaznacz obecność do usunięcia.")


                        confirm = messagebox.askyesno("Potwierdź", "Czy na pewno chcesz usunąć wybraną obecność?")
                        if not confirm:
                            return

                        item = selected[0]
                        values = tree.item(item)["values"]
                        selected_date = values[0]

                        tree.delete(item)

                        if selected_date in student.attendance:
                            del student.attendance[selected_date]


                    top_frame = ttk.Frame(window)
                    top_frame.pack(pady=5)

                    ttk.Button(top_frame, text="Dodaj", command=add_attendance).pack(side='left', padx=5)
                    ttk.Button(top_frame, text="Usuń", command=delete_attendance).pack(side='left', padx=5)
                    ttk.Button(top_frame, text="Edytuj", command=edit_attendence).pack(side='left', padx=5)



                    for date, status in student.attendance.items():
                        tree.insert("", "end", values=(date, status))


                    break

def show_stats():
    pesel = get_selected_student()
    group_name = grbox.get()

    student = None
    selected_group = None
    for group in groups:
        if group.group_name == group_name:
            selected_group = group
            for s in group.students:
                if s.pesel == pesel:
                    student = s
                    break

    if not student or not selected_group:
        return messagebox.showerror("błąd, Wybierz studenta i grupę")


    stats_window = tk.Toplevel(root)
    stats_window.title("Statystyki")

    notebook = ttk.Notebook(stats_window)
    notebook.pack(fill='both', expand=True)

    student_frame = ttk.Frame(notebook)
    notebook.add(student_frame, text="Statystyki studenta")

    class_frame = ttk.Frame(notebook)
    notebook.add(class_frame, text="Statystyki grupy")


    grade_type = {}
    for grade in student.grades:
        if grade.description  not in grade_type:
            grade_type[grade.description] = []
        grade_type[grade.description].append(grade.number)

    attendance_count = {
        'obecny': 0,
        'nieobecny': 0,
        'spóźniony': 0,
        'usprawiedliwiony': 0
    }
    for status in student.attendance.values():
        attendance_count[status] += 1

    student_figure = Figure(figsize=(10, 8), dpi=100)

    ax1 = student_figure.add_subplot(221)
    labels = list(grade_type.keys())
    values = [len(grades) for grades in grade_type.values()]
    ax1.bar(labels, values)
    ax1.set_title('liczba ocen danego typu')

    ax2 = student_figure.add_subplot(222)
    averages = [sum(grades) / len(grades) for grades in grade_type.values()]
    ax2.bar(labels, averages)
    ax2.set_title('Średnie dla danych typów ocen')

    ax3 = student_figure.add_subplot(223)
    attendance_labels = [k for k, v in attendance_count.items() if v > 0]
    attendance_values = [v for k, v in attendance_count.items() if v > 0]
    ax3.pie(attendance_values, labels=attendance_labels, autopct='%1.1f%%')
    ax3.set_title('Frekwencja')

    canvas_student = FigureCanvasTkAgg(student_figure, master=student_frame)
    canvas_student.draw()
    canvas_student.get_tk_widget().pack(fill='both', expand=True)

    class_grades = []
    class_attendance = {
        'obecny': 0,
        'nieobecny': 0,
        'spóźniony': 0,
        'usprawiedliwiony': 0
    }
    at_risk_count = 0

    for s in selected_group.students:
        class_grades.extend([grade.number for grade in s.grades])
        for status in s.attendance.values():
            class_attendance[status] += 1
        if s.is_at_risk():
            at_risk_count += 1

    fig_class = Figure(figsize=(10, 8), dpi=100)

    ax1 = fig_class.add_subplot(221)
    grade_counts = {i: class_grades.count(i) for i in range(1, 7)}
    ax1.bar(grade_counts.keys(), grade_counts.values())
    ax1.set_title('Rozkład ocen w klasie')
    ax1.set_xlabel('Ocena')
    ax1.set_ylabel('Liczba')

    try:
        ax2 = fig_class.add_subplot(222)
        ax2.pie(class_attendance.values(), labels=class_attendance.keys(), autopct='%1.1f%%')
        ax2.set_title('Frekwencja klasy')
    except SystemError:
        raise SystemError("Nie ma żadnych uczniów w klasie")

    ax3 = fig_class.add_subplot(223)
    risk_labels = ['Zagrożeni', 'Bez zagrożenia']
    risk_values = [at_risk_count, len(selected_group.students) - at_risk_count]
    ax3.pie(risk_values, labels=risk_labels, autopct='%1.1f%%')
    ax3.set_title('Uczniowie zagrożeni')

    canvas_class = FigureCanvasTkAgg(fig_class, master=class_frame)
    canvas_class.draw()
    canvas_class.get_tk_widget().pack(fill='both', expand=True)


def export_to_excel():
    wb = Workbook()
    ws = wb.active
    ws.title = "Raport"

    ws.append(["Imie", "Nazwisko", "Pesel", "Oceny", "Frekwencja"])
    for group in groups:
        for student in group.students:
            grades = ", ".join(f"{grade.number} - {grade.description}" for grade in student.grades)
            attendance = ", ".join(f"{date} - {status}" for date, status in student.attendance.items())
            ws.append([student.name, student.surname, student.pesel, grades, attendance])
    for col in range(1, 6):
        ws.column_dimensions[get_column_letter(col)].width = 20

    path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")])
    if path:
        wb.save(path)
        messagebox.showinfo("Sukces", f"Zapisano raport do pliku {path}!")

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


root = tk.Tk()
root.title("Lirbus Syberia - logowanie")

icon = tk.PhotoImage(file="lirbusSyberia.png")
root.iconphoto(True, icon)
tk.Label(root, image=icon).pack(pady=10)

tk.Label(root, text="Login:").pack()
entry_login = tk.Entry(root)
entry_login.pack()

tk.Label(root, text="Hasło:").pack()
entry_haslo = tk.Entry(root, show="*")
entry_haslo.pack()

tk.Button(root, text="Zaloguj", command=logIn).pack(pady=10)

root.mainloop()