import requests
import json
#TMDB SEARCH HOME SCREEN

def get_home_screen_movie_reccomendations(ApiKey : str = None , Data_json_path : dict = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open("Data.json" , "r") as file:
                data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    request_url  = "https://api.themoviedb.org/3/discover/movie?include_adult=false&include_video=false&language=en-US&page=1&sort_by=popularity.desc"

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }
    response = requests.get(url=request_url , headers=headers)

    return (response.json()["results"] if response.status_code == 200 else {"Error" : response.status_code} )

def get_home_screen_tv_reccomendations(ApiKey : str = None , Data_json_path : dict = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open("Data.json" , "r") as file:
                data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    request_url  = "https://api.themoviedb.org/3/discover/tv?include_adult=false&include_video=false&language=en-US&page=1&sort_by=popularity.desc"

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }
    response = requests.get(url=request_url , headers=headers)

    return (response.json()["results"] if response.status_code == 200 else {"Error" : response.status_code} )

def get_logo_from_tmdb_id(MovieId : str, ApiKey : str = None , Data_json_path : dict = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open("Data.json" , "r") as file:
                data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    request_url = f"https://api.themoviedb.org/3/movie/{MovieId}/images"

    headers = {
        "Authorization" : "Bearer "+ApiKey,
        'accept' : 'application/json'
    }
    params = {
        
        "include_image_language" : "en,null"
    }

    response = dict(requests.get(url=request_url,params=params,headers=headers).json())["logos"]
    return response[0]["file_path"]

#print(get_home_screen_movie_reccomendations(ApiKey="eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI3NTFmYzY3NGNjN2YyNTVkYTVlOTRiNGQ4NWJhNmViYiIsIm5iZiI6MTc4NjM3MDgwNS40NjgsInN1YiI6IjZhNzlkYWY1ODY4MjY2ZmU5OTJjNjc2YSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.vgcTCopGAJvFEWvuQ8KZGQTIrVqr58wGSgdN93HFrUA"))


