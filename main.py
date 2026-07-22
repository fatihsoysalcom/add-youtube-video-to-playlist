import os
import json
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors

# --- Configuration ---
SCOPES = ["https://www.googleapis.com/auth/youtube"] # Scope for managing YouTube content
API_SERVICE_NAME = "youtube"
API_VERSION = "v3"
REDIRECT_URI = "http://localhost:8080" # Standard for local server OAuth flow

def get_authenticated_service():
    """Authenticates with YouTube Data API using OAuth 2.0 and returns the service object."""
    # Check for client ID and secret from environment variables
    client_id = os.environ.get('YOUTUBE_CLIENT_ID')
    client_secret = os.environ.get('YOUTUBE_CLIENT_SECRET')

    if not client_id or not client_secret:
        print("Error: YOUTUBE_CLIENT_ID and YOUTUBE_CLIENT_SECRET environment variables must be set.")
        print("Please obtain OAuth 2.0 client credentials (type 'Desktop app') from Google Cloud Console.")
        print("Set them as environment variables before running the script.")
        exit(1)

    # Dynamically create client config from environment variables
    client_config = {
        "installed": {
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uris": [REDIRECT_URI],
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token"
        }
    }

    # Set up the OAuth 2.0 flow
    flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_config(
        client_config, SCOPES
    )

    # Run the local server to handle the authorization redirect
    credentials = flow.run_local_server(port=8080)
    print("Authentication successful!")

    # Build the YouTube service object
    return googleapiclient.discovery.build(
        API_SERVICE_NAME, API_VERSION, credentials=credentials
    )

def add_video_to_playlist(youtube, video_id, playlist_id):
    """Adds a specified video to a specified YouTube playlist."""
    try:
        request_body = {
            'snippet': {
                'playlistId': playlist_id,
                'position': 0, # Add to the top of the playlist
                'resourceId': {
                    'kind': 'youtube#video',
                    'videoId': video_id
                }
            }
        }

        # Perform the API request to insert the video into the playlist
        response = youtube.playlistItems().insert(
            part='snippet',
            body=request_body
        ).execute()

        print(f"\nSuccessfully added video '{video_id}' to playlist '{playlist_id}'.")
        print(f"New playlist item ID: {response['id']}")
        print(f"Video title: {response['snippet']['title']}")

    except googleapiclient.errors.HttpError as e:
        print(f"\nAn HTTP error {e.resp.status} occurred: {e.content}")
        print("Please ensure the playlist ID is correct and you have write permissions.")
        print("Also, check if the video ID is valid and not already in the playlist.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

def main():
    # Get the authenticated YouTube service
    youtube = get_authenticated_service()

    # Prompt user for video ID and playlist ID
    video_id = input("Enter the YouTube video ID to add (e.g., 'dQw4w9WgXcQ'): ").strip()
    playlist_id = input("Enter the target YouTube playlist ID (e.g., 'PL...'): ").strip()

    if not video_id or not playlist_id:
        print("Video ID and Playlist ID cannot be empty. Exiting.")
        return

    # Call the function to add the video
    add_video_to_playlist(youtube, video_id, playlist_id)

if __name__ == '__main__':
    main()
