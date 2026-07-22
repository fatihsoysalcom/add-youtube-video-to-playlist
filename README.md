# Add YouTube Video to Playlist

This Python script demonstrates how to programmatically add a YouTube video to an existing playlist using the YouTube Data API v3. It authenticates with OAuth 2.0, allowing users to manage their own playlists. The script prompts for a video ID and a target playlist ID, then inserts the video into that playlist.

## Language

`python`

## How to Run

1. Install dependencies: `pip install google-api-python-client google-auth-oauthlib`
2. Set `YOUTUBE_CLIENT_ID` and `YOUTUBE_CLIENT_SECRET` environment variables with your Google Cloud project credentials (type "Desktop app").
3. Run the script: `python main.py`

## Original Article

This example accompanies the Turkish article: [YouTube Çalma Listelerinizi Otomatikleştirme: Adım Adım Kurulum Rehberi](https://fatihsoysal.com/blog/youtube-calma-listelerinizi-otomatiklestirme-adim-adim-kurulum-rehberi/).

## License

MIT — see [LICENSE](LICENSE).
