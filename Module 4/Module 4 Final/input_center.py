from percentage import Percentage
from lottery import LotterySystem
from rearranging import Rearranging
#bütün inputlar ilk buradan geçiyor
class Input:
    

    def __init__(self):
        self.running = True #self runing'i false yapmadığımız sürece kod kendini tekrarlamaya devam ediyor
        # Default weight values
        self.alpha_disability = 2
        self.beta_high_ach = 1
        self.base_weight = 1
        self.achievement_threshold = 85

    def show_menu(self):
        #ana menüde sorduğumuz sorular
        while self.running:
            print("\n◢◤◢◤◢◤◢◤ Dorm Lottery Main Menu ◢◤◢◤◢◤◢◤")
            print("1. Run the dorm lottery")
            print("2. Test a student's chance of getting a single room")
            print("3. Adjust students (remove temporarily and recalc)")
            print("4. Adjust lottery weights")  # new option
            print("5. Exit")
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                self.run_lottery()
            elif choice == "2":
                self.handle_percentage_test()
            elif choice == "3":
                self.run_rearranging()
            elif choice == "4":
                self.adjust_weights()  # call the new weight adjustment method
            elif choice == "5":
                print("\nTerminating program.\n")
                self.running = False
            else:
                print("\n Invalid choice. Try again.\n")

    def run_lottery(self):
        #CVS file'ını okuyor ne kadar önemli olduğuna göre katsayı veriyor, çekilişi yapıyor sonrada kimin nereye girdiğini yazıyor 
        print("\nRunning the dorm lottery...\n")
        system = LotterySystem(
            input_file="students.csv",
            single_output="single_rooms.csv",
            double_output="double_rooms.csv",
            total_single_rooms=40,
            achievement_threshold=self.achievement_threshold,
            alpha_disability=self.alpha_disability,
            beta_high_ach=self.beta_high_ach,
            base_weight=self.base_weight
        )
        system.run()

    def handle_percentage_test(self):  # single percentage simulation (ID-based)
        from student_data_handler import StudentDataHandler

        handler = StudentDataHandler()
        students = handler.read_students("students.csv")  # read all students from CSV

        # --- Step 1: Get valid student ID ---
        while True:
            student_id = input("\nEnter the student's ID: ").strip().lower()

            if not student_id:
                print("!!! -Please enter a valid student ID.")
                continue

            # find student by ID
            target = next((s for s in students if s.id.strip().lower() == student_id), None)

            if not target:
                print(f"!!! -No student found with ID '{student_id}'. Try again.")
            else:
                print(f"\n Student found: {target.id} - {target.name} (Score: {target.score}, Disabled: {target.disabled})")
                break

        while True:
            runs_input = input("\nHow many times to run the test? (1-100, default 10): ").strip()

            if runs_input == "":
                runs = 10
                break

            if not runs_input.isdigit():
                print("!!! -Invalid input! Please enter a number between 1 and 100.")
                continue

            runs = int(runs_input)

            if 1 <= runs <= 100:
                break
            else:
                print("!!! -Please enter a number between 1 and 100.")

        # --- Step 3: Run the percentage simulation ---
        test = Percentage(runs)
        test.run_test(target.id)
        
    #öğrenci değiştirme "rearranging" dosyasını açıyor
    def run_rearranging(self):
        rearranger = Rearranging(total_single_rooms=40)
        rearranger.run()
        
    # ağırlıkları değiştirme
    def adjust_weights(self):
        
        print("\n◢◤◢◤◢◤◢◤ Adjust Lottery Weights ◢◤◢◤◢◤◢◤")
        try:
           
            alpha = input(f"Enter Special Needs Bonus [{self.alpha_disability}]: ").strip()
           
            beta = input(f"Enter High Achievers Bonus [{self.beta_high_ach}]: ").strip()
           
            threshold = input(f"Enter High Achievement Threshold [{self.achievement_threshold}]: ").strip()

            # ✅ validate and update alpha
            if alpha:
           
                alpha_val = float(alpha)
           
                if 0 <= alpha_val <= 5:
                    self.alpha_disability = alpha_val
                else:
                    print("\n !!! -Alpha must be between 0 and 5. Keeping previous value.")

            # ✅ validate and update beta
            if beta:
                beta_val = float(beta)
                if 0 <= beta_val <= 5:
                    self.beta_high_ach = beta_val
                else:
                    print("\n !!! -Beta must be between 0 and 5. Keeping previous value.")

          
            if threshold:
                threshold_val = float(threshold)
                if threshold_val >= 0 and threshold_val<=100:
                    self.achievement_threshold = threshold_val
                else:
                    print("\n !!! -Threshold cannot be negative or bigger than 100. Keeping previous value.")

            print("\n Weights updated successfully!")
            print(f"Alpha: {self.alpha_disability}, Beta: {self.beta_high_ach}, Threshold: {self.achievement_threshold}")

        except ValueError:
            print("\n !X! Invalid input. Please enter numeric values.")
