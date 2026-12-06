import config as cfg
import json
import spotipy
from spotipy.oauth2 import SpotifyOAuth

client = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=cfg.keys["ClientId"],
        client_secret=cfg.keys["ClientSecret"],
        redirect_uri=cfg.keys["URI"],
        scope="user-read-private user-library-read playlist-read-private playlist-read-collaborative playlist-modify-private playlist-modify-public",
    )
)

def get_user_playlists():
    playlists = client.current_user_playlists()
    return playlists["items"]

def get_playlist_tracks(playlist_id):
    tracks = []
    results = client.playlist_items(playlist_id)
    tracks.extend(results["items"])
    while results["next"]:
        results = client.next(results)
        tracks.extend(results["items"])
    return [
        {**playlist_item, "track": playlist_item.get("track") or playlist_item.get("item")}
        for playlist_item in tracks
    ]

def spotify_create_playlist(name, description):
    existing = next(
    (playlist for playlist in get_user_playlists() if playlist["name"] == name),
    None,
    )
    if existing:
        print(f"Playlist '{name}' already exists. Skipping creation.")
        return existing["id"]

    playlist = client.current_user_playlist_create(
        name=name,
        public=False,
        description=description,
    )
    return playlist["id"]

def gemini_sort_tracks(tracks):
    track_data = []
    for playlist_item in tracks:
        spotify_track = playlist_item.get("track")
        if not spotify_track or not spotify_track.get("id"):
            continue
        track_data.append({
            "id": spotify_track["id"],
            "name": spotify_track.get("name", "Unknown title"),
            "artists": [artist.get("name", "Unknown artist") for artist in spotify_track.get("artists", [])],
        })

    if not track_data:
        raise ValueError("The selected playlist has no tracks with usable Spotify IDs.")

    prompt = cfg.gemini_Prompt.format(
        playlist_count=cfg.newPlaylists["count"],
        playlist_names=cfg.newPlaylists["names"],
        playlist_descriptions=cfg.newPlaylists["descriptions"],
    )
    response = cfg.chat.send_message(prompt + "\nTracks (use these exact IDs): " + json.dumps(track_data))
    return response.text