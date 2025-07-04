from util.calculation_size_distance import CalculationSizeDistance
from util.target_scoring_system import TargetScoringSystem

calculation_size_distance = CalculationSizeDistance()
target_scoring_system = TargetScoringSystem()

class Balloon:
    def __init__(self, locked_id, future_x, future_y, pred_x, pred_y, detected_label, detected_frame, x1, x2, y1, y2):
        # Sınıfın özellikleri
        self.future_x = future_x
        self.future_y = future_y
        self.pred_x = pred_x
        self.pred_y = pred_y
        self.detected_label = detected_label
        self.detected_frame = detected_frame
        self.locked_id = locked_id
        self.x1 = x1
        self.x2 = x2
        self.y1 = y1
        self.y2 = y2

    def __repr__(self):
        # Nesnenin metin temsili
        return f"PredictionPacket(locked_id={self.locked_id}, future_x={self.future_x}, future_y={self.future_y}, " \
               f"pred_x={self.pred_x}, pred_y={self.pred_y}, " \
               f"detected_label={self.detected_label}, detected_frame={self.detected_frame})"

    def update_coordinates(self, future_x=None, future_y=None, pred_x=None, pred_y=None):
        """Koordinatları güncelleyen metot."""
        if future_x is not None:
            self.future_x = future_x
        if future_y is not None:
            self.future_y = future_y
        if pred_x is not None:
            self.pred_x = pred_x
        if pred_y is not None:
            self.pred_y = pred_y

    def update_detection_info(self, detected_label=None, detected_frame=None):
        """Tespit edilen etiket ve frame bilgilerini güncelleyen metot."""
        if detected_label is not None:
            self.detected_label = detected_label
        if detected_frame is not None:
            self.detected_frame = detected_frame

    def __str__(self):
        return f"{self.locked_id} balloon"
    
    def score(self):

        distance = calculation_size_distance.calculate_distance_from_box_future(self.future_x, self.future_y)
        size = calculation_size_distance.calculate_size_from_box_future(self.future_x, self.future_y)
        
        if size is not None and distance is not None:
            total_score = target_scoring_system.calculate_total_score(size, distance)
        else:
            total_score = 0

        return total_score