import requests
import json
#TMDB SEARCH HOME SCREEN

def get_home_screen_movie_reccomendations(ApiKey : str = None , Data_json_path : str = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open(Data_json_path , "r") as file:
                data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    request_url  = "https://api.themoviedb.org/3/discover/movie?include_adult=false&include_video=false&language=en-US&page=1&sort_by=popularity.desc"

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }
    response = requests.get(url=request_url , headers=headers)

    return (response.json()["results"] if response.status_code == 200 else {"Error" : response.status_code} )

def get_home_screen_tv_reccomendations(ApiKey : str = None , Data_json_path : str = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open(Data_json_path , "r") as file:
                data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    request_url  = "https://api.themoviedb.org/3/discover/tv?include_adult=false&include_video=false&language=en-US&page=1&sort_by=popularity.desc"

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }
    response = requests.get(url=request_url , headers=headers)

    return (response.json()["results"] if response.status_code == 200 else {"Error" : response.status_code} )

def get_logo_from_tmdb_id(MovieId : str, ApiKey : str = None , Data_json_path : str = None):
    
    if not ApiKey and  not Data_json_path:
        return {"Error" : 1} 

    if not ApiKey and Data_json_path:
        with open(Data_json_path , "r") as file:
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

def search_movies(query :str,ApiKey :str = None , Data_json_path : str = None):
    #Movie Search
    if not ApiKey and not Data_json_path:
        return {'Error' : 1}
    if not ApiKey and Data_json_path:
        with open(Data_json_path,"r") as file:
            data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    url = "https://api.themoviedb.org/3/search/movie?query="+query.replace(" ","%20")

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }
    response = requests.get(url,headers=headers)
    Movies = (response.json()["results"])

    return Movies if  response.status_code == 200 else {'Error' : response.status_code}

def search_tv(query :str , ApiKey : str = None, Data_json_path : str = None):
    if not ApiKey and not Data_json_path:
        return {'Error' : 1}
    if not ApiKey and Data_json_path:
        with open(Data_json_path , "r") as file:
            data = json.load(file)
        ApiKey = data["TMDB_AUTH"]
    
    url2 = "https://api.themoviedb.org/3/search/tv?query="+query.replace(" ","%20")

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }

    response = requests.get(url2,headers=headers)

    TV_Shows = response.json()["results"]
    return (TV_Shows) if response.status_code == 200 else {'Error' : response.status_code}

def get_streams(tmdb_id,ApiKey :str = None,Data_json_path : str = None):
    if not ApiKey and not Data_json_path:
        return {"Error" : 1}
    if not ApiKey and Data_json_path:
        with open(Data_json_path,"r") as file:
            data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    tmdb_to_imdb_url = f"https://api.themoviedb.org/3/movie/{str(tmdb_id)}"
    headers = {"accept" : "application/json" , "Authorization" : "Bearer "+ApiKey}
    imdb_id = requests.get(url=tmdb_to_imdb_url , headers=headers).json()["imdb_id"]

    Headers ={
        "User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome 120.0.0.0 Safari/537.36",
        "Accept" : "application/json"
    }
    torrentio_url= f"https://torrentio.strem.fun/stream/movie/{imdb_id}.json"

    streams = requests.get(torrentio_url , headers=Headers).json()['streams']
    #print(requests.get(torrentio_url , headers=Headers).json())
    return streams

def get_eps(tmdb_id ,ApiKey : str = None , Data_json_path : str = None):
    if not ApiKey and not Data_json_path:
        return {"Error" : 1}
    if not ApiKey and Data_json_path:
        with open(Data_json_path) as file:
            data = json.load(file)
        ApiKey = data["TMDB_AUTH"]

    url = "https://api.themoviedb.org/3/tv/"+str(tmdb_id)

    headers = {
        "accept" : "application/json",
        "Authorization" : "Bearer "+ApiKey
    }

    response = requests.get(url,headers=headers).json()
    sns = (response["seasons"])
    seasons = []
    for x in sns:
        seasons.append([x["season_number"],x["id"] , x["name"] ])

    episodes = {}
    for i in seasons:
        url2 = "https://api.themoviedb.org/3/tv/"+str(tmdb_id)+"/season/"+str(i[0])
        headers = {
            "accept" : "application/json",
            "Authorization" : "Bearer "+ApiKey
        }
        res = requests.get(url2, headers=headers).json()
        if res["episodes"] != []:
            episodes[i[0]] = []
            
            for x in res["episodes"]:
                episodes[i[0]].append({"Number" : x["episode_number"] , "desc" : x["overview"] , "Title" : x["name"] , "Season_Name" : i[2] , "Thumbnail" : x["still_path"]})

        
    return episodes
    

        
