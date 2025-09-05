import os
import re
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
from tqdm import tqdm

# Load environment variables from .env
load_dotenv()

# --- CONFIG ---
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI", "http://127.0.0.1:8888/callback")
SCOPE = "user-library-read playlist-read-private playlist-read-collaborative"
LIMIT = 50  # Max allowed per request
CACHE_PATH = ".cache"  # to avoid re-auth every run
PLAYLIST_DIR = "Playlists"
# --------------

# Ensure playlist directory exists
os.makedirs(PLAYLIST_DIR, exist_ok=True)

# Authenticate
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPE,
    cache_path=CACHE_PATH
))

# Utility: sanitize playlist names into safe filenames
def safe_filename(name: str) -> str:
    return re.sub(r'[^a-zA-Z0-9_\-]', '_', name).strip("_") + ".txt"

# -------------------------------------------------
# Export Liked Songs
# -------------------------------------------------
print("🎵 Fetching your liked songs from Spotify...\n")

try:
    total_results = sp.current_user_saved_tracks(limit=1, offset=0)['total']
    print(f"📦 Total liked songs: {total_results}\n")
except Exception as e:
    print(f"❌ Failed to get total count: {e}")
    exit(1)

results = []
offset = 0

with tqdm(total=total_results, unit="songs", desc="📥 Liked Songs", ncols=100, colour="#1DB954") as pbar:
    while True:
        response = sp.current_user_saved_tracks(limit=LIMIT, offset=offset)
        tracks = response['items']
        if not tracks:
            break
        for item in tracks:
            track = item['track']
            artists = ", ".join([artist['name'] for artist in track['artists']])
            title = track['name']
            results.append(f"{artists} - {title}")
        pbar.update(len(tracks))
        offset += LIMIT

liked_file = "likedSongs.txt"
with open(liked_file, "w", encoding="utf-8") as f:
    for line in results:
        f.write(line + "\n")
print(f"✅ Exported {len(results)} liked songs → {liked_file}")

# -------------------------------------------------
# Export Playlists
# -------------------------------------------------
print("\n📂 Fetching your playlists...\n")
playlists = sp.current_user_playlists()

me = sp.current_user()["id"]  # get your Spotify user id

while playlists:
    for playlist in playlists["items"]:
        # Only include playlists you own
        if playlist["owner"]["id"] != me:
            continue

        name = playlist["name"]
        pid = playlist["id"]
        filename = os.path.join(PLAYLIST_DIR, safe_filename(name))

        print(f"▶️ Exporting playlist: {name} → {filename}")

        results = []
        offset = 0
        total = playlist["tracks"]["total"]

        with tqdm(total=total, unit="songs", desc=f"📥 {name}", ncols=100, colour="#1DB954") as pbar:
            while True:
                tracks = sp.playlist_tracks(pid, limit=LIMIT, offset=offset)["items"]
                if not tracks:
                    break
                for item in tracks:
                    track = item.get("track")
                    if not track or not track.get("artists"):
                        continue  # skip broken/unavailable/local tracks
                    artists = ", ".join([a["name"] for a in track["artists"] if a.get("name")])
                    title = track.get("name", "Unknown Track")
                    results.append(f"{artists} - {title}")
                pbar.update(len(tracks))
                offset += LIMIT

        with open(filename, "w", encoding="utf-8") as f:
            for line in results:
                f.write(line + "\n")
        print(f"✅ Exported {len(results)} songs → {filename}")

    if playlists["next"]:
        playlists = sp.next(playlists)
    else:
        playlists = None


print("\n🎉 All exports completed successfully!")
