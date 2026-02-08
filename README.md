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

## To Do

* Explore other options from yt-dlp.
* Look into authenticating for member video downloads.

## Update Log

**2025-02-05:** Added `wma2mp3.sh` script to convert WMA files to MP3s using ffmpeg.

**2025-08-23:** Update Dockerfile to pull down latest `master` branch.
Per: https://github.com/yt-dlp/yt-dlp/issues/13930.

**2025-03-02:** Created the initial script to download YT videos to MP3s.
