import os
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
SCOPE = "user-library-read"
OUTPUT_FILE = "liked_songs.txt"
LIMIT = 50  # Max allowed per request
# --------------

# Authenticate
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPE
))

print("🎵 Fetching your liked songs from Spotify...\n")

# First, get the total number of saved tracks (without fetching them all)
try:
    total_results = sp.current_user_saved_tracks(limit=1, offset=0)['total']
    print(f"📦 Total liked songs: {total_results}\n")
except Exception as e:
    print(f"❌ Failed to get total count: {e}")
    exit(1)

# Fetch all saved tracks in batches with progress bar
results = []
offset = 0

# Use tqdm to show progress bar and dynamic info
with tqdm(total=total_results, unit="songs", desc="📥 Downloading", ncols=100, colour="#1DB954") as pbar:
    while True:
        try:
            response = sp.current_user_saved_tracks(limit=LIMIT, offset=offset)
            tracks = response['items']
            
            if not tracks:
                break  # No more tracks

            # Extract and add songs
            for item in tracks:
                track = item['track']
                artists = ", ".join([artist['name'] for artist in track['artists']])
                title = track['name']
                results.append(f"{artists} - {title}")

            # Update progress bar
            pbar.update(len(tracks))
            offset += LIMIT

        except Exception as e:
            tqdm.write(f"❌ Error fetching batch at offset {offset}: {e}")
            break

# Save to file
try:
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for line in results:
            f.write(line + "\n")
    print(f"\n✅ Successfully exported {len(results):,} songs to '{OUTPUT_FILE}'")
except Exception as e:
    print(f"\n❌ Failed to write file: {e}")