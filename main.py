import config as cfg
import function as func
import json

def main():
    # Get the current user's display name and playlists
    cl = func.client.current_user()
    playlists = func.get_user_playlists()

    # Introdution and display the user's playlists
    print(f"Hello {cl['display_name']}!\nHere are your playlists:")
    for i, playlist in enumerate(playlists):
        print(f"  {i + 1}. {playlist['name']}")

    # Prompt the user to enter the name of the playlist they want to sort
    while True:
        playlist_name = input("\nEnter the name of the playlist you want to sort: ").strip()
        playlist = next(
            (item for item in playlists if item["name"].casefold() == playlist_name.casefold()),
            None,
        )

        if playlist is None:
            print(f"Playlist '{playlist_name}' not found. Please check the name and try again.")
            continue

        tracks = func.get_playlist_tracks(playlist["id"])
        print(f"\nFound {len(tracks)} tracks in '{playlist['name']}' playlist.\nPress enter to continue...")
        input()
        break

    # Sort the tracks using Gemini as JSON
    try:
        sorted_tracks = json.loads(func.gemini_sort_tracks(tracks))
    except json.JSONDecodeError as e:
        print(f"Gemini returned invalid JSON: {e}")
        return
    except Exception as e:
        print(f"Could not sort playlist tracks: {e}")
        return

    with open("sorted_tracks.json", "w") as f:
        json.dump(sorted_tracks, f)


    playlist_targets = list(zip(cfg.newPlaylists["names"], cfg.newPlaylists["descriptions"]))
    if "Misc" in sorted_tracks:
        playlist_targets.append(("Misc", "Tracks that did not fit the configured categories."))

    for playlist_name, playlist_description in playlist_targets:
        track_ids = sorted_tracks.get(playlist_name, [])

        if track_ids:
            new_playlist_id = func.spotify_create_playlist(playlist_name, playlist_description)
            existing_track_uris = {
                item.get("track", {}).get("uri")
                for item in func.get_playlist_tracks(new_playlist_id)
                if item.get("track")
            }
            for track_id in track_ids:
                track_uri = next(
                    (
                        item["track"].get("uri")
                        for item in tracks
                        if item.get("track") and item["track"].get("id") == track_id
                    ),
                    None,
                )
                if track_uri in existing_track_uris:
                    print(f"Track '{track_uri}' already exists in playlist '{playlist_name}'. Skipping addition.")
                    continue

                if track_uri:
                    func.client.playlist_add_items(new_playlist_id, [track_uri])

            print(f"Created playlist '{playlist_name}' with {len(track_ids)} tracks.")
        else:
            print(f"No tracks found for playlist '{playlist_name}'.")


if __name__ == "__main__":
    main()
