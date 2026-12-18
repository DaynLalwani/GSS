#Hi mr reviewer :)
from kivy.app import App

from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.image import AsyncImage
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.uix.screenmanager import ScreenManager,Screen , NoTransition
from kivy.graphics import RoundedRectangle , Color
import Apis

cached_movies_rec = Apis.get_home_screen_movie_reccomendations(Data_json_path="Data.json")
cached_movies_logos = {}

cached_tvee_rec = Apis.get_home_screen_tv_reccomendations(Data_json_path="Data.json")

banner_idx = 0
just_changed_to_search_screen = [False,""]

transition_info_search = [False,""]

Current_Streams = 0

#Custom Clicky Box Layout
class CBoxLayout(ButtonBehavior,BoxLayout):
    pass
    

class MainScreen(Screen):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self.update_banner)
        Clock.schedule_interval(self.update_banner,10)
        Clock.schedule_once(self.set_Movie_discover)
        Clock.schedule_once(self.set_tv_discover)
        self.ids.sbar.bind(on_text_validate=self.enter)
    def update_banner(self,dt):
        global banner_idx
        self.ids.bannerImg.source = "https://image.tmdb.org/t/p/w1280"+cached_movies_rec[banner_idx]['backdrop_path']
        self.ids.banner_title.source = "https://image.tmdb.org/t/p/w154"+Apis.get_logo_from_tmdb_id(cached_movies_rec[banner_idx]['id'],Data_json_path="Data.json")
        banner_idx = banner_idx + 1 if banner_idx < len(cached_movies_rec)-1 else 0
        
    def set_Movie_discover(self,dt):
        def movie_open(movie:str,tmdb_id): 
                    global Current_Streams
                    Current_Streams = Apis.get_streams(tmdb_id,Data_json_path="Data.json")   
                    self.manager.current = 'streams'
        for i in cached_movies_rec:
            title = i["title"]
            thumbnail = i["poster_path"]
            dis_card = CBoxLayout(
                orientation ='vertical',
                size_hint_x = None,
                width=dp(140),
                size_hint_y=None,
                height=dp(200)
            )
            poster_img = AsyncImage(
                source = "https://image.tmdb.org/t/p/w154"+thumbnail,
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
            dis_card.bind(on_release = lambda x , t=title , id = i["id"] : movie_open(t,id))
            title_lbl.bind(size=title_lbl.setter('text_size'))
            dis_card.add_widget(poster_img)
            dis_card.add_widget(title_lbl)
            self.ids.Movies_discover.add_widget(dis_card)
    def set_tv_discover(self,dt):
        def movie_open(movie:str,tmdb_id): 
                            global Current_Streams
                            Current_Streams = Apis.get_streams(tmdb_id,Data_json_path="Data.json")   
                            self.manager.current = 'streams'
        for i in cached_tvee_rec:
            title = i["name"]
            thumbnail = i["poster_path"]
            card = CBoxLayout(
                orientation = "vertical",
                size_hint_x = None,
                width = dp(140),
                size_hint_y = None,
                height= dp(200)
            )
            poster_img = AsyncImage(
                source = "https://image.tmdb.org/t/p/w154"+thumbnail,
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
            card.bind(on_release = lambda x , t = title , id = i["id"] : movie_open(t,id))
            title_lbl.bind(size = title_lbl.setter('text_size'))
            card.add_widget(poster_img)
            card.add_widget(title_lbl)
            self.ids.tv_discover.add_widget(card)
    def enter(self,dt):
        if self.ids.sbar.text == "":
            pass
        self.manager.current = "SearchResult"
        global transition_info_search
        transition_info_search = [True,self.ids.sbar.text]


      

class SearchResult(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

    def on_enter(self, *args):
        def movie_open(movie:str,tmdb_id): 
            global Current_Streams
            Current_Streams = Apis.get_streams(tmdb_id,Data_json_path="Data.json")   
            self.manager.current = 'streams'
        global transition_info_search
        # self.ids.bk_to_home.bind(on_press=self.bth)
        search_results = Apis.search_movies(transition_info_search[1],Data_json_path="Data.json")
        search_results_tv = Apis.search_tv(transition_info_search[1],Data_json_path="Data.json")
        transition_info_search = [False]
        for i in search_results:
            title = i["title"]
            thumbnail = i["poster_path"]
            movie_card = CBoxLayout(
                orientation = "vertical",
                size_hint_x = None,
                width = dp(120),
                size_hint_y = None,
                height = dp(200)
            )
            movie_card.bind(on_release = lambda x ,t=title,id = i["id"]: movie_open(t,id))
            if thumbnail:
                src = "https://image.tmdb.org/t/p/w154"+thumbnail
                
            else:
                src = ""

            poster_image = AsyncImage(
                source = src,
                size_hint_y = 0.8,
                fit_mode = 'cover'
            )
            title_label = Label(
                text = title,
                size_hint_y = 0.2,
                font_size = "18sp",
                halign = 'center',
                valign = 'middle'
            )
            title_label.bind(size = title_label.setter('text_size'))
            movie_card.add_widget(poster_image)
            movie_card.add_widget(title_label)
            self.ids.Movie_results.add_widget(movie_card)

        return super().on_enter(*args)

    def bth(self,dt):
        self.manager.current = "home"

    pass

class Streams(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
    def on_enter(self, *args):
        global Current_Streams
        if Current_Streams == 0 or Current_Streams == None:
            self.manager.current = "home"
            return
        
        self.ids.SL.clear_widgets()
        for x in Current_Streams:
            info_type  = str(x["name"]).removeprefix("Torrentio\n")
            steamname = str(x["title"])
            magnet_link = "magnet:?xt=urn:btih:"+x["infoHash"]

            stream = CBoxLayout(orientation = "horizontal",size_hint = (1,None), spacing = dp(10))
            steamname = steamname.replace("👤" , "\n Seeds : ")
            steamname = steamname.replace("💾" , "\n Size : ")
            steamname = steamname.replace("⚙️" , "\n Type : ")
            Stream_Text = Label(
                text = steamname,
                color = (0.75,0.75,0.75,0.9),
                font_name = "NotoSans.ttf",
                font_size = "14sp",
                halign = "left",
                valign = "middle",
                size_hint_x = 1,
                size_hint_y = None
                #height = Stream_Text.texture_size[1]
            )
            Stream_Text.bind(width = lambda i,v : setattr(i,"text_size" , (v,None)))
            Stream_Text.bind(texture_size = lambda i,v :setattr(i , "height" , v[1]))
            stream.add_widget(Stream_Text)

            btn = Button(
                text = "▶ Play | 0 :00",
                size_hint = (None,None),
                font_name = "NotoSans.ttf",
                background_normal = "",
                background_color = (0,0,0,0) ,
                size = (dp(150), dp(45))
            )
            with btn.canvas.before :
                Color(65/255,187/255,116/255,1)

                rect = RoundedRectangle(pos = btn.pos , size = btn.size , radius = [dp(20)])

            btn.bind(pos = lambda i,v ,r=rect: setattr(r,"pos",v))
            btn.bind(size = lambda i,v ,r=rect: setattr(r , "size" , v))
            
            stream.add_widget(btn)
            def updh(i,v,s=stream , t = Stream_Text , b = btn):
                s.height = max(t.height , b.height) + dp(10)

            Stream_Text.bind(height= updh)

            self.ids.SL.add_widget(stream)

        return super().on_enter(*args)

class MainApp(App):
    def build(self):
        sm = ScreenManager(transition=NoTransition())
        sm.add_widget(MainScreen(name="home"))
        sm.add_widget(SearchResult(name = "SearchResult"))
        sm.add_widget(Streams(name = "streams"))
        return sm

if __name__ == '__main__':
    MainApp().run() 