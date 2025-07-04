from PyQt5 import QtCore, QtGui, QtWidgets, uic
from util.camera import Camera
from util.system import System
from util.find_target import FindTarget
from mod_system.mode import Mode
from mod_system.mode_types import ModeTypes
from stages.stage_factory import StageFactory
from PyQt5.QtGui import QImage, QPixmap
import threading
from view.select_stage import SelectStage
from PyQt5.QtCore import QTimer
from util.logger import Logger
import cv2

class FireControl(QtWidgets.QMainWindow):
    def __init__(self):
        super(FireControl, self).__init__()
        uic.loadUi('ui/fire_control.ui', self)
        self.setWindowFlags(QtCore.Qt.WindowMinimizeButtonHint | QtCore.Qt.WindowCloseButtonHint)
        self.showMaximized()

        self.log_box = None


        self.init_view()
        
        # operations
        self.camera = None
        self.mode = Mode()
        self.find_target = FindTarget()
        self.system = System()

        self.stage_name = "stage0"
        self.create_stage_object("stage0")

    def create_stage_object(self, stage_name):
        # create stage object
        self.stage_name = stage_name
        self.stage = StageFactory.create_stage(stage_name)
        print(str(self.stage) + " seçildi..")
        self.stage.update_ui(self)        

    def show_popup(self):
        dialog = SelectStage()
        dialog.stringSent.connect(self.get_string_from_select_stage_view)
        self.window = dialog
        dialog.show()

    def change_color_the_button(self, button, status):
        if(status == False):
            button.setStyleSheet("background-color: gray;")
        else:
            button.setStyleSheet("background-color: #ff5733;")

    def get_string_from_select_stage_view(self, text):
        self.window = self
        print(f"selected stage: {text}")
        self.mode.set_mode(ModeTypes.AUTONOMOUS)
        
        if(self.mode.get_mode_status() == ModeTypes.AUTONOMOUS):
            self.create_stage_object(text)
            self.logger.add_log("Mod: " + self.mode.get_mode_status() + " (" + text + ") olarak ayarlandı.")
            

    def autonomous_button_clicked(self):
        self.show_popup()
    
    def manuel_button_clicked(self):
        self.mode.set_mode(ModeTypes.MANUAL)
        if(self.mode.get_mode_status() == ModeTypes.MANUAL):
            self.logger.add_log("Mod: " + self.mode.get_mode_status() + " olarak ayarlandı.")
            self.create_stage_object("stage0")

    def find_target_button_clicked(self):
        if(self.find_target.get_status() == False):
            self.logger.add_log("Hedef bulunuyor")
            self.find_target.turn_on()
            
        else:
            self.find_target.turn_off()
            self.logger.add_log("Hedef bulunma iptal")
        
    def fire_button_clicked(self):
        if(self.system.get_status() == False):
            self.logger.add_log("Öncelikle sistemi başlatmalısınız.")
        else:
            self.stage.fire()

    # sistem açma işlevi
    def system_off_button_clicked(self):
        self.system.turn_on()
        
        if self.camera is None:
            self.camera = Camera()

        self.camera_timer.start(10)
        
        self.logger.add_log("Sistem başlatılıyor..")

    # sistem kapama işlevi
    def system_on_button_clicked(self):
        self.camera_timer.stop()
        self.system.turn_off()
        
        pixmap = QPixmap('media/dart_logo.png')
        self.video_frame_label.setPixmap(pixmap)
        
        self.logger.add_log("Sistem kapatılıyor..")
        
    def closeEvent(self, event):
        #from select_stage import SelectStage
        self.system.turn_off()
        self.close()
        #self.window = SelectStage()
        #self.window.show()
        event.accept()

    def update_frame(self):

        try:

            if self.system.get_status() == True:
                frame = self.camera.get_frame()
                if frame is None:
                    return

                label_width = self.video_frame_label.width()
                label_height = self.video_frame_label.height()

                frame = cv2.flip(frame, 1)
                frame_resized = cv2.resize(frame, (label_width, label_height))

                # algoritmanın çağırılması gereken yer bu satır
                self.stage.target_detection(frame_resized)

                frame_resized = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
                h, w, ch = frame_resized.shape
                bytes_per_line = ch * w
                q_img = QImage(frame_resized.data, w, h, bytes_per_line, QImage.Format_RGB888)

                # Pixmap'ı güncelle
                self.video_frame_label.setPixmap(QPixmap.fromImage(q_img))                

        except Exception as e:
            print(e)
            self.system.turn_off()
            pixmap = QPixmap('media/dart_logo.png')
            self.video_frame_label.setPixmap(pixmap)

            print("\nHATA: \n" + str(e))
            self.logger.add_log("Hata: " + str(e))
            self.logger.add_log("Sistem kapatılıyor...")

       
    def init_view(self):

        # image view
        self.target_sought_image = self.findChild(QtWidgets.QLabel, 'target_sought_image')
        self.video_frame_label = self.findChild(QtWidgets.QLabel, 'video_frame_label')
        
        # buttons
        self.find_target_on_off_button = self.findChild(QtWidgets.QCheckBox, 'find_target_on_off_button')
        self.fire_button = self.findChild(QtWidgets.QPushButton, 'fire_button')
        self.log_box = self.findChild(QtWidgets.QTextEdit, 'log_box')
        self.system_off_button = self.findChild(QtWidgets.QPushButton, 'system_off_button')
        self.system_on_button = self.findChild(QtWidgets.QPushButton, 'system_on_button')
        self.manuel_button = self.findChild(QtWidgets.QPushButton, 'manuel_button')
        self.autonomous_button = self.findChild(QtWidgets.QPushButton, 'autonomous_button')

        # group boxes
        self.system_control_group_box = self.findChild(QtWidgets.QGroupBox, 'system_control_group_box')
        self.find_target_group_box = self.findChild(QtWidgets.QGroupBox, 'find_target_group_box')
        self.define_the_boundaries_group_box = self.findChild(QtWidgets.QGroupBox, 'define_the_boundaries_group_box')
        self.sought_group_box = self.findChild(QtWidgets.QGroupBox, 'sought_group_box')

        # listeners
        self.fire_button.clicked.connect(self.fire_button_clicked)
        self.system_off_button.clicked.connect(self.system_off_button_clicked)
        self.system_on_button.clicked.connect(self.system_on_button_clicked)
        self.find_target_on_off_button.stateChanged.connect(self.find_target_button_clicked)

        self.manuel_button.clicked.connect(self.manuel_button_clicked)
        self.autonomous_button.clicked.connect(self.autonomous_button_clicked)

        self.logger = Logger(log_box=self.log_box)

        # hide
        self.logger.add_log("Manuel mod varsayılan olarak başlatıldı..")
        self.find_target_group_box.hide()
        self.sought_group_box.hide()
        self.define_the_boundaries_group_box.hide()

        pixmap = QPixmap('media/dart_logo.png')
        self.video_frame_label.setPixmap(pixmap)

        self.button_status_timer = QTimer(self)
        self.button_status_timer.timeout.connect(self.update_button_status)
        self.button_status_timer.start(500)

        self.camera_timer = QTimer()
        self.camera_timer.timeout.connect(self.update_frame)

    def update_button_status(self):
        
        self.find_target_on_off_button.blockSignals(True)
        self.find_target_on_off_button.setChecked(self.find_target.get_status())
        self.find_target_on_off_button.blockSignals(False)

        if(self.system.get_status()):
            self.system_off_button.setVisible(False)
            self.system_on_button.setVisible(True)
            self.autonomous_button.setEnabled(False)
            self.manuel_button.setEnabled(False)
            self.change_color_the_button(self.manuel_button, False)
            self.change_color_the_button(self.autonomous_button, False)
            return
        else:
            self.system_off_button.setVisible(True)
            self.system_on_button.setVisible(False)

        if(self.mode.current_mode == ModeTypes.AUTONOMOUS):
            self.manuel_button.setEnabled(True)
            self.autonomous_button.setEnabled(False)
            self.change_color_the_button(self.manuel_button, True)
            self.change_color_the_button(self.autonomous_button, False)
        else:
            self.manuel_button.setEnabled(False)
            self.autonomous_button.setEnabled(True)
            self.change_color_the_button(self.manuel_button, False)
            self.change_color_the_button(self.autonomous_button, True)

        
                

       
