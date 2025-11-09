class Student:
    #öğrenci dosyasını okuyor ve dataya nasıl yazılıcağını gösteriyor

    def __init__(self, stu_id, name, score, special_needs):
        self.id = stu_id
        self.name = name
        self.score = float(score)
        self.special_needs = special_needs.strip().lower()
        self.disabled = 1 if self.special_needs in ("yes", "y", "true", "1") else 0
        self.weight = 0

    def compute_weight(self, alpha=2, beta=1, base=1, threshold=85):
        #katsayıların gerçekten hesaplandığı yer
        D_i = 1 if self.disabled else 0
        H_i = 1 if self.score >= threshold else 0
        self.weight = alpha * D_i + beta * H_i + base
        return self.weight
