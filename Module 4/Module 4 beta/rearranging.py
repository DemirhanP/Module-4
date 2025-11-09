from lottery import LotterySystem
from student_data_handler import StudentDataHandler
#nergizin fikri
class Rearranging:

    def __init__(self, total_single_rooms=40):
        self.handler = StudentDataHandler()
        self.students = self.handler.read_students("students.csv")  # orijinel liste
        self.active_students = self.students[:]  # kopyalıyoruz kodun içindeki değişiklikleri dosyayı etkilememek için
        self.total_single_rooms = total_single_rooms

    def show_active_students(self):
        print("\nCurrent active students:")
        for s in self.active_students:
            print(f"{s.id}: {s.name} | Score: {s.score} | Disabled: {s.disabled}")

    def remove_student(self):
        self.show_active_students()
        student_name = input("\nEnter the name of the student to remove: ").strip().lower()

        # listede öğrenciyi bul
        target = next((s for s in self.active_students if s.name.strip().lower() == student_name), None)
        if not target:
            print(f"\n! Student '{student_name}' not found in current active list.\n")
            return

        self.active_students.remove(target)
        print(f"\n✔ {target.name} removed from the current lottery.\n")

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

        # sonucu yazıyor
        system.print_table("SINGLE ROOMS (Adjusted Lottery)", singles)
        system.print_table("DOUBLE ROOMS (Adjusted Lottery)", doubles)

    def run(self):
        #Terminalde görüken kısım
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
