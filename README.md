# vid2mp3

## About

[ffmpeg](https://www.ffmpeg.org/) + [yt-dlp](https://github.com/yt-dlp/yt-dlp) + [Docker](https://www.docker.com/) = this project. It's a quick way to grab and convert videos into audio files on a Windows system.

## Usage

### vid2mp3.sh

1. Ensure that Docker is installed and running.
2. Clone this project locally.
3. Change to the project directory.
4. Use `docker compose build --no-cache` to create the image.
5. Run `docker compose run vid2mp3 [youtube url here]`.

### wma2mp3.sh

TBD: Add instructions for using the `wma2mp3.sh` script.

## Web Interface

1. Ensure that Docker is installed and running.
2. Clone this project locally.
3. Change to the project directory.
4. Use `docker compose build --no-cache` to create the image.
5. Run `docker compose run --service-ports web` to start the web server.
6. Open your browser and navigate to `http://localhost:9000`.

Put this bookmarklet in your browser's bookmarks bar to quickly send the current page's URL to the local web server:

```javascript
javascript:location.href="http://localhost:9000/?q="+btoa(window.location.href)
```

## To Do

* Explore other options from yt-dlp.
* Look into authenticating for member video downloads.

## Update Log

**2026-02-10:** Modified web.py to correctly parse YouTube URLs from query parameters.
Now I can use the bookmarklet to send URLs directly to the server and convert them.
It's very rough, but it works for a single user who knows Docker.

**2026-02-05:** Added `wma2mp3.sh` script to convert WMA files to MP3s using ffmpeg.

**2025-08-23:** Update Dockerfile to pull down latest `master` branch.
Per: https://github.com/yt-dlp/yt-dlp/issues/13930.

**2025-03-02:** Created the initial script to download YT videos to MP3s.
