import tkinter as tk
from tkinter import ttk, messagebox

def assign_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

class StudentGradingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grading System")
        self.root.geometry("820x540")
        self.root.configure(bg="white")

        self.students = {}

        style = ttk.Style()
        style.theme_use('clam')  # modern theme
        style.configure("TNotebook", background="white", borderwidth=0)
        style.configure("TNotebook.Tab", background="white", padding=[12, 8], font=("Arial", 11, "bold"), foreground="green")
        style.map("TNotebook.Tab", background=[("selected", "green")], foreground=[("selected", "white")])

        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), foreground="green")
        style.configure("Treeview", font=("Arial", 10), rowheight=25, fieldbackground="white", background="white")
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both', padx=15, pady=15)

        self.create_tab_student_input()
        self.create_tab_summary()

    def create_tab_student_input(self):
        self.tab_input = tk.Frame(self.notebook, bg="white")
        self.notebook.add(self.tab_input, text="Input Student Data")

        title = tk.Label(self.tab_input, text="Student Grading System", font=("Arial", 20, "bold"), fg="green", bg="white")
        title.pack(pady=(15, 10))

        form_frame = tk.Frame(self.tab_input, bg="white")
        form_frame.pack(pady=10)

        # Helper function to create label-entry pairs centered horizontally
        def create_row(label_text, row):
            label = tk.Label(form_frame, text=label_text, font=("Arial", 12), bg="white", fg="green", anchor="e", width=18)
            label.grid(row=row, column=0, padx=(0,10), pady=6)
            entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
            entry.grid(row=row, column=1, pady=6)
            return entry

        self.entry_name = create_row("Student Name:", 0)
        self.entry_id = create_row("Student ID:", 1)
        self.entry_program = create_row("Program of Study:", 2)
        self.entry_num_courses = create_row("Number of Courses:", 3)

        self.btn_create_courses = tk.Button(form_frame, text="Create Course Fields", bg="green", fg="white",
                                            font=("Arial", 12, "bold"), command=self.create_course_fields)
        self.btn_create_courses.grid(row=4, column=0, columnspan=2, pady=15, ipadx=10, ipady=5)

        self.courses_frame = tk.Frame(self.tab_input, bg="white")
        self.courses_frame.pack(pady=5)

        self.btn_submit = tk.Button(self.tab_input, text="Submit Student Data", bg="green", fg="white",
                                    font=("Arial", 12, "bold"), command=self.submit_student)
        self.btn_submit.pack(pady=15, ipadx=10, ipady=6)

    def create_course_fields(self):
        for widget in self.courses_frame.winfo_children():
            widget.destroy()

        try:
            n = int(self.entry_num_courses.get())
            if n <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a positive integer for the number of courses.")
            return

        self.course_entries = []

        header_frame = tk.Frame(self.courses_frame, bg="white")
        header_frame.pack(pady=(0, 5))
        tk.Label(header_frame, text="Course Name", font=("Arial", 12, "bold"), fg="green", bg="white", width=35).grid(row=0, column=0, padx=15)
        tk.Label(header_frame, text="Score (0-100)", font=("Arial", 12, "bold"), fg="green", bg="white", width=15).grid(row=0, column=1)

        self.entries_frame = tk.Frame(self.courses_frame, bg="white")
        self.entries_frame.pack()

        for i in range(n):
            c_name = tk.Entry(self.entries_frame, font=("Arial", 12), width=40)
            c_score = tk.Entry(self.entries_frame, font=("Arial", 12), width=15)

            c_name.grid(row=i, column=0, pady=4, padx=15)
            c_score.grid(row=i, column=1, pady=4)

            self.course_entries.append((c_name, c_score))

    def submit_student(self):
        name = self.entry_name.get().strip()
        sid = self.entry_id.get().strip()
        program = self.entry_program.get().strip()

        if not name or not sid or not program:
            messagebox.showerror("Missing Data", "Please fill in Student Name, ID, and Program of Study.")
            return

        if not hasattr(self, "course_entries") or not self.course_entries:
            messagebox.showerror("No Courses", "Please create course fields and enter course data.")
            return

        courses = []
        for c_name_entry, c_score_entry in self.course_entries:
            course_name = c_name_entry.get().strip()
            try:
                score = float(c_score_entry.get().strip())
            except ValueError:
                messagebox.showerror("Invalid Score", "Please enter valid numeric scores between 0 and 100.")
                return
            if not course_name:
                messagebox.showerror("Missing Course Name", "Please fill in all course names.")
                return
            if not (0 <= score <= 100):
                messagebox.showerror("Invalid Score", "Scores must be between 0 and 100.")
                return
            courses.append({"course_name": course_name, "score": score})

        total = sum(c["score"] for c in courses)
        avg = total / len(courses)
        grade = assign_grade(avg)

        key = f"{name} ({sid})"
        self.students[key] = {
            "program": program,
            "courses": courses,
            "total": total,
            "average": avg,
            "grade": grade
        }

        messagebox.showinfo("Success", f"Data for {key} saved.\nAverage: {avg:.2f}\nGrade: {grade}")
        self.clear_entries()
        self.update_summary_tab()

    def clear_entries(self):
        self.entry_name.delete(0, tk.END)
        self.entry_id.delete(0, tk.END)
        self.entry_program.delete(0, tk.END)
        self.entry_num_courses.delete(0, tk.END)
        if hasattr(self, "course_entries"):
            for c_name_entry, c_score_entry in self.course_entries:
                c_name_entry.destroy()
                c_score_entry.destroy()
            self.course_entries = []

    def create_tab_summary(self):
        self.tab_summary = tk.Frame(self.notebook, bg="white")
        self.notebook.add(self.tab_summary, text="Summary")

        search_frame = tk.Frame(self.tab_summary, bg="white")
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Search Student by Name or ID:", bg="white", fg="green", font=("Arial", 12)).pack(side="left", padx=(0, 10))
        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=40)
        self.search_entry.pack(side="left")
        self.search_entry.bind("<KeyRelease>", lambda e: self.update_summary_tab())

        cols = ("Name (ID)", "Program", "Total Score", "Average Score", "Grade")
        self.tree_summary = ttk.Treeview(self.tab_summary, columns=cols, show="headings")
        for col in cols:
            self.tree_summary.heading(col, text=col)
            self.tree_summary.column(col, anchor="center", width=140)
        self.tree_summary.pack(fill="both", expand=True, padx=10, pady=10)

    def update_summary_tab(self):
        search_term = self.search_entry.get().strip().lower()
        self.tree_summary.delete(*self.tree_summary.get_children())

        sorted_students = sorted(self.students.items(), key=lambda x: x[1]["average"], reverse=True)

        for key, data in sorted_students:
            if search_term in key.lower():
                self.tree_summary.insert("", "end", values=(
                    key,
                    data["program"],
                    f"{data['total']:.2f}",
                    f"{data['average']:.2f}",
                    data["grade"]
                ))

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentGradingApp(root)
    root.mainloop()
