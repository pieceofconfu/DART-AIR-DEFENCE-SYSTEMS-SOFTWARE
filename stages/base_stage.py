from abc import ABC, abstractmethod
import cv2
from image_processing.main_controller import MainController
from image_processing.target_detection import TargetDetection
from util.logger import Logger
from PyQt5.QtCore import pyqtSignal, QObject
from util.find_target import FindTarget
from util.comm_class import Publisher
from PyQt5 import QtWidgets
import rospy

class BaseStage(ABC):
    log_signal = pyqtSignal(str) 

    def __init__(self):
        self.cv2 = cv2 
        self.main_controller = MainController()
        self.target_detector = TargetDetection()
        self.target_baloon_list = []
        self.temp_target_baloon_list = []
        self.find_target = FindTarget()
        self.publisher = Publisher()

    @abstractmethod
    def update_ui(self, ui_class):
        print("base stage running..")

    @abstractmethod
    def target_detection(self, video_frame_label):
        pass

    def balloon_sorting_algorithm(self, balloon_list):
        self.target_baloon_list.sort(key=lambda balloon: balloon.score(), reverse=True)

    def add_to_target_list(self, new_balloon):
        self.temp_target_baloon_list.append(new_balloon)
        for balloon in self.target_baloon_list:
            if balloon.locked_id == new_balloon.locked_id:
                #balloon = new_balloon
                self.target_baloon_list.remove(balloon)
                self.target_baloon_list.append(new_balloon)
                return
        self.target_baloon_list.append(new_balloon)

    def fire_algorithm(self):

        self.balloon_sorting_algorithm(self.target_baloon_list)
        
    @abstractmethod
    def fire(self):
        print("base stage fire method")

    def move_publish(self):
        self.publisher.send_data_pos(self.target_baloon_list[0])
        # if len(self.target_baloon_list) > 1:
        #     self.publisher.send_data_pos(self.target_baloon_list[1])
        
 