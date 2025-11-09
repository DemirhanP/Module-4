import random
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
        #konsola printliyor
        print(f"\n◢◤◢◤◢◤◢◤ {title} ◢◤◢◤◢◤◢◤")
        print(f"{'ID':<6} | {'Name':<22} | {'GPA':<5} | {'Special Needs':<3} | {'Weight':<6}")
        print("-" * 55)
        for s in students:
            print(f"{s.id:<6} | {s.name:<22} | {s.score:<5} | {s.disabled:^3} | {s.weight:^6}")
        print("-" * 55)
        print(f"Total: {len(students)} students\n")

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
