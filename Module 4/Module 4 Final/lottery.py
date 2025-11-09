import random
import statistics
from student_data_handler import StudentDataHandler
 #çekilişin yapıldığı class
class LotterySystem:
    

    def __init__(self, input_file, single_output, double_output,
                 total_single_rooms=40, achievement_threshold=85,
                 alpha_disability=2, beta_high_ach=1, base_weight=1):
        self.input_file = input_file
        self.single_output = single_output
        self.double_output = double_output
        self.total_single_rooms = total_single_rooms
        self.achievement_threshold = achievement_threshold
        self.alpha_disability = alpha_disability
        self.beta_high_ach = beta_high_ach
        self.base_weight = base_weight
        self.handler = StudentDataHandler()

    def weighted_lottery(self, students, k):#Katsayıları ile ayarlanmış çekiliş
        
        pool = students[:]
        winners = []
        for _ in range(k):
            total_w = sum(s.weight for s in pool)
            r = random.uniform(0, total_w)
            upto = 0
            for i, s in enumerate(pool):
                upto += s.weight
                if upto >= r:
                    winners.append(s)
                    pool.pop(i)
                    break
        return winners
        
    
    
    def print_table(self, title, students):
        # dynamic width settings
        id_width = max(6, max(len(s.id) for s in students) if students else 6)
        name_width = max(10, min(28, max(len(s.name) for s in students) if students else 10))
        score_width = 6
        special_width = max(12, len("Special Needs"))
        weight_width = max(6, len("Weight"))

        # header
        print(f"\n◢◤◢◤◢◤◢◤ {title} ◢◤◢◤◢◤◢◤")
        header = (
            f"{'ID':<{id_width}} | "
            f"{'Name':<{name_width}} | "
            f"{'GPA':<{score_width}} | "
            f"{'Special Needs':<{special_width}} | "
            f"{'Weight':<{weight_width}}"
        )
        print(header)
        print("-" * len(header))

        # rows
        for s in students:
            name = s.name
            if len(name) > name_width:
                name = name[:name_width-3] + "..."
            special = "Yes" if s.disabled == 1 else "No"
            row = (
                f"{s.id:<{id_width}} | "
                f"{name:<{name_width}} | "
                f"{s.score:<{score_width}.1f} | "
                f"{special:<{special_width}} | "
                f"{s.weight:<{weight_width}.1f}"
            )
            print(row)

        print("-" * len(header))
        print(f"Total: {len(students)} students\n")

    def calculate_variance(self, students):
        """Calculates fairness variance based on each student's probability"""
        total_weight = sum(s.weight for s in students)
        if total_weight == 0:
            print("⚠️  Total weight is zero — cannot compute variance.")
            return 0

        # Each student's probability of winning a single room
        probabilities = [s.weight / total_weight for s in students]

        # Use population variance (pvariance)
        variance = statistics.pvariance(probabilities)
        return variance


    def run(self):
        #çekiliş
        students = self.handler.read_students(self.input_file)#CVS dosyasını okuyor

        # katsayılarla çarpıyor
        for s in students:
            s.compute_weight(
                alpha=self.alpha_disability,
                beta=self.beta_high_ach,
                base=self.base_weight,
                threshold=self.achievement_threshold
            )

        variance = self.calculate_variance(students)
        print(f"\nSystem Fairness (Variance): {variance:.6f}")

        # tekli odalara girenler 
        winners = self.weighted_lottery(students, self.total_single_rooms)
        winner_ids = {w.id for w in winners}

        # tekli yada çift odadakilere göre iki grup
        singles = [s for s in students if s.id in winner_ids]
        doubles = [s for s in students if s.id not in winner_ids]

        # single_rooms.cvs ve double_rooms.cvs'yi çıkartıyor
        self.handler.write_csv(self.single_output, singles)
        self.handler.write_csv(self.double_output, doubles)

        self.print_table("SINGLE ROOMS (40 Winners)", singles)
        self.print_table("DOUBLE ROOMS (Remaining)", doubles)

        # Genel olarak ne oldu:
        print("Summary:")
        print(f"Total Students : {len(students)}")
        print(f"Single Rooms   : {len(singles)}")
        print(f"Double Rooms   : {len(doubles)}")
        print("\nFiles saved:")
        print(f" → {self.single_output}")
        print(f" → {self.double_output}")

      
