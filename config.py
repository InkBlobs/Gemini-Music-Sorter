import os
from dotenv import load_dotenv
from google import genai

#region; integrating .env file.
load_dotenv()
keys = {
    "ClientId": os.getenv("ClientId"),
    "ClientSecret": os.getenv("ClientSecret"),
    "URI": os.getenv("URI"),
    "GeminiApiKey": os.getenv("GeminiApiKey")
}
#endregion

#Spotify playlists stuff. Change the names and descriptions to your liking. The number of playlists is determined by the length of the names and descriptions lists. Make sure they are equal in length.
newPlaylists = {
    "count": 5,
    "names": [
        "Old-school Feels",
        "Low Cortisol",
        "Mood Booster",
        "Melancholic",
        "J-Pop"
    ],
    "descriptions": [
        "Classic tracks from the 19s and 20s",
        "Low BPM tracks to chillax",
        "High major-key vibes",
        "Sad and minor-key tracks",
        "Modern J-Pop, vocaloid, and anime tracks"
    ],
}

#Gemini prompt template. No need to change.
gemini_Prompt = "You are to read a playlist from my Spotify client directly. Split them into {playlist_count} distinct playlists based on these criterias. Playlists name and description is as followed: {playlist_names} and {playlist_descriptions}. Based on the playlist name and description, you are to sort the tracks into the most appropriate playlist. Besides the playlist name and description, you are to use your own knowledge of music to sort the tracks into the most appropriate playlist. Moreover, you need to ensure that each track go into atleast one playlist, else create and put them in a 'Misc' playlist; do not invent or change track ids. After sorting, you are to create a json object with the playlist name as the key and the track ids as the value. The json object should be in this format: {{playlist_name: [track_id1, track_id2, ...], ...}}. Do not include any other information in the json object. Do not include any other information in your response. Only respond with the json object, anything else and I will fry your servers."
gemini = genai.Client(api_key=keys["GeminiApiKey"])
chat = gemini.chats.create(model="gemini-3.5-flash-lite")   