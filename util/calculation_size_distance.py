import math
class  CalculationSizeDistance:
    #
    def __init__(self):
        self.frame_center_x = 960
        self.frame_center_y = 540

    def calculate_size_from_box(self, x1, y1, x2, y2):
        
    # """
    # (x1, y1, x2, y2) koordinatlarından bounding box boyutunu hesaplar.
    # """
        if None in (x1, y1, x2, y2):
            print("Hata: Bounding box koordinatlarında eksik veri var.")
            return None

        width = x2 - x1
        height = y2 - y1
        

        if width <= 0 or height <= 0:
            print(f"Uyarı: Geçersiz box boyutu (width={width}, height={height})")
            return None

        size = width * height
        return size
    
    def calculate_distance_from_box(self, x1, y1, x2, y2):
        if None in (x1, y1, x2, y2):
            raise ValueError("Tüm koordinatlar girilmelidir.")

        target_center_x = (x1 + x2) / 2
        target_center_y = (y1 + y2) / 2

        dx = target_center_x - self.frame_center_x
        dy = target_center_y - self.frame_center_y

        distance = math.sqrt(dx**2 + dy**2)
        return distance
    
    def calculate_distance_from_box_future(self, future_x, future_y):
        if None in (future_x, future_y):
            raise ValueError("Tüm koordinatlar girilmelidir.")

        target_center_x = future_x
        target_center_y = future_y

        dx = target_center_x - self.frame_center_x
        dy = target_center_y - self.frame_center_y

        distance = math.sqrt(dx**2 + dy**2)
        return distance

    def calculate_size_from_box_future(self, future_x, future_y):

        if None in (future_x, future_y):
            print("Hata: Bounding box koordinatlarında eksik veri var.")
            return None

        width = future_x
        height = future_y
        

        if width <= 0 or height <= 0:
            print(f"Uyarı: Geçersiz box boyutu (width={width}, height={height})")
            return None

        size = width * height
        return size