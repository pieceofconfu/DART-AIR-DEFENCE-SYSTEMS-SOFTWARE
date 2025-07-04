from stages.base_stage import BaseStage
from PyQt5.QtGui import QImage, QPixmap
from util.find_target import FindTarget
from util.camera import Camera
from util.fire import IFire
from PyQt5.QtCore import QTimer
import rospy
from PyQt5 import QtWidgets
class Stage2(BaseStage, IFire):

    def __init__(self):
        super().__init__()
        self.ui_class = None

    def update_ui(self, ui_class):
        print("base stage 2 running..")

        self.ui_class = ui_class
        ui_class.define_the_boundaries_group_box.hide()
        ui_class.sought_group_box.hide()
        ui_class.find_target_group_box.hide()
        ui_class.fire_button.setText("Otonom imhayı Başlat")

    def target_detection(self, frame):
        
        self.temp_target_baloon_list.clear()

        self.main_controller.set_target_detection(self.target_detector)
        
        balloons = self.target_detector.detect_target(frame) 

        for balloon in balloons:
            if balloon.locked_id is not None:
                self.add_to_target_list(balloon)
                print(str(len(self.target_baloon_list)))

        new_ids = set(balloon.locked_id for balloon in self.temp_target_baloon_list)
        self.target_baloon_list = [balloon for balloon in self.target_baloon_list if balloon.locked_id in new_ids]

        if len(self.target_baloon_list) > 0:
            self.fire_algorithm()
            self.move_publish()
                   
        for b in self.target_baloon_list:
            print(b.score())

    def fire_algorithm(self):
    
        self.shot = 0
        self.publisher.send_data_shot(self.shot)
        # self.balloon_sorting_algorithm()
        for balloon in self.target_baloon_list:
            print("eski liste: ", str(self.target_baloon_list))
            while not self.center_empty(balloon):
                QtWidgets.QApplication.processEvents()
                rospy.loginfo("Balon merkezde! Atış yapılıyor...")
                self.shot = 1
                self.publisher.send_data_shot(self.shot)
                # print("Atış gerçekleştirildi: " + str(self.target_baloon_list[0]))
                break
            if self.center_empty(balloon):  
                self.shot = 0
                self.publisher.send_data_shot(self.shot)
            # rospy.loginfo(f"Atış yapıldı: {balloon}")
            print("yeni liste: ", str(self.target_baloon_list))
    
    def center_empty(self, baloon, frame_width=1920, frame_height=1080, threshold_x=30, threshold_y=30):
    ##
        frame_center_x = frame_width // 2
        frame_center_y = frame_height // 2
        self.frame_center_x = frame_center_x
        self.frame_center_y = frame_center_y

        target_x = int((baloon.x1 + baloon.x2) / 2)
        target_y = int((baloon.y1 + baloon.y2) / 2)

        x_diff = abs(target_x - frame_center_x)
        y_diff = abs(target_y - frame_center_y)
        
        return not (x_diff <= threshold_x and y_diff <= threshold_y)
    
    def fire(self):
        print("Stage2 fire calisti.")

        if self.find_target.get_status():
            self.find_target.turn_off()
        else:
            self.find_target.turn_on()
        
        # tespit etme açık
        if self.find_target.get_status():
            self.ui_class.fire_button.setText("Durdur")
            self.fire_algorithm()
        else:
            self.ui_class.fire_button.setText("Otonom imhayı Başlat")
