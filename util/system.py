from util.camera import Camera
from util.find_target import FindTarget

class System:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self.status = False

    def turn_on(self):
        self.status = True
        print("System is now ON")

    def turn_off(self):
        self.status = False
        print("System is now OFF")

        find_target = FindTarget()

        if(find_target.get_status() == True):
            find_target.turn_off()

    def get_status(self):
        return self.status
    
    # hareket kabilyetleri sınırlandırmaları. (hareket classı)
    # atış
    # kalman
    # nesne tespit takip
    # hedefe kitli kal

    # 2.4.4.5. Hedef İmha Gösteriminde Beklenenler
    # Takımların hedef imha görev gösteriminde nişan hattında yer alan en az bir balonu
    # manuel yönlendirmeyle nişan alma ve ateşleme ile imha ettiklerini göstermeleri
    # beklenmektedir. (bunun içib default stage gibi bir class yazılıp her şeyi manuel yapabiliriz.)

    # 2.4.4.6. Atışa Yasak Alan Yeteneği Gösterimi
    # Takımlar kullanıcı arayüzlerinden atışa yasak alan tanımlarlar. Bu tanımlama sektörel
    # olarak kullanıcı arayüzü üzerinden ayarlanabilir şekilde yapılacaktır. Örnek olarak
    # yanca 0°- 90° açıları arasında tanımlama yapıldığında 0°- 90° arasına ateş
    # edilemeyecek, 90°- 360° arasına ateş edilebilecektir. Gösterim videosunda bu alan
    # içerisinde tetiğe basılsa bile sistemin atış yapmadığı, manuel yönlenme ile bu alanın
    # dışına çıkıldığında ateş edebildiği gösterilmelidir. 