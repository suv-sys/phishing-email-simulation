
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk

from templates.email_templates import EMAIL_TEMPLATES
from response_tracker import ResponseTracker
from dashboard import AwarenessDashboard


# -----------------------------------------
# Application Theme
# -----------------------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PhishingSimulationApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Phishing Awareness | Security Simulator")
        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)

        self.selected_email = None
        self.dashboard_window = None

        self.tracker = ResponseTracker()

        self.setup_styles()
        self.create_interface()
        self.load_inbox()

    # -------------------------------------
    # Treeview Styling
    # -------------------------------------

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1f2937",
            foreground="#e5e7eb",
            fieldbackground="#1f2937",
            rowheight=52,
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#293548",
            foreground="#c4b5fd",
            font=("Arial", 9, "bold"),
            relief="flat",
            padding=12
        )

        style.map(
            "Treeview",
            background=[("selected", "#49377a")],
            foreground=[("selected", "#ffffff")]
        )

    # -------------------------------------
    # Main Interface
    # -------------------------------------

    def create_interface(self):

        self.main_container = ctk.CTkFrame(
            self.root,
            fg_color="transparent",
            corner_radius=0
        )

        self.main_container.pack(
            fill="both",
            expand=True
        )

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self.main_container,
            width=220,
            corner_radius=0,
            fg_color="#151c2b"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # Branding
        brand_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        brand_frame.pack(
            fill="x",
            padx=20,
            pady=(30, 35)
        )

        ctk.CTkLabel(
            brand_frame,
            text="◈  SECUREMAIL",
            font=("Arial", 19, "bold"),
            text_color="#c4b5fd"
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand_frame,
            text="PHISHING SIMULATOR",
            font=("Arial", 9, "bold"),
            text_color="#64748b"
        ).pack(
            anchor="w",
            pady=(7, 0)
        )

        # Navigation
        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=("Arial", 10, "bold"),
            text_color="#64748b"
        ).pack(
            anchor="w",
            padx=22,
            pady=(0, 12)
        )

        self.inbox_nav = ctk.CTkButton(
            self.sidebar,
            text="✉   Inbox",
            height=43,
            corner_radius=9,
            anchor="w",
            fg_color="#49377a",
            hover_color="#59448e",
            text_color="#ffffff",
            font=("Arial", 12, "bold"),
            command=self.show_inbox
        )

        self.inbox_nav.pack(
            fill="x",
            padx=12,
            pady=4
        )

        self.dashboard_nav = ctk.CTkButton(
            self.sidebar,
            text="▦   Awareness Dashboard",
            height=43,
            corner_radius=9,
            anchor="w",
            fg_color="transparent",
            hover_color="#293548",
            text_color="#cbd5e1",
            font=("Arial", 11),
            command=self.open_dashboard
        )

        self.dashboard_nav.pack(
            fill="x",
            padx=12,
            pady=4
        )

        # Sidebar footer
        footer = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        footer.pack(
            side="bottom",
            fill="x",
            padx=18,
            pady=22
        )

        ctk.CTkLabel(
            footer,
            text="SECURITY TRAINING",
            font=("Arial", 9, "bold"),
            text_color="#64748b"
        ).pack(anchor="w")

        ctk.CTkLabel(
            footer,
            text="Educational simulation only",
            font=("Arial", 9),
            text_color="#94a3b8"
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        # Main content area
        self.main_area = ctk.CTkFrame(
            self.main_container,
            fg_color="#111827",
            corner_radius=0
        )

        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        # Header
        header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 20)
        )

        header_text = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        header_text.pack(side="left")

        ctk.CTkLabel(
            header_text,
            text="Email Inbox",
            font=("Arial", 25, "bold"),
            text_color="#f1f5f9"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header_text,
            text="Review simulated emails and identify suspicious messages.",
            font=("Arial", 11),
            text_color="#94a3b8"
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        ctk.CTkLabel(
            header,
            text="●  SIMULATION ACTIVE",
            font=("Arial", 10, "bold"),
            text_color="#34d399",
            fg_color="#1b352e",
            corner_radius=8,
            padx=12,
            pady=9
        ).pack(side="right")

        # Content layout
        content = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 25)
        )

        content.grid_columnconfigure(0, weight=2)
        content.grid_columnconfigure(1, weight=3)
        content.grid_rowconfigure(0, weight=1)

        # ---------------------------------
        # Inbox Panel
        # ---------------------------------

        inbox_frame = ctk.CTkFrame(
            content,
            fg_color="#1f2937",
            corner_radius=15
        )

        inbox_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        ctk.CTkLabel(
            inbox_frame,
            text="YOUR INBOX",
            font=("Arial", 14, "bold"),
            text_color="#c4b5fd"
        ).pack(
            anchor="w",
            padx=20,
            pady=(22, 5)
        )

        ctk.CTkLabel(
            inbox_frame,
            text="Simulated email messages",
            font=("Arial", 10),
            text_color="#94a3b8"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        table_frame = ctk.CTkFrame(
            inbox_frame,
            fg_color="#1f2937",
            corner_radius=10
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0, 15)
        )

        self.email_list = ttk.Treeview(
            table_frame,
            columns=("sender", "subject"),
            show="headings",
            selectmode="browse"
        )

        self.email_list.heading("sender", text="SENDER")
        self.email_list.heading("subject", text="SUBJECT")

        self.email_list.column(
            "sender",
            width=130,
            minwidth=110,
            stretch=False,
            anchor="w"
        )

        self.email_list.column(
            "subject",
            width=230,
            minwidth=160,
            stretch=True,
            anchor="w"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.email_list.yview
        )

        self.email_list.configure(
            yscrollcommand=scrollbar.set
        )

        self.email_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.email_list.bind(
            "<<TreeviewSelect>>",
            self.display_email
        )

        # ---------------------------------
        # Email Reading Panel
        # ---------------------------------

        reading_frame = ctk.CTkFrame(
            content,
            fg_color="#1f2937",
            corner_radius=15
        )

        reading_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(10, 0)
        )

        ctk.CTkLabel(
            reading_frame,
            text="MESSAGE PREVIEW",
            font=("Arial", 13, "bold"),
            text_color="#c4b5fd"
        ).pack(
            anchor="w",
            padx=22,
            pady=(22, 18)
        )

        self.sender_label = ctk.CTkLabel(
            reading_frame,
            text="Select an email to read",
            font=("Arial", 11, "bold"),
            text_color="#a5b4fc",
            anchor="w",
            justify="left",
            wraplength=580
        )

        self.sender_label.pack(
            fill="x",
            padx=22,
            pady=(0, 12)
        )

        self.subject_label = ctk.CTkLabel(
            reading_frame,
            text="No message selected",
            font=("Arial", 19, "bold"),
            text_color="#f1f5f9",
            anchor="w",
            justify="left",
            wraplength=580
        )

        self.subject_label.pack(
            fill="x",
            padx=22,
            pady=(0, 18)
        )

        self.body_text = ctk.CTkTextbox(
            reading_frame,
            corner_radius=10,
            fg_color="#293548",
            text_color="#e2e8f0",
            font=("Arial", 12),
            wrap="word",
            activate_scrollbars=True
        )

        self.body_text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        self.body_text.insert(
            "1.0",
            "Choose an email from your inbox to view its contents here."
        )

        self.body_text.configure(state="disabled")

        # Simulated link
        self.link_button = ctk.CTkButton(
            reading_frame,
            text="Open Simulated Link",
            command=self.simulate_link,
            height=38,
            corner_radius=8,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            text_color="#ffffff",
            font=("Arial", 11, "bold")
        )

        self.link_button.pack_forget()

        # Action buttons
        button_frame = ctk.CTkFrame(
            reading_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )

        self.report_button = ctk.CTkButton(
            button_frame,
            text="⚑  Report Phishing",
            command=self.report_phishing,
            height=42,
            corner_radius=9,
            fg_color="#e45b78",
            hover_color="#c74663",
            text_color="#ffffff",
            font=("Arial", 11, "bold"),
            state="disabled"
        )

        self.report_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 6)
        )

        self.clear_button = ctk.CTkButton(
            button_frame,
            text="Clear Selection",
            command=self.clear_selection,
            height=42,
            corner_radius=9,
            fg_color="#374151",
            hover_color="#475569",
            text_color="#e2e8f0",
            font=("Arial", 10, "bold")
        )

        self.clear_button.pack(
            side="left",
            padx=(6, 0)
        )

        self.status_label = ctk.CTkLabel(
            reading_frame,
            text="Select an email to begin the simulation.",
            font=("Arial", 10),
            text_color="#94a3b8"
        )

        self.status_label.pack(pady=(8, 17))

    # -------------------------------------
    # Load Emails
    # -------------------------------------

    def load_inbox(self):

        for index, email in enumerate(EMAIL_TEMPLATES):

            self.email_list.insert(
                "",
                tk.END,
                iid=str(index),
                values=(
                    email["sender"],
                    email["subject"]
                )
            )

    # -------------------------------------
    # Display Selected Email
    # -------------------------------------

    def display_email(self, event=None):

        selection = self.email_list.selection()

        if not selection:
            return

        index = int(selection[0])

        self.selected_email = dict(EMAIL_TEMPLATES[index])

        email = self.selected_email

        email.setdefault("id", index + 1)

        if "is_phishing" not in email:

            email["is_phishing"] = (
                str(email.get("category", "")).upper()
                == "PHISHING"
            )

        self.tracker.record_action(email, "opened")

        self.report_button.configure(state="normal")

        self.sender_label.configure(
            text=(
                f"From: {email['sender']} "
                f"<{email['sender_email']}>"
            )
        )

        self.subject_label.configure(text=email["subject"])

        self.body_text.configure(state="normal")
        self.body_text.delete("1.0", tk.END)
        self.body_text.insert("1.0", email["body"])
        self.body_text.configure(state="disabled")

        if email["link_text"]:

            self.link_button.configure(
                text=email["link_text"],
                state="normal"
            )

            self.link_button.pack(pady=(10, 5))

        else:

            self.link_button.pack_forget()

        self.status_label.configure(
            text="Review the email carefully before taking action."
        )

    # -------------------------------------
    # Simulate Link Interaction
    # -------------------------------------

    def simulate_link(self):

        if self.selected_email is None:
            return

        self.tracker.record_action(
            self.selected_email,
            "link_clicked"
        )

        messagebox.showinfo(
            "Simulated Link",
            "You clicked a simulated email link.\n\n"
            "This is a safe educational simulation.\n"
            "No external website was opened.\n\n"
            "Your interaction has been recorded.",
            parent=self.root
        )

    # -------------------------------------
    # Report Phishing
    # -------------------------------------

    def report_phishing(self):

        if self.selected_email is None:

            messagebox.showwarning(
                "No Email Selected",
                "Please select an email first.",
                parent=self.root
            )

            return

        result = self.tracker.record_action(
            self.selected_email,
            "reported"
        )

        if result == 1:

            messagebox.showinfo(
                "Correct Report!",
                "Well done!\n\n"
                "You correctly identified and reported "
                "a phishing email.\n\n"
                "Your action has been recorded.",
                parent=self.root
            )

        else:

            messagebox.showwarning(
                "False Alarm",
                "This email was legitimate.\n\n"
                "Reporting a genuine email as phishing "
                "is considered a false alarm.\n\n"
                "Your action has been recorded.",
                parent=self.root
            )

    # -------------------------------------
    # Clear Selection
    # -------------------------------------

    def clear_selection(self):

        self.email_list.selection_remove(
            self.email_list.selection()
        )

        self.selected_email = None

        self.sender_label.configure(
            text="Select an email to read"
        )

        self.subject_label.configure(
            text="No message selected"
        )

        self.body_text.configure(state="normal")
        self.body_text.delete("1.0", tk.END)

        self.body_text.insert(
            "1.0",
            "Choose an email from your inbox to view its contents here."
        )

        self.body_text.configure(state="disabled")

        self.link_button.pack_forget()
        self.report_button.configure(state="disabled")

        self.status_label.configure(
            text="Select an email to begin the simulation."
        )

    # -------------------------------------
    # Show Inbox
    # -------------------------------------

    def show_inbox(self):

        self.inbox_nav.configure(fg_color="#49377a")
        self.dashboard_nav.configure(fg_color="transparent")

        self.main_area.lift()

    # -------------------------------------
    # Open Dashboard
    # -------------------------------------

    def open_dashboard(self):

        self.inbox_nav.configure(fg_color="transparent")
        self.dashboard_nav.configure(fg_color="#49377a")

        if (
            self.dashboard_window is not None
            and self.dashboard_window.winfo_exists()
        ):

            self.dashboard_window.refresh_dashboard()

        else:

            self.dashboard_window = AwarenessDashboard(self.root)

        self.dashboard_window.update_idletasks()

        self.dashboard_window.attributes("-topmost", True)
        self.dashboard_window.lift()
        self.dashboard_window.focus_force()

        self.dashboard_window.after(
            500,
            lambda: self.dashboard_window.attributes("-topmost", False)
            if (
                self.dashboard_window is not None
                and self.dashboard_window.winfo_exists()
            )
            else None
        )


# -----------------------------------------
# Run Application
# -----------------------------------------

if __name__ == "__main__":

    root = ctk.CTk()

    app = PhishingSimulationApp(root)

    root.mainloop()
