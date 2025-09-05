# Spotify Liked Songs Exporter

A simple Python script that uses the [Spotify Web API](https://developer.spotify.com/documentation/web-api/) (via [Spotipy](https://spotipy.readthedocs.io/)) to export all of your **liked songs** into a text file.

Each song is saved in the format:

Artist - Song Title


---

## 📦 Requirements

- Python 3.8+
- Spotify Developer account
- A Spotify app (for API credentials)

Python packages:
- [spotipy](https://pypi.org/project/spotipy/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## ⚙️ Setup

### 1. Clone or download this project
```bash
git clone <your-repo-url>
cd spotify-liked-songs

2. Create a Spotify App

    Go to the Spotify Developer Dashboard

.

Create a new app.

Add this Redirect URI to your app settings:

    http://127.0.0.1:8888/callback

    Copy your Client ID and Client Secret.

3. Create a .env file

In the project root, create a file named .env:

CLIENT_ID=your_spotify_client_id
CLIENT_SECRET=your_spotify_client_secret
REDIRECT_URI=http://127.0.0.1:8888/callback

(replace with your real values)
4. Install dependencies

pip install -r requirements.txt

If you don’t have a requirements.txt yet, just run:

pip install spotipy python-dotenv

▶️ Usage

Run the script:

python getLikedSongs.py

The first time, a browser will open asking you to log into Spotify and authorize the app.

After authorization:

    All liked songs will be exported into liked_songs.txt.

📂 Output

Example liked_songs.txt:

Radiohead - Karma Police
Daft Punk, Pharrell Williams - Get Lucky
The Weeknd - Blinding Lights

🔒 Security Notes

    Never commit your .env file with credentials to Git.

    Your Spotify Client Secret should be treated like a password.

🚀 Roadmap

Add support for exporting all playlists (not just liked songs).

Export to CSV/JSON for easier integration with other tools.

    Dockerize the project for portability.

📝 License

MIT License – free to use and modify.


---

👉 Do you want me to also generate a `requirements.txt` for you (so you don’t have to manually list dependencie