from lottery import LotterySystem
from student_data_handler import StudentDataHandler
#bir kişinin bir miktar çekilişten %100 kaç girdiğini gösteren kod
class Percentage:
    

    def __init__(self, runs):
        self.runs = max(1, runs)  # en az bir kere çalıştırma zorunluluğıu
        self.handler = StudentDataHandler()

    def run_test(self, student_name):
        #çekiliş ne kadar isteniyorsa o kadar yapıyor

        count = 0  #ne kadar çok kazandığını sayıyor burada 

        for _ in range(self.runs):
            # çekilişe baştan başlıyor her seferinde
            system = LotterySystem(
                input_file="students.csv",
                single_output="single_rooms.csv",
                double_output="double_rooms.csv",
                total_single_rooms=40,
                achievement_threshold=85,
                alpha_disability=2,
                beta_high_ach=1,
                base_weight=1
            )

            # listeyi geri yüklüyor
            students = self.handler.read_students(system.input_file)

            # şeçtiğimiz kişiyi buluyor
            target = next((s for s in students if s.name.strip().lower() == student_name.strip().lower()), None)
            if not target:
                print(f"\n! Student '{student_name}' not found.\n")
                return

            # katsasyılara bakıyor
            for s in students:
                s.compute_weight(
                    alpha=system.alpha_disability,
                    beta=system.beta_high_ach,
                    base=system.base_weight,
                    threshold=system.achievement_threshold
                )

            # çekişili çalıştır
            winners = system.weighted_lottery(students, system.total_single_rooms)
            winner_ids = {w.id for w in winners}

            if target.id in winner_ids:
                count += 1

        percentage = (count / self.runs) * 100
        print(f"\n🎯 {target.name} won a single room {count}/{self.runs} times ({percentage:.1f}%)\n")
