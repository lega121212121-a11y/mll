import os, hashlib
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window

Window.clearcolor = (0.06, 0.09, 0.16, 1)

LOCAL_VIRUS_DB = {
    "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f": "EICAR-Test-File (Тестовый вирус)",
    "131f95c51cc819465fa1797f6ccacf9d494aaaff46fa3eac73ae63ffbdfd8267": "EICAR-Test-File-Alternative"
}

class MelodiesAndroidApp(App):
    def build(self):
        self.title = "Melodies Antivirus"
        layout = BoxLayout(orientation="vertical", padding=30, spacing=20)
        layout.add_widget(Label(text="[b]Melodies Antivirus[/b]\nMobile Security", markup=True, font_size="24sp", size_hint=(1, 0.25), halign="center"))
        self.status_label = Label(text="Нажмите кнопку ниже, чтобы\nпроверить папку Загрузки (Download)", font_size="16sp", size_hint=(1, 0.45), halign="center")
        layout.add_widget(self.status_label)
        scan_btn = Button(text="ПРОВЕРИТЬ ЗАГРУЗКИ", font_size="18sp", bold=True, background_color=(0.15, 0.39, 0.92, 1), size_hint=(1, 0.18))
        scan_btn.bind(on_press=self.scan_downloads)
        layout.add_widget(scan_btn)
        return layout

    def get_sha256(self, path):
        sha = hashlib.sha256()
        try:
            with open(path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha.update(chunk)
            return sha.hexdigest().lower()
        except Exception:
            return None

    def show_virus_popup(self, filename, virus_name):
        box = BoxLayout(orientation="vertical", padding=15, spacing=10)
        box.add_widget(Label(text=f"ОБНАРУЖЕН ВИРУС!\n\nФайл: {filename}\nУгроза: {virus_name}", halign="center"))
        btn = Button(text="ОК", size_hint=(1, 0.3))
        box.add_widget(btn)
        popup = Popup(title="Угроза безопасности!", content=box, size_hint=(0.85, 0.45))
        btn.bind(on_press=popup.dismiss)
        popup.open()

    def scan_downloads(self, instance):
        download_path = "/storage/emulated/0/Download"
        if not os.path.exists(download_path):
            download_path = os.path.expanduser("~/Загрузки")
        scanned, threats = 0, 0
        for root, _, files in os.walk(download_path):
            for f in files:
                scanned += 1
                h = self.get_sha256(os.path.join(root, f))
                if h in LOCAL_VIRUS_DB:
                    threats += 1
                    self.show_virus_popup(f, LOCAL_VIRUS_DB[h])
        self.status_label.text = f"Проверка завершена!\nПроверено файлов: {scanned}\nНайдено угроз: {threats}"

if __name__ == "__main__":
    MelodiesAndroidApp().run()
