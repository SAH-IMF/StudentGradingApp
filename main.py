import os
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.widget import Widget
from kivy.app import App
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView

from database import StudentDatabase

class StudentGradingApp(App):

    def build(self):
        db_path = os.path.join(
            self.user_data_dir,
            "student_grading.db"
        )

        self.db = StudentDatabase(db_path)

        Window.clearcolor = (0.93, 0.96, 0.99, 1)

        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        self.show_home()

        return self.root_layout
    def make_button(self, text, callback, height=55):
        button = Button(
            text=text,
            size_hint_y=None,
            height=height
        )
        button.bind(on_press=callback)
        return button
    def make_dashboard_button(self, text, callback, color):
        button = Button(
            text=text,
            size_hint_y=None,
            height=50,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1),
            font_size="18sp",
            bold=True
        )

        with button.canvas.before:
            Color(*color)
            button.bg_rect = RoundedRectangle(
                pos=button.pos,
                size=button.size,
                radius=[15]
            )

        button.bind(
            pos=lambda instance, value: setattr(instance.bg_rect, "pos", value),
            size=lambda instance, value: setattr(instance.bg_rect, "size", value)
        )

        button.bind(on_press=callback)
        return button

    def show_home(self):
        self.root_layout.clear_widgets()

        title = Label(
            text="STUDENT GRADING SYSTEM",
            font_size="25sp",
            bold=True,
            color=(0.02, 0.12, 0.32, 1),
            size_hint_y=None,
            height=65
        )
        self.root_layout.add_widget(title)

        subtitle = Label(
            text="Manage  •  Grade  •  Track  •  Excel",
            font_size="15sp",
            color=(0.0, 0.55, 0.62, 1),
            size_hint_y=None,
            height=35
        )
        self.root_layout.add_widget(subtitle)

        welcome = Label(
            text="Welcome! Select an option below",
            font_size="18sp",
            bold=True,
            color=(0.02, 0.12, 0.32, 1),
            size_hint_y=None,
            height=55
        )
        self.root_layout.add_widget(welcome)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Register Student",
                self.show_registration,
                (0.02, 0.16, 0.42, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Manage Students",
                self.show_students,
                (0.02, 0.16, 0.42, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Manage Subjects",
                self.show_subjects,
                (0.0, 0.55, 0.62, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Academic Sessions & Terms",
                self.show_academic_management,
                (0.02, 0.16, 0.42, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Enter Student Scores",
                self.show_score_entry,
                (0.0, 0.55, 0.62, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Annual Results",
                self.show_annual_results,
                (0.02, 0.16, 0.42, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Student Reports",
                self.show_student_reports,
                (0.0, 0.55, 0.62, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Term Results",
                self.show_term_results,
                (0.02, 0.16, 0.42, 1)
            )
        )
        self.root_layout.add_widget(
            Widget(size_hint_y=1)
        )
        footer = Label(
            text="STUDENT GRADING SYSTEM\nBetter Records. Brighter Future.",
            font_size="14sp",
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=65
        )

        self.root_layout.add_widget(footer)
  
    def show_registration(self, instance):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=8,
            size_hint_y=None,
            height=390
        )

        heading = Label(
            text="Enter Student Details",
            font_size="21sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=45
        )
        layout.add_widget(heading)

        admission_label = Label(
            text="Admission Number",
            font_size="16sp",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=30
        )
        layout.add_widget(admission_label)

        admission_input = TextInput(
            hint_text="Enter admission number",
            multiline=False,
            size_hint_y=None,
            height=70,
            font_size="18sp",
            background_normal="",
            background_active="",
            background_color=(1, 1, 1, 1),
            foreground_color=(0.02, 0.16, 0.42, 1),
            padding=[15, 8]
        )
        layout.add_widget(admission_input)

        name_label = Label(
            text="Student Full Name",
            font_size="16sp",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=30
        )
        layout.add_widget(name_label)

        name_input = TextInput(
            hint_text="Enter student's full name",
            multiline=False,
            size_hint_y=None,
            height=70,
            font_size="18sp",
            background_normal="",
            background_active="",
            background_color=(1, 1, 1, 1),
            foreground_color=(0.02, 0.16, 0.42, 1),
            padding=[15, 8]
        )
        layout.add_widget(name_input)

        def save(instance):
            admission = admission_input.text.strip()
            name = name_input.text.strip()

            if not admission or not name:
                self.show_message(
                    "Error",
                    "Enter both admission number and name."
                )
                return

            try:
                with self.db.connect() as connection:
                    connection.execute("""
                        INSERT INTO students
                        (admission_number, full_name)
                        VALUES (?, ?)
                    """, (admission, name))

                popup.dismiss()

                self.show_message(
                    "Success",
                    "Student registered successfully."
                )

                self.show_students(None)

            except Exception as error:
                self.show_message(
                    "Registration Error",
                    str(error)
                )

        save_button = self.make_dashboard_button(
            "Save Student",
            save,
            (0.0, 0.55, 0.62, 1)
        )
        layout.add_widget(save_button)
        anchor = AnchorLayout(
            anchor_x="center",
            anchor_y="center"
        )
        anchor.add_widget(layout)

        popup = Popup(
            title="Register Student",
            content=anchor,
            size_hint=(0.9, 0.55)
        )

        popup.open()


    
    def show_students(self, instance):
        self.root_layout.clear_widgets()

        heading = Label(
            text="MANAGE STUDENTS",
            font_size="24sp",
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=60
        )
        self.root_layout.add_widget(heading)

        search_input = TextInput(
            hint_text="Search by name or admission number",
            multiline=False,
            size_hint_y=None,
            height=60,
            font_size="16sp",
            background_normal="",
            background_active="",
            background_color=(1, 1, 1, 1),
            foreground_color=(0.02, 0.16, 0.42, 1),
            padding=[15, 8]
        )
        self.root_layout.add_widget(search_input)

        scroll = ScrollView()

        self.student_list = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=5
        )

        self.student_list.bind(
            minimum_height=self.student_list.setter("height")
        )

        scroll.add_widget(self.student_list)
        self.root_layout.add_widget(scroll)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Register New Student",
                self.show_registration,
                (0.0, 0.55, 0.62, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.16, 0.42, 1)
            )
        )

        def search_students(instance, value):
            self.load_students(value)

        search_input.bind(text=search_students)

        self.load_students("")


    
    def load_students(self, search_text):
        self.student_list.clear_widgets()

        with self.db.connect() as connection:
            students = connection.execute("""
                SELECT student_id, admission_number, full_name
                FROM students
                WHERE admission_number LIKE ?
                OR full_name LIKE ?
                ORDER BY full_name
            """, (
                "%" + search_text + "%",
                "%" + search_text + "%"
            )).fetchall()

        if not students:
            self.student_list.add_widget(
                Label(
                    text="No students found.",
                    color=(0.02, 0.16, 0.42, 1),
                    size_hint_y=None,
                    height=60,
                    font_size="18sp"
                )
            )
            return

        for student in students:
            row = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=165,
                spacing=5,
                padding=5
            )

            student_info = Label(
                text=(
                    student["full_name"]
                    + "\n"
                    + student["admission_number"]
                ),
                color=(0.02, 0.16, 0.42, 1),
                font_size="17sp",
                size_hint_y=None,
                height=85,
                halign="left",
                valign="middle",
                text_size=(Window.width - 40, None)
            )

            row.add_widget(student_info)

            buttons = BoxLayout(
                size_hint_y=None,
                height=55,
                spacing=8
            )

            edit_button = self.make_dashboard_button(
                "Edit",
                lambda btn, s=student: self.edit_student(s),
                (0.02, 0.16, 0.42, 1)
            )

            delete_button = self.make_dashboard_button(
                "Delete",
                lambda btn, s=student: self.confirm_delete(s),
                (0.0, 0.55, 0.62, 1)
            )

            buttons.add_widget(edit_button)
            buttons.add_widget(delete_button)

            row.add_widget(buttons)
            self.student_list.add_widget(row)


    def edit_student(self, student):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        admission_input = TextInput(
            text=student["admission_number"],
            multiline=False
        )

        name_input = TextInput(
            text=student["full_name"],
            multiline=False
        )

        layout.add_widget(Label(text="Admission Number"))
        layout.add_widget(admission_input)

        layout.add_widget(Label(text="Full Name"))
        layout.add_widget(name_input)

        def save_changes(instance):
            admission = admission_input.text.strip()
            name = name_input.text.strip()

            if not admission or not name:
                self.show_message(
                    "Error",
                    "Both fields are required."
                )
                return

            try:
                with self.db.connect() as connection:
                    connection.execute("""
                        UPDATE students
                        SET admission_number = ?,
                            full_name = ?
                        WHERE student_id = ?
                    """, (
                        admission,
                        name,
                        student["student_id"]
                    ))

                popup.dismiss()
                self.show_message(
                    "Success",
                    "Student details updated."
                )
                self.load_students("")

            except Exception as error:
                self.show_message(
                    "Update Error",
                    str(error)
                )

        layout.add_widget(
            self.make_button("Save Changes", save_changes)
        )

        popup = Popup(
            title="Edit Student",
            content=layout,
            size_hint=(0.9, 0.7)
        )

        popup.open()


    def confirm_delete(self, student):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        heading = Label(
            text="Please Confirm Deletion",
            font_size="20sp",
            bold=True,
            color=(0.0, 0.75, 0.85, 1),
            size_hint_y=None,
            height=40
        )

        layout.add_widget(heading)

        warning = Label(
            text=(
                "Are you sure you want to permanently "
                "delete " + student["full_name"] + "?\n\n"
                "This will also delete the student's "
                "stored scores. This action cannot be undone."
            ),
            font_size="16sp",
            color=(1, 1, 1, 1),
            halign="left",
            valign="middle",
            text_size=(Window.width * 0.75, None),
            size_hint_y=None,
            height=310
        )

        layout.add_widget(warning)

        buttons = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=48,
            spacing=10
        )

        popup = Popup(
            title="",
            content=layout,
            size_hint=(0.9, None),
            height=500
        )

        def delete_student(instance):
            try:
                with self.db.connect() as connection:
                    connection.execute(
                        "DELETE FROM scores WHERE student_id = ?",
                        (student["student_id"],)
                    )

                    connection.execute(
                        "DELETE FROM students WHERE student_id = ?",
                        (student["student_id"],)
                    )

                popup.dismiss()

                self.show_message(
                    "Deleted",
                    "Student and their scores were deleted."
                )

                self.load_students("")

            except Exception as error:
                self.show_message(
                    "Deletion Error",
                    str(error)
                )

        cancel_button = Button(
            text="Cancel",
            background_normal="",
            background_color=(0.35, 0.35, 0.35, 1),
            color=(1, 1, 1, 1)
        )

        cancel_button.bind(
            on_press=lambda instance: popup.dismiss()
        )

        delete_button = Button(
            text="Delete",
            background_normal="",
            background_color=(0.0, 0.45, 0.52, 1),
            color=(1, 1, 1, 1)
        )

        delete_button.bind(
            on_press=delete_student
        )

        buttons.add_widget(cancel_button)
        buttons.add_widget(delete_button)

        layout.add_widget(buttons)

        popup.open()


    def go_home(self, instance):
        self.show_home()

    def show_message(self, title, message):
        popup = Popup(
            title=title,
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=Label(
                text=message,
                font_size=50,
                halign="center",
                valign="middle",
                text_size=(Window.width * 0.72, None)
            ),
            size_hint=(0.85, 0.4)
        )

        popup.open()


    def show_subjects(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="SUBJECT MANAGEMENT",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Add New Subject",
                self.add_subject,
                (0.02, 0.45, 0.55, 1)
            )
        )

        scroll = ScrollView()

        self.subject_list = GridLayout(
            cols=1,
            spacing=8,
            size_hint_y=None
        )

        self.subject_list.bind(
            minimum_height=self.subject_list.setter("height")
        )

        scroll.add_widget(self.subject_list)
        self.root_layout.add_widget(scroll)
        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )
        self.load_subjects()

    def load_subjects(self):
        self.subject_list.clear_widgets()

        with self.db.connect() as connection:
            subjects = connection.execute("""
                SELECT subject_id, subject_name
                FROM subjects
                ORDER BY subject_name
            """).fetchall()

        if not subjects:
            self.subject_list.add_widget(Label(
                text="No subjects registered yet.",
                font_size=18,
                color=(0.35, 0.35, 0.35, 1),
                size_hint_y=None,
                height=70
            ))
            return

        for subject in subjects:
            row = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=125,
                padding=8,
                spacing=8
            )
            row.add_widget(Label(
                text=subject["subject_name"],
                font_size="18sp",
                bold=True,
                color=(0.02, 0.16, 0.42, 1),
                size_hint_y=None,
                height=50
            ))
            buttons = BoxLayout(
                size_hint_y=None,
                height=50,
                spacing=10
            )
            edit_button = Button(
                text="Edit",
                background_normal="",
                background_color=(0.02, 0.45, 0.55, 1),
                color=(1, 1, 1, 1)
            )
            edit_button.bind(
                on_press=lambda btn, s=subject:
                self.edit_subject(s)
            )

            delete_button = Button(
                text="Delete",
                background_normal="",
                background_color=(0.65, 0.12, 0.12, 1),
                color=(1, 1, 1, 1)
            )
            delete_button.bind(
                on_press=lambda btn, s=subject:
                self.delete_subject(s)
            )

            buttons.add_widget(edit_button)
            buttons.add_widget(delete_button)

            row.add_widget(buttons)
            self.subject_list.add_widget(row)

    def add_subject(self, instance):
        layout = BoxLayout(
            orientation="vertical",
            padding= 15,
            spacing=10
        )

        subject_input = TextInput(
            hint_text="Enter subject name",
            multiline=False,
            font_size="20sp",
            foreground_color=(0, 0, 0, 1),
            size_hint_y=None,
            height=70
        )

        layout.add_widget(subject_input)

        popup = Popup(
            title="Add New Subject",
            title_size="18sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, None),
            height=350
        )

        def save_subject(instance):
            name = subject_input.text.strip()

            if not name:
                self.show_message(
                    "Error",
                    "Enter a subject name."
                )
                return

            try:
                with self.db.connect() as connection:
                    connection.execute("""
                        INSERT INTO subjects (subject_name)
                        VALUES (?)
                    """, (name,))

                popup.dismiss()
                self.load_subjects()

            except Exception:
                self.show_message(
                    "Error",
                    "This subject may already exist."
                )

        layout.add_widget(
            self.make_dashboard_button(
                "Save Subject",
                save_subject,
                (0.02, 0.45, 0.55, 1)
            )
        )
        popup.open()

    def edit_subject(self, subject):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )
        subject_input = TextInput(
            text=subject["subject_name"],
            multiline=False,
            font_size="20sp",
            foreground_color=(0, 0, 0, 1),
            size_hint_y=None,
            height=70
        )

        layout.add_widget(subject_input)

        popup = Popup(
            title="Edit Subject",
            title_size="18sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, None),
            height=350
        )
        def save_changes(instance):
            name = subject_input.text.strip()

            if not name:
                self.show_message(
                    "Error",
                    "Subject name cannot be empty."
                )
                return

            try:
                with self.db.connect() as connection:
                    connection.execute("""
                        UPDATE subjects
                        SET subject_name = ?
                        WHERE subject_id = ?
                    """, (
                        name,
                        subject["subject_id"]
                    ))

                popup.dismiss()
                self.load_subjects()

            except Exception:
                self.show_message(
                    "Error",
                    "That subject name may already exist."
                )

        layout.add_widget(
            self.make_dashboard_button(
                "Save Changes",
                save_changes,
                (0.02, 0.45, 0.55, 1)
            )
        )
        popup.open()

    def delete_subject(self, subject):
        try:
            with self.db.connect() as connection:
                assigned = connection.execute("""
                    SELECT COUNT(*)
                    FROM term_subjects
                    WHERE subject_id = ?
                """, (subject["subject_id"],)).fetchone()[0]

                if assigned:
                    self.show_message(
                        "Cannot Delete",
                        "This subject is assigned to a term. "
                        "It cannot be deleted because it may "
                        "be part of historical results."
                    )
                    return

                connection.execute("""
                    DELETE FROM subjects
                    WHERE subject_id = ?
                """, (subject["subject_id"],))

            self.load_subjects()

        except Exception as error:
            self.show_message("Deletion Error", str(error))
    def show_academic_management(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="ACADEMIC MANAGEMENT",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Create Academic Session",
                self.create_session,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "View Academic Sessions",
                self.view_sessions,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Create Academic Terms",
                self.create_terms,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Assign Subjects to Terms",
                self.assign_subjects,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def create_session(self, instance):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        session_input = TextInput(
            hint_text="Example: 2027/2028",
            multiline=False,
            font_size="18sp",
            
            foreground_color=(0.05, 0.05, 0.05, 1),
            hint_text_color=(0.4, 0.4, 0.4, 1),
            background_normal="",
            background_active="",
            background_color=(1, 1, 1, 1),
            cursor_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=70
        )
        layout.add_widget(session_input)
        popup = Popup(
            title="CREATE ACADEMIC SESSION",
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, None),
            height=350
        )

        def save(instance):
            name = session_input.text.strip()

            if not name:
                self.show_message(
                    "Error",
                    "Enter an academic session."
                )
                return

            try:
                with self.db.connect() as connection:
                    connection.execute("""
                        INSERT INTO academic_sessions
                        (session_name, is_active)
                        VALUES (?, 0)
                    """, (name,))

                popup.dismiss()
                self.show_message(
                    "Success",
                    "Academic session created."
                )

            except Exception:
                self.show_message(
                    "Error",
                    "This session may already exist."
                )
        layout.add_widget(
            self.make_dashboard_button(
                "Save Session",
                save,
                (0.02, 0.45, 0.55, 1)
            )
        )
        popup.open()
    def view_sessions(self, instance):
        with self.db.connect() as connection:
            sessions = connection.execute("""
                SELECT session_id, session_name, is_active
                FROM academic_sessions
                ORDER BY session_id DESC
            """).fetchall()

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        scroll = ScrollView()

        session_list = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None
        )

        session_list.bind(
            minimum_height=session_list.setter("height")
        )

        if not sessions:
            session_list.add_widget(Label(
                text="No academic sessions found.",
                font_size="18sp",
                color=(0.35, 0.35, 0.35, 1),
                size_hint_y=None,
                height=60
            ))

        for session in sessions:
            row = BoxLayout(
                size_hint_y=None,
                height=70,
                spacing=10
            )

            status = (
                "ACTIVE"
                if session["is_active"]
                else "INACTIVE"
            )

            row.add_widget(Label(
                text=session["session_name"] + " - " + status,
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
                size_hint_x=1
            ))

            if not session["is_active"]:
                def activate_session(btn, sid=session["session_id"]):
                    with self.db.connect() as connection:
                        connection.execute("""
                            UPDATE academic_sessions
                            SET is_active = 0
                        """)

                        connection.execute("""
                            UPDATE academic_sessions
                            SET is_active = 1
                            WHERE session_id = ?
                        """, (sid,))

                    popup.dismiss()

                    self.show_message(
                        "Success",
                        "Academic session activated."
                    )

                row.add_widget(
                    self.make_dashboard_button(
                        "Activate",
                        activate_session,
                        (0.02, 0.45, 0.55, 1)
                    )
                )

            session_list.add_widget(row)

        scroll.add_widget(session_list)
        layout.add_widget(scroll)

        popup = Popup(
            title="ACADEMIC SESSIONS",
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, 0.6)
        )

        layout.add_widget(
            self.make_dashboard_button(
                "Close",
                lambda btn: popup.dismiss(),
                (0.02, 0.45, 0.55, 1)
            )
        )

        popup.open()

    def create_terms(self, instance):
        with self.db.connect() as connection:
            session = connection.execute("""
                SELECT session_id, session_name
                FROM academic_sessions
                WHERE is_active = 1
            """).fetchone()

        if not session:
            self.show_message(
                "Error",
                "Create and activate an academic session first."
            )
            return

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        layout.add_widget(Label(
            text="ACADEMIC SESSION: " + session["session_name"],
            font_size="18sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=55
        ))

        for term_name in (
            "First Term",
            "Second Term",
            "Third Term"
        ):
            button = Button(
                text="Create " + term_name,
                font_size="18sp",
                bold=True,
                background_normal="",
                background_color=(0.02, 0.45, 0.55, 1),
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=55
            )
            def create_term(instance, name=term_name):
                try:
                    with self.db.connect() as connection:
                        connection.execute("""
                            INSERT INTO terms
                            (session_id, term_name)
                            VALUES (?, ?)
                        """, (session["session_id"], name))

                    self.show_message(
                        "Success",
                        name + " created successfully."
                    )

                except Exception:
                    self.show_message(
                        "Information",
                        name + " already exists."
                    )

            button.bind(on_press=create_term)
            layout.add_widget(button)
        popup = Popup(
            title="CREATE ACADEMIC TERMS",
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, 0.65)
        )

        popup.open()

    def assign_subjects(self, instance):
        with self.db.connect() as connection:
            session = connection.execute("""
                SELECT session_id
                FROM academic_sessions
                WHERE is_active = 1
            """).fetchone()

        if not session:
            self.show_message(
                "Error",
                "No active academic session."
            )
            return

        with self.db.connect() as connection:
            terms = connection.execute("""
                SELECT term_id, term_name
                FROM terms
                WHERE session_id = ?
            """, (session["session_id"],)).fetchall()

        if not terms:
            self.show_message(
                "Error",
                "Create the academic terms first."
            )
            return

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        from kivy.uix.spinner import Spinner

        term_spinner = Spinner(
            text="Select Term",
            values=[term["term_name"] for term in terms],
            font_size="18sp",
            color=(0.02, 0.16, 0.4),
            background_normal="",
            background_color=(0.88, 0.93, 0.97, 1),
            size_hint_y=None,
            height=55
        )

        layout.add_widget(term_spinner)
        popup = Popup(
            title="ASSIGN SUBJECTS TO TERMS",
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, 0.45)
        )
        def open_subjects(instance):
            selected = term_spinner.text

            if selected == "Select Term":
                self.show_message(
                    "Error",
                    "Select a term first."
                )
                return

            term = next(
                t for t in terms
                if t["term_name"] == selected
            )

            with self.db.connect() as connection:
                subjects = connection.execute("""
                    SELECT subject_id, subject_name
                    FROM subjects
                    ORDER BY subject_name
                """).fetchall()

            if not subjects:
                self.show_message(
                    "Error",
                    "No subjects registered."
                )
                return

            popup.dismiss()

            subject_layout = BoxLayout(
                orientation="vertical",
                padding=15,
                spacing=8
            )

            subject_scroll = ScrollView()

            subject_grid = GridLayout(
                cols=1,
                spacing=5,
                size_hint_y=None
            )

            subject_grid.bind(
                minimum_height=subject_grid.setter("height")
            )

            subject_scroll.add_widget(subject_grid)

            subject_layout.add_widget(subject_scroll)

            from kivy.uix.checkbox import CheckBox

            checks = []

            for subject in subjects:
                row = BoxLayout(
                    size_hint_y=None,
                    height=60,
                    spacing=12,
                    padding=(8, 5)
                )
                check = CheckBox(
                    size_hint=(None, 1),
                    width=55,
                    color=(1, 1, 1, 1)
                )
                row.add_widget(check)

                row.add_widget(Label(
                    text=subject["subject_name"],
                    font_size="18sp",
                    bold=True,
                    color=(1, 1, 1, 1),
                    halign="left",
                    valign="middle"
                ))

                subject_grid.add_widget(row)

                checks.append((subject, check))

            def save_assignments(instance):
                selected_subjects = [
                    subject
                    for subject, check in checks
                    if check.active
                ]

                if not selected_subjects:
                    self.show_message(
                        "Error",
                        "Select at least one subject."
                    )
                    return

                try:
                    new_count = 0

                    with self.db.connect() as connection:
                        for subject in selected_subjects:
                            cursor = connection.execute("""
                                INSERT OR IGNORE INTO term_subjects
                                (term_id, subject_id, subject_name)
                                VALUES (?, ?, ?)
                            """, (
                                term["term_id"],
                                subject["subject_id"],
                                subject["subject_name"]
                            ))

                            new_count += cursor.rowcount

                    assignment_popup.dismiss()

                    if new_count == 0:
                        message = (
                            "All selected subjects "
                            "were already assigned."
                        )
                    else:
                        message = (
                            str(new_count)
                            + " new subject(s) assigned successfully."
                        )

                    self.show_message(
                        "Assignment Results",
                        message
                    )

                except Exception as error:
                    self.show_message(
                        "Error",
                        "Could not save subject assignments."
                    )

            subject_layout.add_widget(
                self.make_dashboard_button(
                    "Save Assignments",
                    save_assignments,
                    (0.02, 0.45, 0.55, 1)
                )
            )

            assignment_popup = Popup(
                title="SELECT SUBJECTS",
                title_size="20sp",
                title_color=(1, 1, 1, 1),
                content=subject_layout,
                size_hint=(0.95, 0.85)
            )

            assignment_popup.open()

        layout.add_widget(
            self.make_dashboard_button(
                "Continue",
                open_subjects,
                (0.02, 0.45, 0.55, 1)
            )
        )

        popup.open()

    def show_score_entry(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="STUDENT SCORE ENTRY",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        with self.db.connect() as connection:
            students = connection.execute("""
                SELECT student_id, full_name, admission_number
                FROM students
                ORDER BY full_name
            """).fetchall()

            sessions = connection.execute("""
                SELECT session_id, session_name
                FROM academic_sessions
                ORDER BY session_id DESC
            """).fetchall()

        from kivy.uix.spinner import Spinner

        self.student_spinner = Spinner(
            text="Select Student",
            values=[
                s["admission_number"] + " - " + s["full_name"]
                for s in students
            ],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )
        self.session_spinner = Spinner(
            text="Select Session",
            values=[s["session_name"] for s in sessions],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.root_layout.add_widget(self.student_spinner)
        self.root_layout.add_widget(self.session_spinner)
        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Continue",
                self.select_score_term,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def select_score_term(self, instance):
        student_value = self.student_spinner.text
        session_value = self.session_spinner.text

        if student_value == "Select Student":
            self.show_message("Error", "Select a student.")
            return

        if session_value == "Select Session":
            self.show_message("Error", "Select a session.")
            return

        with self.db.connect() as connection:
            session = connection.execute("""
                SELECT session_id
                FROM academic_sessions
                WHERE session_name = ?
            """, (session_value,)).fetchone()

            student = connection.execute("""
                SELECT student_id
                FROM students
                WHERE admission_number = ?
            """, (student_value.split(" - ")[0],)).fetchone()

            terms = connection.execute("""
                SELECT term_name
                FROM terms
                WHERE session_id = ?
                ORDER BY term_id
            """, (session["session_id"],)).fetchall()

        if not terms:
            self.show_message("Error", "No terms found.")
            return

        self.current_student_id = student["student_id"]
        self.current_session_id = session["session_id"]

        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="SELECT A TERM",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        from kivy.uix.spinner import Spinner

        self.term_spinner = Spinner(
            text="Select Term",
            values=[t["term_name"] for t in terms],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )
        self.root_layout.add_widget(self.term_spinner)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Load Subjects",
                self.load_score_subjects,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )
    def load_score_subjects(self, instance):
        term_name = self.term_spinner.text

        if term_name == "Select Term":
            self.show_message("Error", "Select a term.")
            return

        with self.db.connect() as connection:
            term = connection.execute("""
                SELECT term_id
                FROM terms
                WHERE session_id = ? AND term_name = ?
            """, (
                self.current_session_id,
                term_name
            )).fetchone()

            subjects = connection.execute("""
                SELECT term_subject_id, subject_name
                FROM term_subjects
                WHERE term_id = ?
                ORDER BY subject_name
            """, (term["term_id"],)).fetchall()

        if not subjects:
            self.show_message(
                "Error",
                "No subjects assigned to this term."
            )
            return

        self.current_term_id = term["term_id"]

        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="SELECT SUBJECT",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        from kivy.uix.spinner import Spinner

        self.subject_spinner = Spinner(
            text="Select Subject",
            values=[s["subject_name"] for s in subjects],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.root_layout.add_widget(self.subject_spinner)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Enter Scores",
                self.open_score_form,
                (0.02, 0.45, 0.55, 1)
            )
        )
        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def open_score_form(self, instance):
        subject_name = self.subject_spinner.text

        if subject_name == "Select Subject":
            self.show_message("Error", "Select a subject.")
            return

        with self.db.connect() as connection:
            subject = connection.execute("""
                SELECT term_subject_id
                FROM term_subjects
                WHERE term_id = ? AND subject_name = ?
            """, (
                self.current_term_id,
                subject_name
            )).fetchone()

        self.current_term_subject_id = subject["term_subject_id"]

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=5
        )

        layout.add_widget(Label(
            text="CA1 (OUT OF 20)",
            font_size="18sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=45
        ))

        ca1_input = TextInput(
            hint_text="Enter CA1 Score",
            font_size="18sp",
            foreground_color=(0.02, 0.16, 0.42, 1),
            background_normal="",
            background_color=(1, 1, 1, 1),
            multiline=False,
            input_filter="float",
            size_hint_y=None,
            height=60
        )
        layout.add_widget(ca1_input)

        layout.add_widget(Label(
            text="CA2 (OUT OF 20)",
            font_size="18sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=45
        ))

        ca2_input = TextInput(
            hint_text="Enter CA2 Score",
            font_size="18sp",
            foreground_color=(0.02, 0.16, 0.42, 1),
            background_normal="",
            background_color=(1, 1, 1, 1),
            multiline=False,
            input_filter="float",
            size_hint_y=None,
            height=60
        )
        layout.add_widget(ca2_input)

        layout.add_widget(Label(
            text="EXAM (OUT OF 60)",
            font_size="18sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=45
        ))

        exam_input = TextInput(
            hint_text="Enter Exam Score",
            font_size="18sp",
            foreground_color=(0.02, 0.16, 0.42, 1),
            background_normal="",
            background_color=(1, 1, 1, 1),
            multiline=False,
            input_filter="float",
            size_hint_y=None,
            height=60
        )
        layout.add_widget(exam_input)
        popup = Popup(
            title="ENTER STUDENT SCORES",
            title_size="20sp",
            title_color=(1, 1, 1, 1),
            content=layout,
            size_hint=(0.9, None),
            height=610
        )

        def save_scores(instance):
            try:
                ca1 = float(ca1_input.text)
                ca2 = float(ca2_input.text)
                exam = float(exam_input.text)

                if not (
                    0 <= ca1 <= 20
                    and 0 <= ca2 <= 20
                    and 0 <= exam <= 60
                ):
                    self.show_message(
                        "Invalid Scores",
                        "CA1 and CA2 must be 0-20. "
                        "Exam must be 0-60."
                    )
                    return

                with self.db.connect() as connection:
                    connection.execute("""
                        INSERT INTO scores
                        (student_id, term_subject_id, ca1, ca2, exam)
                        VALUES (?, ?, ?, ?, ?)
                        ON CONFLICT(student_id, term_subject_id)
                        DO UPDATE SET
                            ca1 = excluded.ca1,
                            ca2 = excluded.ca2,
                            exam = excluded.exam
                    """, (
                        self.current_student_id,
                        self.current_term_subject_id,
                        ca1,
                        ca2,
                        exam
                    ))

                total = ca1 + ca2 + exam
                popup.dismiss()

                self.show_message(
                    "Scores Saved",
                    f"Total: {total}/100\n"
                    f"Percentage: {total}%"
                )

            except ValueError:
                self.show_message(
                    "Invalid Input",
                    "Enter all three scores."
                )

            except Exception as error:
                self.show_message(
                    "Database Error",
                    str(error)
                )

        layout.add_widget(
            self.make_dashboard_button(
                "Save Scores",
                save_scores,
                (0.02, 0.45, 0.55, 1)
            )
        )
        popup.open()


    def show_term_results(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="TERM RESULTS",
            font_size=27,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=75
        ))

        with self.db.connect() as connection:
            students = connection.execute("""
                SELECT student_id, admission_number, full_name
                FROM students
                ORDER BY full_name
            """).fetchall()

            sessions = connection.execute("""
                SELECT session_id, session_name
                FROM academic_sessions
                ORDER BY session_id DESC
            """).fetchall()

        from kivy.uix.spinner import Spinner
        
        self.result_student_spinner = Spinner(
            text="Select Student",
            values=[
                s["admission_number"] + " - " + s["full_name"]
                for s in students
            ],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )
        self.result_session_spinner = Spinner(
            text="Select Session",
            values=[s["session_name"] for s in sessions],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.root_layout.add_widget(self.result_student_spinner)
        self.root_layout.add_widget(self.result_session_spinner)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Continue",
                self.load_term_result_options,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def load_term_result_options(self, instance):
        student_value = self.result_student_spinner.text
        session_value = self.result_session_spinner.text

        if student_value == "Select Student":
            self.show_message("Error", "Select a student.")
            return

        if session_value == "Select Session":
            self.show_message("Error", "Select a session.")
            return

        with self.db.connect() as connection:
            student = connection.execute("""
                SELECT student_id
                FROM students
                WHERE admission_number = ?
            """, (student_value.split(" - ")[0],)).fetchone()

            session = connection.execute("""
                SELECT session_id
                FROM academic_sessions
                WHERE session_name = ?
            """, (session_value,)).fetchone()

            terms = connection.execute("""
                SELECT term_name
                FROM terms
                WHERE session_id = ?
                ORDER BY term_id
            """, (session["session_id"],)).fetchall()

        self.result_student_id = student["student_id"]
        self.result_session_id = session["session_id"]

        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="SELECT TERM",
            font_size=27,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=75
        ))
        from kivy.uix.spinner import Spinner

        self.result_term_spinner = Spinner(
            text="Select Term",
            values=[t["term_name"] for t in terms],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )
        self.root_layout.add_widget(self.result_term_spinner)

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "View Results",
                self.display_term_results,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def display_term_results(self, instance):
        term_name = self.result_term_spinner.text

        if term_name == "Select Term":
            self.show_message("Error", "Select a term.")
            return

        with self.db.connect() as connection:
            term = connection.execute("""
                SELECT term_id
                FROM terms
                WHERE session_id = ? AND term_name = ?
            """, (
                self.result_session_id,
                term_name
            )).fetchone()

            results = connection.execute("""
                SELECT
                    ts.subject_name,
                    s.ca1,
                    s.ca2,
                    s.exam,
                    (s.ca1 + s.ca2 + s.exam) AS total
                FROM term_subjects ts
                LEFT JOIN scores s
                    ON ts.term_subject_id = s.term_subject_id
                    AND s.student_id = ?
                WHERE ts.term_id = ?
                ORDER BY ts.subject_name
            """, (
                self.result_student_id,
                term["term_id"]
            )).fetchall()

        self.root_layout.clear_widgets()
       
        self.root_layout.add_widget(Label(
            text="TERM RESULTS: " + term_name.upper(),
            font_size=27,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=75
        ))

        from kivy.uix.scrollview import ScrollView
        from kivy.uix.gridlayout import GridLayout

        scroll = ScrollView(size_hint=(1, 1))

        result_list = GridLayout(
            cols=1,
            spacing=12,
            padding=10,
            size_hint_y=None
        )

        result_list.bind(
            minimum_height=result_list.setter("height")
        )

        completed_totals = []

        for result in results:
            if result["total"] is None:
                text = (
                    f"{result['subject_name']}\n"
                    "CA1: -    CA2: -    Exam: -\n"
                    "Total: Not entered"
                )
            else:
                total = result["total"]

                text = (
                    f"{result['subject_name']}\n"
                    f"CA1: {result['ca1']}    "
                    f"CA2: {result['ca2']}    "
                    f"Exam: {result['exam']}\n"
                    f"Total: {total:.1f}/100"
                )

                completed_totals.append(total)

            subject_label = Label(
                text=text,
                font_size=35,
                color=(0.02, 0.16, 0.42, 1),
                bold=True,
                halign="left",
                valign="middle",
                size_hint_y=None,
                height=140
            )

            subject_label.bind(
                width=lambda widget, width: setattr(
                    widget,
                    "text_size",
                    (width - 20, None)
                )
            )

            result_list.add_widget(subject_label)

        scroll.add_widget(result_list)
        self.root_layout.add_widget(scroll)

        if completed_totals:
            percentage = (
                sum(completed_totals) / len(completed_totals)
            )

            summary = (
                f"Overall Term Percentage: {percentage:.2f}%"
            )
        else:
            summary = "No scores entered yet."

        self.root_layout.add_widget(Label(
            text=summary,
            font_size=28,
            bold=True,
            color=(0.02, 0.45, 0.55, 1)
            if completed_totals
            else (0.75, 0.15, 0.15, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=85
        ))

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )
    def show_annual_results(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="ANNUAL RESULTS",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            size_hint_y=None,
            height=65
        ))

        with self.db.connect() as connection:
            students = connection.execute("""
                SELECT student_id, admission_number, full_name
                FROM students
                ORDER BY full_name
            """).fetchall()

            sessions = connection.execute("""
                SELECT session_id, session_name
                FROM academic_sessions
                ORDER BY session_id DESC
            """).fetchall()

        from kivy.uix.spinner import Spinner

        self.annual_student_spinner = Spinner(
            text="Select Student",
            values=[
                s["admission_number"] + " - " + s["full_name"]
                for s in students
            ],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.annual_session_spinner = Spinner(
            text="Select Session",
            values=[s["session_name"] for s in sessions],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.root_layout.add_widget(
            self.annual_student_spinner
        )
        self.root_layout.add_widget(
            self.annual_session_spinner
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "View Annual Results",
                self.display_annual_results,
                (0.02, 0.45, 0.55, 1)
            )
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )
    def display_annual_results(self, instance):
        student_value = self.annual_student_spinner.text
        session_value = self.annual_session_spinner.text

        if student_value == "Select Student":
            self.show_message("Error", "Select a student.")
            return

        if session_value == "Select Session":
            self.show_message("Error", "Select a session.")
            return

        with self.db.connect() as connection:
            student = connection.execute("""
                SELECT student_id
                FROM students
                WHERE admission_number = ?
            """, (student_value.split(" - ")[0],)).fetchone()

            session = connection.execute("""
                SELECT session_id
                FROM academic_sessions
                WHERE session_name = ?
            """, (session_value,)).fetchone()

            terms = connection.execute("""
                SELECT term_id, term_name
                FROM terms
                WHERE session_id = ?
                ORDER BY term_id
            """, (session["session_id"],)).fetchall()

            term_results = []

            for term in terms:
                rows = connection.execute("""
                    SELECT ts.term_subject_id,
                           s.ca1, s.ca2, s.exam
                    FROM term_subjects ts
                    LEFT JOIN scores s
                    ON s.term_subject_id = ts.term_subject_id
                    AND s.student_id = ?
                    WHERE ts.term_id = ?
                """, (
                    student["student_id"],
                    term["term_id"]
                )).fetchall()

                if not rows:
                    term_results.append(
                        (term["term_name"], None)
                    )
                    continue

                complete = all(
                    row["ca1"] is not None
                    and row["ca2"] is not None
                    and row["exam"] is not None
                    for row in rows
                )

                if not complete:
                    term_results.append(
                        (term["term_name"], None)
                    )
                    continue

                percentage = sum(
                    row["ca1"] + row["ca2"] + row["exam"]
                    for row in rows
                ) / len(rows)

                term_results.append(
                    (term["term_name"], percentage)
                )

        self.root_layout.clear_widgets()

        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="ANNUAL RESULTS\n" + student_value,
            font_size=35,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=110
        ))
        if len(term_results) != 3:
            message = "Annual result requires all three terms."
            annual = None
        elif any(value is None for name, value in term_results):
            message = (
                "Annual result is incomplete.\n"
                "Enter all subject scores for all three terms."
            )
            annual = None
        else:
            message = "All three terms are complete."
            annual = sum(
                value for name, value in term_results
            ) / 3

        for name, value in term_results:
            if value is None:
                text = name + ": INCOMPLETE"
            else:
                text = name + ": " + format(value, ".2f") + "%"

            self.root_layout.add_widget(Label(
                text=text,
                font_size=40,
                bold=True,
                color=(0.02, 0.16, 0.42, 1),
                size_hint_y=None,
                height=120
            ))

        self.root_layout.add_widget(Label(
            text=message,
            font_size=40,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            text_size=(Window.width * 0.85, None),
            size_hint_y=None,
            height=120
        ))
        if annual is not None:
            self.root_layout.add_widget(Label(
                text="ANNUAL PERCENTAGE: "
                + format(annual, ".2f") + "%",
                font_size=25,
                bold=True,
                color=(0.02, 0.45, 0.55, 1),
                halign="center",
                size_hint_y=None,
                height=70
            ))
        self.root_layout.add_widget(Label(
            text="",
            size_hint_y=0.5
        ))
        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

    def show_student_reports(self, instance):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="STUDENT ACADEMIC REPORT",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            size_hint_y=None,
            height=65
        ))

        with self.db.connect() as connection:
            students = connection.execute("""
                SELECT admission_number, full_name
                FROM students
                ORDER BY full_name
            """).fetchall()

            sessions = connection.execute("""
                SELECT session_name
                FROM academic_sessions
                ORDER BY session_id DESC
            """).fetchall()

        from kivy.uix.spinner import Spinner

        self.report_student_spinner = Spinner(
            text="Select Student",
            values=[
                s["admission_number"] + " - " + s["full_name"]
                for s in students
            ],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.report_session_spinner = Spinner(
            text="Select Session",
            values=[s["session_name"] for s in sessions],
            font_size="18sp",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.02, 0.45, 0.55, 1),
            size_hint_y=None,
            height=60
        )

        self.root_layout.add_widget(
            self.report_student_spinner
        )
        self.root_layout.add_widget(
            self.report_session_spinner
        )

        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Generate Report",
                self.generate_student_report,
                (0.02, 0.45, 0.55, 1)
            )
        )


    def generate_student_report(self, instance):
        student_value = self.report_student_spinner.text
        session_value = self.report_session_spinner.text

        if student_value == "Select Student":
            self.show_message("Error", "Select a student.")
            return

        if session_value == "Select Session":
            self.show_message("Error", "Select a session.")
            return

        admission_number = student_value.split(" - ")[0]

        with self.db.connect() as connection:
            student = connection.execute("""
                SELECT student_id, admission_number, full_name
                FROM students
                WHERE admission_number = ?
            """, (admission_number,)).fetchone()

            session = connection.execute("""
                SELECT session_id
                FROM academic_sessions
                WHERE session_name = ?
            """, (session_value,)).fetchone()

            terms = connection.execute("""
                SELECT term_id, term_name
                FROM terms
                WHERE session_id = ?
                ORDER BY term_id
            """, (session["session_id"],)).fetchall()

            report_data = []

            for term in terms:
                subjects = connection.execute("""
                    SELECT
                        ts.subject_name,
                        s.ca1,
                        s.ca2,
                        s.exam,
                        (s.ca1 + s.ca2 + s.exam) AS total
                    FROM term_subjects ts
                    LEFT JOIN scores s
                        ON ts.term_subject_id = s.term_subject_id
                        AND s.student_id = ?
                    WHERE ts.term_id = ?
                    ORDER BY ts.subject_name
                """, (
                    student["student_id"],
                    term["term_id"]
                )).fetchall()

                complete = (
                    len(subjects) > 0
                    and all(
                        row["total"] is not None
                        for row in subjects
                    )
                )

                percentage = None

                if complete:
                    percentage = sum(
                        row["total"] for row in subjects
                    ) / len(subjects)

                report_data.append({
                    "name": term["term_name"],
                    "subjects": subjects,
                    "complete": complete,
                    "percentage": percentage
                })

        self.root_layout.clear_widgets()

        from kivy.uix.scrollview import ScrollView
        from kivy.uix.gridlayout import GridLayout

        self.root_layout.add_widget(Label(
            text="STUDENT ACADEMIC REPORT",
            font_size=25,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=75
        ))

        scroll = ScrollView(size_hint=(1, 1))

        content = GridLayout(
            cols=1,
            spacing=10,
            padding=12,
            size_hint_y=None
        )

        content.bind(
            minimum_height=content.setter("height")
        )

        content.add_widget(Label(
            text=(
                f"Student: {student['full_name']}\n"
                f"Admission No: {student['admission_number']}\n"
                f"Academic Session: {session_value}"
            ),
            font_size=35,
            bold=True,
            color=(0.02, 0.16, 0.42, 1),
            halign="left",
            valign="middle",
            text_size=(Window.width * 0.9, None),
            size_hint_y=None,
            height=120
        ))

        annual_values = []

        for term in report_data:
            content.add_widget(Label(
                text=term["name"].upper(),
                font_size=23,
                bold=True,
                color=(0.02, 0.16, 0.42, 1),
                halign="center",
                valign="middle",
                size_hint_y=None,
                height=65
            ))

            for row in term["subjects"]:
                if row["total"] is None:
                    details = (
                        f"{row['subject_name']}\n"
                        "CA1: - | CA2: - | Exam: -\n"
                        "Total: Not entered"
                    )
                else:
                    details = (
                        f"{row['subject_name']}\n"
                        f"CA1: {row['ca1']} | "
                        f"CA2: {row['ca2']} | "
                        f"Exam: {row['exam']}\n"
                        f"Total: {row['total']}/100"
                    )
                content.add_widget(Label(
                    text=details,
                    font_size= 40,
                    color=(0.02, 0.16, 0.42, 1),
                    halign="left",
                    valign="middle",
                    text_size=(Window.width * 0.88, None),
                    size_hint_x=1,
                    size_hint_y=None,
                    height=150
                ))

            if term["complete"]:
                percentage = term["percentage"]
                annual_values.append(percentage)

                status = f"Term Percentage: {percentage:.2f}%"
            else:
                status = "Term Status: Incomplete"

            content.add_widget(Label(
                text=status,
                font_size=45,
                bold=True,
                color=(0.02, 0.45, 0.55, 1)
                if term["complete"]
                else (0.75, 0.15, 0.15, 1),
                halign="center",
                valign="middle",
                size_hint_y=None,
                height=120
            ))

        if len(report_data) == 3 and len(annual_values) == 3:
            annual = sum(annual_values) / 3

            annual_text = (
                f"ANNUAL PERCENTAGE: {annual:.2f}%"
            )
        else:
            annual_text = "ANNUAL RESULT: INCOMPLETE"
        content.add_widget(Label(
            text=annual_text,
            font_size=25,
            bold=True,
            color=(0.02, 0.45, 0.55, 1)
            if len(report_data) == 3 and len(annual_values) == 3
            else (0.75, 0.15, 0.15, 1),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=110
        ))

        scroll.add_widget(content)
        self.root_layout.add_widget(scroll)
        self.root_layout.add_widget(
            self.make_dashboard_button(
                "Back to Home",
                self.go_home,
                (0.02, 0.45, 0.55, 1)
            )
        )

if __name__ == "__main__":
    import traceback

    try:
        StudentGradingApp().run()
    except BaseException:
        traceback.print_exc()
        input("Press Enter to close...")