from lottery import LotterySystem
from student_data_handler import StudentDataHandler
import statistics

#nergizin fikri

class Rearranging:

    def __init__(self, total_single_rooms=40):
        self.handler = StudentDataHandler()
        self.students = self.handler.read_students("students.csv") # the original list of students loaded from the CSV file
        self.active_students = self.students[:]  # We make a copy so that changes in the code don't affect the file.
        self.total_single_rooms = total_single_rooms

    def show_active_students(self):
        print("\nCurrent active students:")
        for s in self.active_students:
            print(f"{s.id}: {s.name} | Score: {s.score} | Disabled: {s.disabled}")

        
    def remove_student(self):
        """Removes a student from the current active list by ID only."""
        self.show_active_students()
        student_id = input("\nEnter the ID of the student to remove: ").strip().lower()

        if not student_id:
            print("\n  No input given — please type a valid student ID.\n")
            return

        # Find student by ID
        target = next((s for s in self.active_students if s.id.strip().lower() == student_id), None)

        if not target:
            print(f"\n Student with ID '{student_id}' not found in the current active list.\n")
            return

        # Remove and confirm
        self.active_students.remove(target)
        print(f"\n Student {target.id} - {target.name} removed from the current lottery.\n")

    def calculate_variance(self, students):
        """Calculates fairness variance based on each student's probability."""
        total_weight = sum(s.weight for s in students)
        if total_weight == 0:
            print("⚠️  Total weight is zero — cannot compute variance.")
            return 0

        # Each student's probability of winning a single room
        probabilities = [s.weight / total_weight for s in students]

        # Population variance (pvariance)
        variance = statistics.pvariance(probabilities)
        return variance

    def recalculate(self):
        system = LotterySystem(
            input_file="students.csv",  # kopya dosyayı değiştiriyor
            single_output="single_rooms.csv",
            double_output="double_rooms.csv",
            total_single_rooms=self.total_single_rooms
        )

        # katsayılara bakıyor
        for s in self.active_students:
            s.compute_weight(
                alpha=system.alpha_disability,
                beta=system.beta_high_ach,
                base=system.base_weight,
                threshold=system.achievement_threshold
            )

        # şuan kullandığımız dosyaya katsayıları uyguluyoruz
        winners = system.weighted_lottery(self.active_students, system.total_single_rooms)
        winner_ids = {w.id for w in winners}

        singles = [s for s in self.active_students if s.id in winner_ids]
        doubles = [s for s in self.active_students if s.id not in winner_ids]

        #Shows the results
        system.print_table("SINGLE ROOMS (Adjusted Lottery)", singles)
        system.print_table("DOUBLE ROOMS (Adjusted Lottery)", doubles)

    def run(self):
        
        while True:
            print("\n◢◤◢◤◢◤◢◤ Rearranging Menu ◢◤◢◤◢◤◢◤")
            print("1. Remove a student")
            print("2. Recalculate lottery with current students")
            print("3. Show current active students")
            print("4. Exit to main menu")

            choice = input("Enter your choice (1-4): ").strip()
            if choice == "1":
                self.remove_student()
            elif choice == "2":
                self.recalculate()
            elif choice == "3":
                self.show_active_students()
            elif choice == "4":
                print("\n Exiting rearranging module.\n")
                break
            else:
                print("\nX Invalid choice. Try again.\n")
