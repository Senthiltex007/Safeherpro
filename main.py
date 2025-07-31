from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class LanguageScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=20, padding=50)
        layout.add_widget(Label(text='Choose Language / மொழியைத் தேர்ந்தெடுக்கவும்', font_size='20sp'))

        btn_en = Button(text='English', on_press=self.go_to_home)
        btn_ta = Button(text='தமிழ்', on_press=self.go_to_home)
        layout.add_widget(btn_en)
        layout.add_widget(btn_ta)
        self.add_widget(layout)

    def go_to_home(self, instance):
        self.manager.current = 'home'

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=20, padding=50)
        layout.add_widget(Label(text='Welcome to Safe Her Pro App', font_size='20sp'))
        layout.add_widget(Button(text='Emergency Help'))
        layout.add_widget(Button(text='Theft Protection'))
        layout.add_widget(Button(text='Chat Hot – Ask Question'))
        self.add_widget(layout)

class SafeHerProApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LanguageScreen(name='lang'))
        sm.add_widget(HomeScreen(name='home'))
        return sm

SafeHerProApp().run()

