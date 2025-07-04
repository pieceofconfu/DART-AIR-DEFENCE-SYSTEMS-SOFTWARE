class Logger:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(Logger, cls).__new__(cls)
        return cls._instance
    
    def __init__(self, log_box = None):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self.log_box = log_box

    def add_log(self, text):
        if(self.log_box is not None):
            self.log_box.append(text)