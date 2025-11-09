from lottery import LotterySystem
from student_data_handler import StudentDataHandler
#bir kişinin bir miktar çekilişten %100 kaç girdiğini gösteren kod
class Percentage:
    

    def __init__(self, runs):
        self.runs = max(1, runs)  # en az bir kere çalıştırma zorunluluğıu
        self.handler = StudentDataHandler()

    
    def run_test(self, student_id):
    
     """Runs the lottery simulation multiple times for a specific student ID."""

     count = 0  # kaç kere kazandığını sayar

     for _ in range(self.runs):
        # her denemede yeni bir sistem kur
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

        # öğrencileri oku
        students = self.handler.read_students(system.input_file)

        # 🎯 artık ID'ye göre arıyoruz
        target = next((s for s in students if s.id.strip().lower() == student_id.strip().lower()), None)
        if not target:
            print(f"\n! Student with ID '{student_id}' not found.\n")
            return

        # katsayıları uygula
        for s in students:
            s.compute_weight(
                alpha=system.alpha_disability,
                beta=system.beta_high_ach,
                base=system.base_weight,
                threshold=system.achievement_threshold
            )

        # çekilişi yap
        winners = system.weighted_lottery(students, system.total_single_rooms)
        winner_ids = {w.id for w in winners}

        # eğer hedef öğrenci kazandıysa sayacı artır
        if target.id in winner_ids:
            count += 1

     # olasılığı hesapla
     percentage = (count / self.runs) * 100
     print(f"\n--> {target.id} - {target.name} won a single room {count}/{self.runs} times ({percentage:.1f}%)\n")
