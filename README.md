# 🌍 Universal Media Downloader

A simple FastAPI server to download media form various platforms using `yt-dlp`.

## 🔌 API Endpoints

### 1. Get Info

`POST /info`

- **Payload:** `{ "url": "URL" }`
- **Output:** Available formats and qualities.

### 2. Download Video

`POST /video`

- **Payload:**

```json
{
  "url": "URL",
  "format_id": "ID",
  "ext": "mp4",
  "title": "NAME",
  "audio": true
}
```

### 3. Download Audio

`POST /audio`

- **Payload:**

```json
{
  "url": "URL",
  "format_id": "ID",
  "ext": "mp3",
  "title": "NAME"
}
```

### 4. Shutdown the server

`POST /shutdown`

## 🛠 Installation

1. `pip install fastapi uvicorn yt-dlp`
2. Install **FFmpeg**.
3. Run: `python server.py`
