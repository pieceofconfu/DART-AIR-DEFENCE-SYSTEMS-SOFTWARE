from stages.base_stage import BaseStage
from PyQt5.QtGui import QImage, QPixmap
from util.find_target import FindTarget
from util.camera import Camera
from util.fire import IFire
from util.comm_class import Publisher

class Stage1(BaseStage, IFire):
    publisher = Publisher()
    # base = BaseStage()
    def update_ui(self, ui_class):
        print("base stage 1 running..")
        
        ui_class.define_the_boundaries_group_box.hide()
        ui_class.sought_group_box.hide()
        ui_class.find_target_group_box.show()
        ui_class.fire_button.setText("İmha Et")

    def target_detection(self, frame):
        
        if self.find_target.get_status() == True:
            self.main_controller.set_target_detection(self.target_detector)

            balloons = self.target_detector.detect_target(frame) 

            for balloon in balloons:

                if balloon.locked_id is not None:
                    self.add_to_target_list(balloon)
                    print(str(len(self.target_baloon_list)))

            if len(self.target_baloon_list) > 0:
                self.fire_algorithm()
            self.move_publish()

    def fire(self):
        print("Stage1 fire calisti.")
        
        # if self.base.center_empty:
        self.publisher.send_data_shot(1)
        self.publisher.send_data_shot(0)

        
        

