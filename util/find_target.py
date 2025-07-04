class FindTarget:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self.status = False

    def turn_on(self):
        self.status = True

    def turn_off(self):
        self.status = False

    def get_status(self):
        return self.status