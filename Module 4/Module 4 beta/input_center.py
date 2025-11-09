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

    def handle_percentage_test(self): #tekli yüzdelik oranlı simülasyon
        
        student_name = input("\nEnter the student's name: ").strip()

        runs_input = input("How many times to run the test? (default 10 times): ").strip()
        if runs_input.isdigit() and int(runs_input) > 0:
            runs = int(runs_input)
        else:
            runs = 10  # default fallback

        test = Percentage(runs)
        test.run_test(student_name)
        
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

            if alpha:#alpha= özel durum
                self.alpha_disability = float(alpha)
            if beta:
                self.beta_high_ach = float(beta)
            if threshold:
                self.achievement_threshold = float(threshold)

            print("\n✔ Weights updated successfully!")
            print(f"Alpha: {self.alpha_disability}, Beta: {self.beta_high_ach}, Threshold: {self.achievement_threshold}")

        except ValueError:
            print("\nX Invalid input. Please enter numeric values.")
