import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic
from ytmusicapi.exceptions import YTMusicServerError

date_input = input("Which year you want to travel to? Type the date in this format YYYY-MM-DD: ")

URL = f"https://appbrewery.github.io/bakeboard-hot-100/{date_input}/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                        " AppleWebKit/537.36 (KHTML, like Gecko)"
                        " Chrome/135.0.0.0 Safari/537.36"}

response = requests.get(url=URL, headers=headers)

billboard_webpage = response.text

soup = BeautifulSoup(billboard_webpage, "html.parser")
music_titles = [titles.getText() for titles in soup.find_all(name="h3", class_="chart-entry__title")]

ytmusic = YTMusic("browser.json")

playlists = ytmusic.get_library_playlists()
print(f"Found {len(playlists)} playlists in your library")

playlist_name = f"{date_input} Billboard 100"

title_match = False

for music in playlists:
    if music["title"] == playlist_name:
        title_match = True

playlist_id = ""

if not title_match:
    playlist_id  = ytmusic.create_playlist(title=playlist_name, description=f"Top 100 music on date {date_input}")
    print(f"{playlist_name} playlist created.")

try:
    for title in music_titles:
        search_results = ytmusic.search(query=title, filter="songs" ,limit=2)
        video_id = search_results[0]["videoId"]
        ytmusic.add_playlist_items(playlistId=playlist_id, videoIds=[video_id])
        print(f"Added: {title}")
except YTMusicServerError:
    print(f"Playlist with the title '{playlist_name}' is already present, try a different title.")