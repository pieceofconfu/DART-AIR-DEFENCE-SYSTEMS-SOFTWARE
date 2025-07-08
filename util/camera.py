import cv2

# class Camera:
#     _instance = None

#     def __new__(cls, *args, **kwargs):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls, *args, **kwargs)
#         return cls._instance

#     def __init__(self):
#         if not hasattr(self, 'initialized'):
#             self.initialized = True
#             self.status = False
#             self.cap = cv2.VideoCapture(2)  # Kamera ID 2

#     def get_frame(self):
#         ret, frame = self.cap.read()
#         if ret:
#             frame = cv2.flip(frame, 1)  # Görüntüyü yatay çevir
#             return frame
#         return None

#     def release(self):
#         self.cap.release()
class Camera:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):  # Bu kontrol sadece ilk defa başlatma için yapılır.
            self.initialized = True
            self.status = False
            self.cap = cv2.VideoCapture(0)
            #cv2.flip(1)

    def get_frame(self):
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        self.cap.release()
