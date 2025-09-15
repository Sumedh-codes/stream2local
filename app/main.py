import os
import subprocess

def download_playlist(destination, playlist_url):
    print("\n🎵 Starting playlist audio download...\n")

    # Command to get video titles and URLs from the playlist
    list_command = [
        "yt-dlp",
        "--flat-playlist",
        "--print", "%(title)s ||| %(url)s",
        playlist_url
    ]

    try:
        result = subprocess.run(list_command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        video_entries = result.stdout.strip().split('\n')
    except subprocess.CalledProcessError as e:
        print("❌ Failed to fetch playlist info:", e.stderr)
        return

    for entry in video_entries:
        try:
            title, video_url = entry.split(" ||| ")
            print(f"🎶 Downloading: {title}")

            command = [
                "yt-dlp",
                "-f", "bestaudio",
                "-x",
                "--audio-format", "mp3",
                "--yes-playlist",  # Just in case it's a single video from a playlist URL
                "-o", os.path.join(destination, "%(title)s.%(ext)s"),
                video_url.strip()
            ]

            subprocess.run(command, check=True)
            print(f"✅ Finished: {title}\n")

        except Exception as e:
            print(f"❌ Failed to download: {entry}")
            print(f"   Error: {e}\n")
            continue  # Skip to the next video

def main():
    print("🎵 YouTube Playlist Audio Downloader (yt-dlp) 🎵\n")

    # Destination folder input
    destination = input("📁 Enter the full path to save audio files:\n> ").strip()
    if not os.path.exists(destination):
        os.makedirs(destination)
        print(f"✅ Created directory: {destination}\n")

    # Playlist URL input
    playlist_url = input("🔗 Enter the YouTube playlist URL:\n> ").strip()

    download_playlist(destination, playlist_url)

    print("\n✅ All possible downloads attempted. Exiting!")

if __name__ == "__main__":
    main()
