from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
import yt_dlp
from rich import print
import os
import signal
import time

app = FastAPI()


from rich.traceback import install
install()

class InfoRequest(BaseModel):
    url: str

class DownloadRequest(BaseModel):
    url: str
    format_id: str
    ext: str
    title: str = ""
    path: str = "downloads/"

class VideoRequest(DownloadRequest):
    audio: bool = True
    
class AudioRequest(DownloadRequest):
    pass

@app.post("/info")
async def get_detailed_info(request: InfoRequest):
    ydl_opts = {'quiet': True, 'no_warnings': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(request.url, download=False)
            formats = info.get('formats', [])
            results = {"title": info.get('title'), "audio_only": [], "video_only": [], "combined": []}
            
            for f in formats:
                data = {
                    "id": f.get('format_id'),
                    "ext": f.get('ext'),
                    "resolution": f.get('resolution'),
                    "vcodec": f.get('vcodec'),
                    "acodec": f.get('acodec'),
                    "size": f.get('filesize') or f.get('filesize_approx')
                }
                v = f.get('vcodec', 'none')
                a = f.get('acodec', 'none')

                if v == 'none' and a != 'none':
                    results["audio_only"].append(data)
                    
                elif v != 'none' and a == 'none':
                    results["video_only"].append(data)
                    
                elif v != 'none' and a != 'none':
                    results["combined"].append(data)
                    
            return results
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

@app.post("/video")
async def download_video(request: VideoRequest):
    
    f_str = f"{request.format_id}+bestaudio/best" if request.audio else request.format_id
    
    opts = {
        'format': f_str,
        'merge_output_format': request.ext,
        'outtmpl': f'{request.path}{request.title}.%(ext)s',
        'quiet': True,
        'noplaylist': True
    }
    return execute_extract(request, opts)

@app.post("/audio")
async def download_audio(request: AudioRequest):
    opts = {
        'format': request.format_id if request.format_id else 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': request.ext,
            'preferredquality': '192',
        }],
        'outtmpl': f'{request.path}{request.title}.%(ext)s',
        'quiet': True,
    }
    return execute_extract(request, opts)

@app.post("/shutdown")
async def shutdown(background_tasks: BackgroundTasks):
    background_tasks.add_task(self_shutdown)
    return {"message": "Server will shut down in 2 seconds..."}

def self_shutdown():
    time.sleep(2)
    print("[bold red]Shutting down server...[/]")
    os.kill(os.getpid(), signal.SIGTERM)

def execute_extract(request: DownloadRequest, opts):
    try:
        if not os.path.exists(request.path):
            os.makedirs(request.path)
            
        with yt_dlp.YoutubeDL(opts) as ydl:
            
            ydl.download(request.url)
            
            return {
                "status": "success",
                "file": request.title,
                "path": request.path
            }
    except Exception as e:
        print(f"[bold red]Error:[/][white] {e}[/]")
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)