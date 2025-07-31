from kivy.app import App
from kivy.uix.label import Label

class MyApp(App):
    def build(self):
        return Label(text="வணக்கம்! இது Kivy App.")

MyApp().run()

