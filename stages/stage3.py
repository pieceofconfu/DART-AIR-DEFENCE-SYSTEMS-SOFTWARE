from stages.base_stage import BaseStage
from stages.restricted_area import IRestrictedArea
from image_processing.target_detection import TargetDetection
import time
import threading
from PyQt5.QtWidgets import QApplication, QMessageBox
import sys
from util.find_target import FindTarget
from util.camera import Camera
from PyQt5.QtGui import QImage, QPixmap
from util.fire import IFire
from util.comm_class import Publisher
from stages.stage2 import Stage2
from PyQt5.QtCore import QTimer
import statistics

class Stage3(BaseStage, IRestrictedArea, IFire):

    def __init__(self):
        super().__init__()
        self.balloon_list = []
        self.rotation_list = []
        self.count_down_timer_thread = None
        # self.time_count = 5
        self.start_thread = True
        self.continue_detection = True
        self.target_detector = TargetDetection()
        self.find_target = FindTarget()
        self.camera = Camera()
        self.publisher = Publisher()
        self.stage_two = Stage2()
        self.mod_balloon = None
        self.mod_rotation = None
        self.message_shown = False

    def update_ui(self, ui_class):
        print("base stage 3 running..")
        ui_class.define_the_boundaries_group_box.hide()
        ui_class.fire_button.setText("ANGAJMAN ONAYLA")
        ui_class.sought_group_box.show()
        ui_class.find_target_group_box.show()

    def target_detection(self, frame):
        if self.find_target.get_status():
            self.temp_target_baloon_list.clear()
            self.main_controller.set_target_detection(self.target_detector)
            balloons = self.target_detector.detect_target(frame)
            for balloon in balloons:
                if balloon.locked_id is not None:
                    self.add_to_target_list(balloon)
                    print(str(len(self.target_baloon_list)))

            new_ids = set(balloon.locked_id for balloon in self.temp_target_baloon_list)
            self.target_baloon_list = [balloon for balloon in self.target_baloon_list if balloon.locked_id in new_ids]
            # self.get_angajman(frame)
            self.get_rotation(frame)

    def get_rotation(self, frame):
        self.balloon = self.target_detector.detect_target(frame)
        self.main_controller.set_target_detection(self.target_detector)
        result = self.target_detector.detected_label

        if result in ("A", "B") and not (None):
            self.rotation_list.append(result)
            if len(self.rotation_list) > 10:
                self.mod_rotation = statistics.mode(self.rotation_list)
                print("YÖN OLARAK LİSTENİN MODU", self.mod_rotation)
                self.rotation_list.clear()
                self.try_show_message()
        elif result not in ("A", "B", None):
            self.balloon_list.append(result)
            if len(self.balloon_list) > 10:
                self.mod_balloon = statistics.mode(self.balloon_list)
                print("BALON OLARAK LİSTENİN MODU", self.mod_balloon)
                self.balloon_list.clear()
                self.try_show_message()
        # self.get_rotation(frame)

    # def get_angajman(self, frame):
    #     result = self.target_detector.detected_label
    #     if result not in ("A", "B", None):
    #         self.balloon_list.append(result)
    #         if len(self.balloon_list) > 10:
    #             self.mod_balloon = statistics.mode(self.balloon_list)
    #             print("BALON OLARAK LİSTENİN MODU", self.mod_balloon)
    #             self.balloon_list.clear()
    #             self.try_show_message()

    def try_show_message(self):
        # Bu fonksiyon, hem mod_balloon hem mod_rotation doluysa sadece bir kez show_message çağırır
        if self.mod_balloon is not None and self.mod_rotation is not None and not self.message_shown:
            self.message_shown = True
            self.show_message()

    # def engagement_balloon(self):
    #     # found = False
    #     # retry_count = 0
    #     # max_retry = 100

    #     # while getattr(self, "mod_balloon", None) is None and retry_count < max_retry:
    #     #     time.sleep(0.1)
    #     #     retry_count += 1

    #     # retry_count = 0

    #     # while not found and retry_count < max_retry:
    #     if len(self.target_baloon_list) > 0:
    #         for balon in self.target_baloon_list:
    #             if self.target_detector.detected_label == self.mod_balloon:
    #                 print("Selam beybisi", balon)
    #                 self.publisher.send_data_pos(balon)
    #                 self.publisher.send_data_shot(1)
    #                 self.publisher.send_data_shot(0)
    #                 # found = True
    #                 break
    #     #     else:
    #     #         time.sleep(0.1)
    #     #     retry_count += 1

    #     # if not found:
    #     #     print("Uygun balon bulunamadı veya süre aşıldı.")
    def engagement_balloon(self): #geçici balon tesp
        print("Balon aranıyor...")
        while True:
            # Eğer mod_balloon yoksa döngüden çık
            if self.mod_balloon is None:
                print("Mod balon yok, arama iptal edildi.")
                break
            
            # Kameradan tespit edilen balonlar arasında mod_balloon'u arıyoruz
            found_baloon = None
            for balon in self.target_baloon_list:
                if self.target_detector.detected_label == self.mod_balloon:
                    found_baloon = balon
                    break
                
            if found_baloon is not None:
                print("Balon bulundu:", found_baloon)
                for _ in range(30):
                    self.publisher.send_data_pos(found_baloon)
                    for _ in range(30):
                        self.publisher.send_data_shot(1)
                for _ in range(30):
                        self.publisher.send_data_shot(0)
                break  
            else:
                time.sleep(0.1)

    threading.Thread(target=engagement_balloon, daemon=True).start()


    def restricted_area(self):
        pass

    def start_firing_process(self):
        self.publisher.send_engagement_direction(self.mod_rotation)

    def delayed_engagement_process(self):
        # print("Angajman kabul edildi, 2 saniye sonra işlem başlatılacak")
        # time.sleep(2)
        self.publisher.send_engagement_direction(self.mod_rotation)
        self.balloon_list.clear()
        self.engagement_balloon()
        self.start_thread = False
        # self.time_count = 5
        self.continue_detection = False
        self.message_shown = False  
        print("İşlem tamamlandı.")

    def show_message(self):
        self.msg_box = QMessageBox()
        self.msg_box.setWindowTitle("ANGAJMAN ONAYI")
        text = f"Angajman Balon: {self.mod_balloon}\nAngajman Yön: {self.mod_rotation}\nDevam etmek istiyor musunuz?"
        self.msg_box.setText(text)
        self.msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)

        def on_response(button):
            if self.msg_box.standardButton(button) == QMessageBox.Yes:
                threading.Thread(target=self.delayed_engagement_process, daemon=True).start()
            else:
                self.start_thread = True
                self.continue_detection = True
                # self.time_count = 5
                self.target_baloon_list.clear()
                self.mod_balloon = None
                self.mod_rotation = None
                self.message_shown = False
                print("Kullanıcı 'No' seçti.")

        self.msg_box.buttonClicked.connect(on_response)
        self.msg_box.open()


    def fire(self):
        print("Stage3 fire calisti.")
        self.show_message()

