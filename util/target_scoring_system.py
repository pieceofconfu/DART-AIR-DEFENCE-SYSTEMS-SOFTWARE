from util.calculation_size_distance import  CalculationSizeDistance

class TargetScoringSystem:
    #
    def __init__(self):
        
        self.size_ranges = {
            'small': (0, 50),
            'medium': (51, 150),
            'large': (151, 1000)
        }

        self.size_scores = {
            'small': 30,
            'medium': 20,
            'large': 10
        }

        self.max_distance = 500  # Maksimum mesafe (örnek)
        self.distance_weight = 0.5  # Mesafe etkisi yüzdesi (0-1 arasında)

    def determine_size_category(self, size):
        """Boyuta göre kategori belirler"""
        for category, (min_size, max_size) in self.size_ranges.items():
            if min_size <= size <= max_size:
                return category
        return 'large'

    def score_distance(self, distance):

        """Mesafeye göre puan hesaplar — daha yakın hedef daha yüksek puan alır"""
        normalized = max(0, min(1, 1 - ( distance/ self.max_distance)))  # 0–1 arası
        return normalized * 30  # Maksimum 30 puanlık mesafe katkısı (örnek)

    def calculate_total_score(self, size, distance):
        if size is None or distance is None:
            raise ValueError("Size veya distance None olamaz.")

        category = self.determine_size_category(size)
        size_score = self.size_scores[category]
        distance_score = self.score_distance(distance) * self.distance_weight
        self.total_score = size_score + distance_score
        return self.total_score

