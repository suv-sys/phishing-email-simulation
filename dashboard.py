
import customtkinter as ctk
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from awareness_report import generate_awareness_report
from database import reset_interactions


# -----------------------------------------
# Application Theme
# -----------------------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class AwarenessDashboard(ctk.CTkToplevel):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.title("Phishing Awareness | Analytics Dashboard")
        self.geometry("1100x750")
        self.minsize(900, 650)

        self.configure(fg_color="#111827")

        self.create_interface()
        self.refresh_dashboard()

    # -------------------------------------
    # Main Interface
    # -------------------------------------

    def create_interface(self):

        # Header
        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 10)
        )

        title_area = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_area.pack(side="left")

        ctk.CTkLabel(
            title_area,
            text="AWARENESS ANALYTICS",
            font=("Arial", 25, "bold"),
            text_color="#cba6f7"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_area,
            text="Monitor phishing awareness and user responses",
            font=("Arial", 12),
            text_color="#9ca3af"
        ).pack(anchor="w", pady=(5, 0))

        # Header buttons
        button_area = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        button_area.pack(side="right", pady=8)

        self.reset_button = ctk.CTkButton(
            button_area,
            text="Reset Simulation",
            width=145,
            height=38,
            corner_radius=10,
            fg_color="#dc2626",
            hover_color="#b91c1c",
            command=self.reset_simulation
        )

        self.reset_button.pack(side="right", padx=(10, 0))

        self.refresh_button = ctk.CTkButton(
            button_area,
            text="↻  Refresh Data",
            width=145,
            height=38,
            corner_radius=10,
            fg_color="#7c3aed",
            hover_color="#6d28d9",
            command=self.refresh_dashboard
        )

        self.refresh_button.pack(side="right")

        # Main content
        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        # Statistics cards
        self.cards_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.cards_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        self.cards_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        self.metric_cards = {}

        metrics = [
            ("Emails Opened", "total_opened", "#60a5fa"),
            ("Correct Reports", "correct_reports", "#34d399"),
            ("Unsafe Clicks", "unsafe_clicks", "#f87171"),
            ("False Reports", "false_reports", "#fbbf24")
        ]

        for column, (label, key, color) in enumerate(metrics):

            card = ctk.CTkFrame(
                self.cards_frame,
                fg_color="#1f2937",
                corner_radius=15,
                height=115
            )

            card.grid(
                row=0,
                column=column,
                padx=7,
                sticky="ew"
            )

            card.grid_propagate(False)

            ctk.CTkLabel(
                card,
                text=label,
                font=("Arial", 12),
                text_color="#9ca3af"
            ).pack(
                anchor="w",
                padx=16,
                pady=(18, 5)
            )

            value_label = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 27, "bold"),
                text_color=color
            )

            value_label.pack(
                anchor="w",
                padx=16
            )

            self.metric_cards[key] = value_label

        # Lower dashboard section
        lower_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        lower_frame.pack(
            fill="both",
            expand=True
        )

        lower_frame.grid_columnconfigure(0, weight=1)
        lower_frame.grid_columnconfigure(1, weight=2)
        lower_frame.grid_rowconfigure(0, weight=1)

        # Awareness score card
        score_frame = ctk.CTkFrame(
            lower_frame,
            fg_color="#1f2937",
            corner_radius=15
        )

        score_frame.grid(
            row=0,
            column=0,
            padx=(0, 10),
            sticky="nsew"
        )

        ctk.CTkLabel(
            score_frame,
            text="OVERALL AWARENESS",
            font=("Arial", 14, "bold"),
            text_color="#cba6f7"
        ).pack(pady=(35, 20))

        self.score_label = ctk.CTkLabel(
            score_frame,
            text="0%",
            font=("Arial", 48, "bold"),
            text_color="#34d399"
        )

        self.score_label.pack(pady=10)

        self.score_description = ctk.CTkLabel(
            score_frame,
            text="Waiting for interaction data",
            font=("Arial", 11),
            text_color="#9ca3af"
        )

        self.score_description.pack(pady=10)

        self.score_progress = ctk.CTkProgressBar(
            score_frame,
            width=180,
            height=12,
            progress_color="#34d399",
            fg_color="#374151"
        )

        self.score_progress.pack(pady=20)
        self.score_progress.set(0)

        # Chart card
        chart_frame = ctk.CTkFrame(
            lower_frame,
            fg_color="#1f2937",
            corner_radius=15
        )

        chart_frame.grid(
            row=0,
            column=1,
            padx=(10, 0),
            sticky="nsew"
        )

        ctk.CTkLabel(
            chart_frame,
            text="USER RESPONSE ANALYSIS",
            font=("Arial", 14, "bold"),
            text_color="#cba6f7"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        self.figure = Figure(
            figsize=(5, 3.5),
            dpi=100,
            facecolor="#1f2937"
        )

        self.axes = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        # Footer
        ctk.CTkLabel(
            self.content,
            text="PHISHING AWARENESS SIMULATION  •  ANALYTICS",
            font=("Arial", 10),
            text_color="#6b7280"
        ).pack(pady=(15, 5))

    # -------------------------------------
    # Refresh Dashboard
    # -------------------------------------

    def refresh_dashboard(self):

        report = generate_awareness_report()

        # Update statistic cards
        for key, label in self.metric_cards.items():

            label.configure(
                text=str(report[key])
            )

        # Update awareness score
        score = report["awareness_score"]

        self.score_label.configure(
            text=f"{score}%"
        )

        self.score_progress.set(score / 100)

        if score >= 75:
            description = "Good phishing awareness"
            score_color = "#34d399"

        elif score >= 40:
            description = "Awareness needs improvement"
            score_color = "#fbbf24"

        else:
            description = "More security training recommended"
            score_color = "#f87171"

        self.score_label.configure(text_color=score_color)

        self.score_progress.configure(
            progress_color=score_color
        )

        self.score_description.configure(
            text=description
        )

        # Update bar chart
        self.axes.clear()

        categories = [
            "Correct Reports",
            "Unsafe Clicks",
            "False Reports"
        ]

        values = [
            report["correct_reports"],
            report["unsafe_clicks"],
            report["false_reports"]
        ]

        colors = [
            "#34d399",
            "#f87171",
            "#fbbf24"
        ]

        bars = self.axes.bar(
            categories,
            values,
            color=colors,
            width=0.55
        )

        self.axes.set_facecolor("#1f2937")

        self.axes.set_ylabel(
            "Number of Responses",
            color="#d1d5db",
            fontsize=9
        )

        self.axes.tick_params(
            axis="x",
            colors="#d1d5db",
            labelsize=8
        )

        self.axes.tick_params(
            axis="y",
            colors="#d1d5db",
            labelsize=8
        )

        self.axes.spines["bottom"].set_color("#4b5563")
        self.axes.spines["left"].set_color("#4b5563")
        self.axes.spines["top"].set_visible(False)
        self.axes.spines["right"].set_visible(False)

        self.axes.set_ylim(
            0,
            max(values + [1]) * 1.25
        )

        self.axes.grid(
            axis="y",
            alpha=0.15
        )

        self.axes.set_axisbelow(True)

        for bar, value in zip(bars, values):

            self.axes.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                str(value),
                ha="center",
                va="bottom",
                color="white",
                fontsize=9
            )

        self.figure.tight_layout()
        self.canvas.draw()

    # -------------------------------------
    # Reset Simulation
    # -------------------------------------

    def reset_simulation(self):

        confirm = messagebox.askyesno(
            "Reset Simulation",
            "Are you sure you want to reset the simulation?\n\n"
            "All previous interaction records will be deleted.\n"
            "Dashboard statistics will return to zero.\n\n"
            "This action cannot be undone.",
            parent=self
        )

        if not confirm:
            return

        try:

            reset_interactions()

            # Immediately update dashboard
            self.refresh_dashboard()

            messagebox.showinfo(
                "Simulation Reset",
                "Simulation data has been successfully reset.\n\n"
                "All dashboard statistics are now zero.",
                parent=self
            )

        except Exception as error:

            messagebox.showerror(
                "Reset Failed",
                f"Could not reset simulation data:\n{error}",
                parent=self
            )


# -----------------------------------------
# Run Dashboard Independently for Testing
# -----------------------------------------

if __name__ == "__main__":

    app = ctk.CTk()
    app.withdraw()

    dashboard = AwarenessDashboard(app)

    app.mainloop()
