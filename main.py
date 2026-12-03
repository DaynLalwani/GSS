#Hi mr reviewer :)
from kivy.app import App

from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.uix.image import AsyncImage
from kivy.uix.label import Label
from kivy.metrics import dp

import Apis

cached_movies_rec = Apis.get_home_screen_movie_reccomendations(Data_json_path="Data.json")
cached_movies_logos = {}

cached_tvee_rec = Apis.get_home_screen_tv_reccomendations(Data_json_path="Data.json")


banner_idx = 0

class MainWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self.update_banner)
        Clock.schedule_interval(self.update_banner,10)
        Clock.schedule_once(self.set_Movie_discover)
        Clock.schedule_once(self.set_tv_discover)

    def update_banner(self,dt):
        global banner_idx
        self.ids.bannerImg.source = "https://image.tmdb.org/t/p/w1280"+cached_movies_rec[banner_idx]['backdrop_path']
        self.ids.banner_title.source = "https://image.tmdb.org/t/p/w500"+Apis.get_logo_from_tmdb_id(cached_movies_rec[banner_idx]['id'],Data_json_path="Data.json")
        banner_idx = banner_idx + 1 if banner_idx < len(cached_movies_rec)-1 else 0

    def set_Movie_discover(self,dt):
        for i in cached_movies_rec:
            title = i["title"]
            thumbnail = i["poster_path"]
            dis_card = BoxLayout(
                orientation ='vertical',
                size_hint_x = None,
                width=dp(140),
                size_hint_y=None,
                height=dp(200)
            )
            poster_img = AsyncImage(
                source = "https://image.tmdb.org/t/p/w342"+thumbnail,
                size_hint_y = 0.8,
                fit_mode = 'cover'
            )
            title_lbl = Label(
                text = title,
                size_hint_y = 0.2,
                font_size = '18sp',
                halign = 'center',
                valign = 'middle'
            )
            title_lbl.bind(size=title_lbl.setter('text_size'))
            dis_card.add_widget(poster_img)
            dis_card.add_widget(title_lbl)
            self.ids.Movies_discover.add_widget(dis_card)
    def set_tv_discover(self,dt):
        for i in cached_tvee_rec:
            title = i["name"]
            thumbnail = i["poster_path"]
            card = BoxLayout(
                orientation = "vertical",
                size_hint_x = None,
                width = dp(140),
                size_hint_y = None,
                height= dp(200)
            )
            poster_img = AsyncImage(
                source = "https://image.tmdb.org/t/p/w342"+thumbnail,
                size_hint_y = 0.8,
                fit_mode = 'cover'
            )
            title_lbl = Label(
                text = title,
                size_hint_y = 0.2,
                font_size = "18sp",
                halign = "center",
                valign = "middle"
            )
            title_lbl.bind(size = title_lbl.setter('text_size'))
            card.add_widget(poster_img)
            card.add_widget(title_lbl)
            self.ids.tv_discover.add_widget(card)
        

class MainApp(App):
    def build(self):
        return MainWidget()

if __name__ == '__main__':
    MainApp().run()