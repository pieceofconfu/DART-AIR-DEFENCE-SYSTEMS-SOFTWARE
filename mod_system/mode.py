from .singleton import SingletonMeta
from mod_system.mode_types import ModeTypes

class Mode(metaclass=SingletonMeta):

    def __init__(self):
        self.current_mode = ModeTypes.MANUAL
        print()

    def set_mode(self, mode: str):
        if mode == ModeTypes.MANUAL:
            self.current_mode = ModeTypes.MANUAL
        elif mode == ModeTypes.AUTONOMOUS:
            self.current_mode = ModeTypes.AUTONOMOUS
        else:
            raise ValueError("Geçersiz mod! Manuel veya Otonom seçilmeli.")
    
    def get_mode_status(self):
        return self.current_mode
