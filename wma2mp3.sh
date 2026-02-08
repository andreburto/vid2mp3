#!/bin/bash

cd $(dirname $0)

FILE_NAME=$1

mkdir -p downloads

ffmpeg -i "downloads/${FILE_NAME}" -vn -ab 192k -ar 44100 -y "downloads/$(basename "${FILE_NAME%.*}").mp3"
