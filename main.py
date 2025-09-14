import tkinter as tk
from tkinter import messagebox

class BowlingScoreCalculator:
    """
    A class to handle the bowling score calculation logic.
    It takes a list of throws and computes the frame-by-frame and total score.
    """
    def __init__(self, throws):
        self.throws = throws
        self.throw_index = 0
        self.frame_scores = []
        self.total_score = 0

    def calculate_score(self):
        """
        Calculates the score for a full 10-frame bowling game.
        """
        self.frame_scores = []
        self.total_score = 0
        self.throw_index = 0

        for frame in range(10):
            frame_score = 0

            # Check for a strike
            if self.is_strike():
                frame_score = 10 + self.strike_bonus()
                self.throw_index += 1

            # Check for a spare
            elif self.is_spare():
                frame_score = 10 + self.spare_bonus()
                self.throw_index += 2

            # Open frame
            else:
                frame_score = self.sum_of_balls_in_frame()
                self.throw_index += 2

            self.total_score += frame_score
            self.frame_scores.append({'frame': frame + 1, 'score': frame_score, 'total': self.total_score})

        return self.frame_scores, self.total_score

    # --- Helper methods for score calculation ---

    def is_strike(self):
        """Checks if the current throw is a strike."""
        return self.throws[self.throw_index] == 10

    def is_spare(self):
        """Checks if the current frame is a spare."""
        return self.throws[self.throw_index] + self.throws[self.throw_index + 1] == 10

    def strike_bonus(self):
        """Calculates the bonus for a strike."""
        return self.throws[self.throw_index + 1] + self.throws[self.throw_index + 2]

    def spare_bonus(self):
        """Calculates the bonus for a spare."""
        return self.throws[self.throw_index + 2]

    def sum_of_balls_in_frame(self):
        """Calculates the score for a standard frame."""
        return self.throws[self.throw_index] + self.throws[self.throw_index + 1]


class BowlingGUI:
    """
    A class to create and manage the Tkinter GUI for the bowling calculator.
    """
    def __init__(self, master):
        self.master = master
        master.title("Bowling Score Calculator")
        master.geometry("600x600")
        master.configure(bg="#f0f0f0")

        # Set up UI elements
        self.main_frame = tk.Frame(master, bg="#f0f0f0", padx=20, pady=20)
        self.main_frame.pack(expand=True, fill="both")

        self.title_label = tk.Label(self.main_frame, text="Bowling Score Calculator", font=("Arial", 24, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=(0, 20))

        self.entry_label = tk.Label(self.main_frame, text="Enter throws (e.g., 10,7,3,9,0,...):", font=("Arial", 12), bg="#f0f0f0")
        self.entry_label.pack()

        self.throws_entry = tk.Entry(self.main_frame, width=50, font=("Arial", 12))
        self.throws_entry.pack(pady=(5, 10))

        self.calculate_button = tk.Button(self.main_frame, text="Calculate Score", command=self.run_calculation, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", bd=0, relief="flat", padx=10, pady=5)
        self.calculate_button.pack(pady=5)

        self.test_frame = tk.Frame(self.main_frame, bg="#f0f0f0")
        self.test_frame.pack(pady=10)

        # Test case buttons
        test_cases = {
            "All Zeros": '0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0',
            "All Strikes": '10,10,10,10,10,10,10,10,10,10,10,10',
            "All Spares": '5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5',
            "Your Case": '10,7,3,9,0,10,0,8,8,2,10,10,6,3,7,2'
        }

        for name, throws in test_cases.items():
            button = tk.Button(self.test_frame, text=name, command=lambda t=throws: self.run_test_case(t), font=("Arial", 10), bg="#add8e6", padx=5, pady=2)
            button.pack(side="left", padx=5)

        self.result_frame = tk.Frame(self.main_frame, bg="#f0f0f0", pady=20)
        self.result_frame.pack(pady=10)

        self.score_labels = []
        for i in range(10):
            frame_label = tk.Label(self.result_frame, text=f"Frame {i+1}: --", font=("Arial", 12), bg="#f0f0f0")
            frame_label.grid(row=i, column=0, sticky="w", pady=2)
            self.score_labels.append(frame_label)

        self.total_label = tk.Label(self.main_frame, text="Final Score: --", font=("Arial", 18, "bold"), bg="#f0f0f0")
        self.total_label.pack(pady=10)

    def run_test_case(self, throws_string):
        """Sets the input field to a test case and runs the calculation."""
        self.throws_entry.delete(0, tk.END)
        self.throws_entry.insert(0, throws_string)
        self.run_calculation()

    def run_calculation(self):
        """
        Retrieves input, validates it, and updates the GUI with the calculated score.
        """
        input_throws = self.throws_entry.get().split(',')
        try:
            throws_list = [int(t.strip()) for t in input_throws if t.strip()]
            if not throws_list:
                raise ValueError("Input cannot be empty.")

            # Instantiate the calculator with the user's throws
            calculator = BowlingScoreCalculator(throws_list)
            frame_scores, final_score = calculator.calculate_score()

            self.update_gui(frame_scores, final_score)

        except (ValueError, IndexError) as e:
            # Display an error message if input is invalid
            messagebox.showerror("Invalid Input", f"An error occurred: {e}\nPlease check your throws input.")

    def update_gui(self, frame_scores, final_score):
        """Updates the Tkinter labels with the new score data."""
        for i, score_data in enumerate(frame_scores):
            self.score_labels[i].config(text=f"Frame {score_data['frame']}: {score_data['score']} (Total: {score_data['total']})")

        self.total_label.config(text=f"Final Score: {final_score}")


if __name__ == '__main__':
    root = tk.Tk()
    app = BowlingGUI(root)
    root.mainloop()
