#Hi mr reviewer :)
from kivy.app import App

from kivy.uix.widget import Widget

class MainWidget(Widget):
    pass

class MainApp(App):
    def build(self):
        return MainWidget()

if __name__ == '__main__':
    MainApp().run()