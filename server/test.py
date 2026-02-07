import requests
import json
from rich import print

BASE_URL = "http://127.0.0.1:8000"
VIDEO_URL = "https://www.instagram.com/reel/DUFJ5ROgq-e/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA=="

def test_downloader():

    print("[bold blue]1. Testing /info...[/]")
    resp = requests.post(f"{BASE_URL}/info", json={"url": VIDEO_URL})
    info = resp.json()
    print(info)
    
    target_video_id = info["video_only"][0]["id"] if info["video_only"] else info["combined"][0]["id"] if info["combined"] else None
    

    print("\n[bold green]2. Testing Video + Audio (1080p AV1)...[/]")
    video_with_audio = {
        "url": VIDEO_URL,
        "format_id": target_video_id,
        "ext": "mp4",
        "title": "Video_Audio",
        "audio": True
    }
    resp = requests.post(f"{BASE_URL}/video", json=video_with_audio)
    print(f"Result: {resp.json()}")


    print("\n[bold yellow]3. Testing Silent Video (1080p AV1)...[/]")
    video_silent = {
        "url": VIDEO_URL,
        "format_id": target_video_id,
        "ext": "mp4",
        "title": "Video_Silent",
        "audio": False
    }
    resp = requests.post(f"{BASE_URL}/video", json=video_silent)
    print(f"Result: {resp.json()}")


    print("\n[bold magenta]4. Testing Audio Only (MP3)...[/]")
    audio_only = {
        "url": VIDEO_URL,
        "format_id": "251",
        "ext": "mp3",
        "title": "Audio",
        "path": "downloads/audio/"
    }
    resp = requests.post(f"{BASE_URL}/audio", json=audio_only)
    print(f"Result: {resp.json()}")

    request = requests.post(f"{BASE_URL}/shutdown", json={})
    print(request.json())
if __name__ == "__main__":
    try:
        test_downloader()
        print("\n[bold green]✅ All tests passed![/]")
    except Exception as e:
        print(f"\n[bold red]❌ Test failed: {e}[/]")