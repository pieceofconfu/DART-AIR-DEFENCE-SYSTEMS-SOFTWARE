from stages.base_stage import BaseStage
from PyQt5.QtGui import QImage, QPixmap
from util.find_target import FindTarget
from util.camera import Camera
from util.fire import IFire

class Stage0(BaseStage, IFire):

    def update_ui(self, ui_class):
        print("base stage 0 running..")
        
        ui_class.sought_group_box.hide()
        ui_class.find_target_group_box.hide()
        ui_class.fire_button.setText("İmha Et")
        ui_class.define_the_boundaries_group_box.show()


    def target_detection(self, frame):
        
        self.main_controller.set_target_detection(self.target_detector)
        
        balloons = self.target_detector.detect_target(frame) 

        for balloon in balloons:
            if balloon.locked_id is not None:
                self.add_to_target_list(balloon)
                print(str(len(self.target_baloon_list)))

        if len(self.target_baloon_list) > 0:
            self.fire_algorithm()
     
    def fire(self):
        print("Stage0 fire calisti.")
# ui
# kilit (system classı)
# konsol girdisi
# atış
# kalman
