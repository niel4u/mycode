import requests
import json

import os
from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")  # Load environment variables from .env file

API_KEY =os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"

def get_playlist_id():
    url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Check if the request was successful
        data = response.json()
        json_data = json.dumps(data, indent=4)
        #print(json_data)

        channel_items = data["items"][0]
        channel_playlistId = channel_items["contentDetails"]["relatedPlaylists"]['uploads']
        print(channel_playlistId)
        return channel_playlistId
    except requests.exceptions.RequestException as e:
        #print(f"Error: {e}")

if __name__ == "__main__":
   # print("get_playlist_id will be executed")
    get_playlist_id()
#else:    
   # print("get_playlist_id will not be executed")