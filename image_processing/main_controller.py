
class MainController:
    def __init__(self):
        """Sistemi başlatan ana kontrol sınıfı."""
        self.target_detection = None  # Hedef tespit modülü (sonradan eklenecek)

    def set_target_detection(self, target_detection):
        """Hedef tespit sistemini entegre eder."""
        self.target_detection = target_detection

    def start_mission(self):
        """Görevi başlatır ve hedef tespit sürecini yönetir."""
        print("\n🚀 Görev başlatılıyor...")

        if self.target_detection is None:
            print("❌ Hedef tespit sistemi bağlı değil!")
            return

        target = self.target_detection.detect_target()
        if target:
            print(f"🎯 Hedef bulundu: {target}")
        else:
            print("🔍 Hedef bulunamadı.")