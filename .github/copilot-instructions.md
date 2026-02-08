# GitHub Copilot Instructions for vid2mp3

## Project Overview

This is a Docker-based video and audio conversion tool that uses ffmpeg and yt-dlp to:
- Download YouTube videos and convert them to MP3 format (`vid2mp3.sh`)
- Convert WMA audio files to MP3 format (`wma2mp3.sh`)

## Technology Stack

- **Docker**: Containerized environment for consistent execution
- **ffmpeg**: Audio/video processing and conversion
- **yt-dlp**: YouTube video downloading (maintained fork of youtube-dl)
- **Bash**: Shell scripting for automation
- **Python 3**: Required for yt-dlp

## Code Style Guidelines

### Bash Scripts
- Use `#!/bin/bash` shebang
- Always change to script directory: `cd $(dirname $0)`
- Create necessary directories with `mkdir -p`
- Use double quotes around variables: `"$VARIABLE"`
- Make scripts executable: `chmod a+x`

### Docker
- Base image: `linuxserver/ffmpeg:latest`
- Working directory: `/app`
- Use bind mounts for sharing files with host
- Set `PIP_BREAK_SYSTEM_PACKAGES=1` environment variable for Python packages

## Project Conventions

### File Organization
- Scripts in project root: `*.sh`
- Downloaded/converted files in: `downloads/`
- Docker configuration: `Dockerfile` and `docker-compose.yaml`

### Output Files
- Use yt-dlp template for naming: `%(title)s.%(ext)s`
- Store all outputs in `downloads/` directory
- Preserve original filenames when possible

### Audio Quality Standards
- Audio bitrate: 192k (192 kbps)
- Sample rate: 44100 Hz (CD quality)
- Format: MP3

## Common Patterns

### yt-dlp Usage
```bash
yt-dlp -x --audio-format mp3 -o "downloads/%(title)s.%(ext)s" $VIDEO_URL
```
- `-x`: Extract audio
- `--audio-format mp3`: Convert to MP3
- `-o`: Output template

### ffmpeg Conversion
```bash
ffmpeg -i "input_file" -vn -ab 192k -ar 44100 -y "output.mp3"
```
- `-vn`: No video (audio only)
- `-ab`: Audio bitrate
- `-ar`: Audio sample rate
- `-y`: Overwrite output file without asking

### Docker Compose Services
- Each conversion tool is a separate service
- Services share the same base image
- Use bind mounts to access host filesystem
- Entrypoint points to the appropriate script

## Development Guidelines

1. **Always test in Docker**: The environment is containerized, so test all changes using `docker compose`

2. **Handle paths carefully**: Scripts run inside container at `/app`, but volumes are mounted from host

3. **Error handling**: Add error checks for missing arguments, failed downloads, or conversion errors

4. **Documentation**: Update README.md when adding new features or scripts

5. **Python dependencies**: When updating yt-dlp, pull from master branch for latest fixes

6. **Permissions**: Ensure scripts are executable and files can be written to `downloads/`

## Future Enhancements

- Add authentication support for member-only videos
- Explore additional yt-dlp options (quality, format selection, playlists)
- Add batch processing capabilities
- Implement progress indicators
- Add error logging and retry logic
- Support additional output formats (FLAC, AAC, etc.)

## Important Notes

- yt-dlp is installed from master branch to get latest fixes
- PIP_BREAK_SYSTEM_PACKAGES is set to allow system-wide Python package installation
- The project is designed primarily for Windows systems but works cross-platform via Docker
