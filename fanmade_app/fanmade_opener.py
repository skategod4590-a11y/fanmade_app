import webbrowser
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class FanmadeApp(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"

        btn_youtube = Button(text="Open YouTube")
        btn_youtube.bind(on_release=self.open_youtube)
        self.add_widget(btn_youtube)

        btn_files = Button(text="Open Fanmade Files")
        btn_files.bind(on_release=self.open_files)
        self.add_widget(btn_files)

    def open_youtube(self, instance):
        webbrowser.open("https://www.youtube.com")

    def open_files(self, instance):
        folder = "/storage/emulated/0/Download"
        webbrowser.open(folder)

class FanmadeYouTubeApp(App):
    def build(self):
        return FanmadeApp()

if __name__ == "__main__":
    FanmadeYouTubeApp().run()
