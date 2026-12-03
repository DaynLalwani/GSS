#Hi mr reviewer :)
from kivy.app import App

from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
import Apis

cached_movies_rec = Apis.get_home_screen_movie_reccomendations(Data_json_path="Data.json")
cached_movies_logos = {}

banner_idx = 0

class MainWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self.update_banner)
        Clock.schedule_interval(self.update_banner,10)

    def update_banner(self,dt):
        global banner_idx
        self.ids.bannerImg.source = "https://image.tmdb.org/t/p/w1280"+cached_movies_rec[banner_idx]['backdrop_path']
        self.ids.banner_title.source = "https://image.tmdb.org/t/p/w1280"+Apis.get_logo_from_tmdb_id(cached_movies_rec[banner_idx]['id'],Data_json_path="Data.json")
        banner_idx = banner_idx + 1 if banner_idx < len(cached_movies_rec) else 0
        

class MainApp(App):
    def build(self):
        return MainWidget()

if __name__ == '__main__':
    MainApp().run()