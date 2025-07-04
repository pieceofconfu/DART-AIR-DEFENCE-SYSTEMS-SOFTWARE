from ultralytics import YOLO
import cv2
from util.sort import Sort
import time
import numpy as np
from util.kalman_filter import KalmanFilter
from model.balloon import Balloon
"""
class TargetDetection:
    #def __init__(self, model_path="yolo_models/best8.pt", cap = None):
    def __init__(self, model_path="yolov8n.pt", cap = None):
        YOLOv8 modelini yükler ve hedef tespit işlemini başlatır.
        self.model = YOLO(model_path)
        self.tracker = Sort()  # SORT Takip Algoritması
        self.kalman = KalmanFilter()  # Kalman Filtresi

        # Hedef takibi için değişkenler
        self.locked_target = None
        self.locked_id = None  # Takip edilen nesnenin ID'si
        self.last_seen_time = None  # Hedefin en son ne zaman görüldüğünü takip et
        self.lock_duration = 2.5  # 2.5 saniye hedef kaybolursa yeni hedef ara

        # Yeni eklenen değişkenler
        self.detected_label = None  # Tespit edilen cismin etiketi
        self.detected_frame = None  # Anlık ekran görüntüsü
        # Kalman filtresi tahmin noktalarını saklamak için liste
        self.prediction_history = []

    def detect_target(self, frame):
        Kamera görüntüsünden hedef tespit eder
        results = self.model(frame)
        detected_objects = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                confidence = box.conf[0].tolist()
                label = self.model.names[int(box.cls[0].tolist())]  # Tespit edilen cismin etiketi
                
                # Yeni değişkenlere atama
                self.detected_label = label
                self.detected_frame = frame.copy()

                # SORT için uygun format: [x1, y1, x2, y2, confidence]
                detected_objects.append([x1, y1, x2, y2, confidence])

        # Takip algoritmasını güncelle
        if len(detected_objects) > 0:
            tracked_objects = self.tracker.update(np.array(detected_objects))
        else:
            tracked_objects = self.tracker.update(np.empty((0, 5)))  # 5 sütunlu boş array

        # Eğer kilitli hedef yoksa, ilk nesneye kilitlen
        if self.locked_target is None and len(tracked_objects) > 0:
            self.locked_target = tracked_objects[0]
            self.locked_id = self.locked_target[4]  # track_id
            self.last_seen_time = time.time()
            print(f"🔒 Hedefe kilitlendi: ID {self.locked_id}")

        # Hedef hala ekranda mı?
        found = False
        measurement = None
        for obj in tracked_objects:
            if self.locked_id is not None and obj[4] == self.locked_id:
                self.locked_target = obj
                self.last_seen_time = time.time()
                # Nesnenin merkez noktasını hesapla
                center_x = (obj[0] + obj[2]) / 2
                center_y = (obj[1] + obj[3]) / 2
                measurement = np.array([[center_x], [center_y]])
                
                found = True
                break

        # Hedef kaybolursa 2.5 saniye bekle
        if not found and self.locked_target is not None:
            elapsed_time = time.time() - self.last_seen_time
            if elapsed_time > self.lock_duration:
                print("❌ Hedef kayboldu, yeni hedef aranıyor...")
                self.locked_target = None
                self.locked_id = None

        # Kalman filtresini güncelle
        if measurement is not None:
            estimated_position = self.kalman.update(measurement)
        else:
            estimated_position = self.kalman.update(np.array([[0], [0]]))

        # Gelecekteki konumu tahmin et
        future_position = self.kalman.predict_future()
        
        if estimated_position is not None:
            # Mevcut tahmini çiz
            pred_x, pred_y = int(estimated_position[0, 0]), int(estimated_position[1, 0])
            cv2.circle(frame, (pred_x, pred_y), 5, (0, 0, 255), -1)  # Kırmızı nokta

            # Gelecek tahmini çiz
            future_x, future_y = int(future_position[0, 0]), int(future_position[1, 0])
            cv2.circle(frame, (future_x, future_y), 5, (255, 0, 0), -1)  # Mavi nokta
            
            # Pozisyonları yazdır
            print(f"📍 Kalman Tahmini: x={pred_x:.2f}, y={pred_y:.2f}")
            print(f"🔮 Gelecek Tahmini: x={future_x:.2f}, y={future_y:.2f}")
        balloon = Balloon(self.locked_id,future_x,future_y,pred_x,pred_y, self.detected_label,self.detected_frame)
        print("-------------------------------------------------------")
        return balloon
"""

class TargetDetection:
    def __init__(self, model_path="best_angajman.pt", cap=None):
        """YOLOv8 modelini yükler ve hedef tespit işlemini başlatır."""
        self.model = YOLO(model_path)
        self.tracker = Sort()
        self.kalman_filters = {}  # Her nesne ID'si için Kalman filtresi
        self.detected_label = None

    def detect_target(self, frame):
        """Kamera görüntüsünden tüm hedefleri tespit eder ve takibe alır."""
        results = self.model(frame)
        detected_objects = []

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                confidence = box.conf[0].tolist()
                # label = self.model.names[int(box.cls[0].tolist())]
                detected_objects.append([x1, y1, x2, y2, confidence])

        if len(detected_objects) > 0:
            tracked_objects = self.tracker.update(np.array(detected_objects))
        else:
            tracked_objects = self.tracker.update(np.empty((0, 5)))

        balloons = []
        for obj in tracked_objects:
            x1, y1, x2, y2, track_id = obj
            track_id = int(track_id)

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2
            measurement = np.array([[center_x], [center_y]])

            # Eğer bu ID için daha önce bir Kalman filtresi oluşturulmamışsa oluştur
            if track_id not in self.kalman_filters:
                self.kalman_filters[track_id] = KalmanFilter()

            kalman = self.kalman_filters[track_id]

            # Kalman filtresini güncelle ve geleceği tahmin et
            estimated_position = kalman.update(measurement)
            future_position = kalman.predict_future()

            pred_x, pred_y = int(estimated_position[0, 0]), int(estimated_position[1, 0])
            future_x, future_y = int(future_position[0, 0]), int(future_position[1, 0])

            # Görselleştirme (isteğe bağlı)
            cv2.circle(frame, (pred_x, pred_y), 5, (0, 0, 255), -1)
            cv2.circle(frame, (future_x, future_y), 5, (255, 0, 0), -1)

            print(f"🟢 ID {track_id} | Kalman: x={pred_x:.2f}, y={pred_y:.2f} | Gelecek: x={future_x:.2f}, y={future_y:.2f}")

            # Balloon nesnesi oluştur
            label = self.model.names[int(result.boxes.cls[0].tolist())]
            self.detected_label = label
            balloon = Balloon(track_id, future_x, future_y, pred_x, pred_y, label, frame.copy(), x1, x2, y1, y2)
            balloons.append(balloon)

        return balloons
