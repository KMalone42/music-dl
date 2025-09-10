import subprocess
import yt_dlp
from yt_dlp.postprocessor.common import PostProcessor
import argparse
from typing import Any, Dict
import re

parser = argparse.ArgumentParser(
    prog='albumdownloader',
    description="downloads a list of given youtube music links",
    epilog="change the world..."
)

parser.add_argument(
    '-t', '--target',
    action='store_true',
    help="target a file to read from"
)

parser.add_argument(
    '-a', '--artist',
    action='store_true',
    help="target an artist given their ytmusic url"
)
# positional args
parser.add_argument(
    "link",
    nargs="+",
    help="link to download with yt-dlp"
)

args = parser.parse_args()

def normalize_channel_url(u: str) -> str:
    m = re.search(r'music\.youtube\.com/channel/([A-Za-z0-9_-]+)', u)
    if m:
        return f"https://www.youtube.com/channel/{m.group(1)}/videos"
    return u

if args.artist:
    opts = {"extract_flat": True, "quiet": True}
    all_ids = []
    with yt_dlp.YoutubeDL(opts) as ydl:
        for url in args.link:
            url = normalize_channel_url(url)
            info = ydl.extract_info(url, download=False)  # process=True by default
            if "entries" in info:
                all_ids.extend(e["id"] for e in info["entries"] if "id" in e)
    # Build full watch URLs
    urls = [f"https://www.youtube.com/watch?v={vid}" for vid in all_ids]
    print(urls)
else:
    urls = args.link
        

options = {
    "format": "bestaudio/best",
    "prefer_ffmpeg": True,
    "writethumbnail": True,
    "cookiefile": ("/home/kmalone/Development/python/python-automation/yt-dlp-music/cookies.firefox-private.txt"),
    #"cookiesfrombrowser": ('firefox', 'default-release'),
    "outtmpl": {
        "default": "/home/kmalone/Digital_Media/Music/"
                   "%(artists.0,sani_path)s/"
                   "%(album|default=Misc,sani_path)s/"
                   "%(title,sani_path)s.%(ext)s"
    },
    "postprocessors": [
        {"key": "FFmpegExtractAudio", "preferredcodec": "opus"},
        {"key": "FFmpegMetadata"},
        {"key": "FFmpegThumbnailsConvertor", "format": 'png'},
        {"key": "EmbedThumbnail"},
    ],
}
#postprocessors:    A list of dictionaries, each with an entry
                   #* key:  The name of the postprocessor. See
                           #yt_dlp/postprocessor/__init__.py for a list.
                   #* when: When to run the postprocessor. Allowed values are
                           #the entries of utils.POSTPROCESS_WHEN
                           #Assumed to be 'post_process' if not given
# postprocessor actually requires a specific order for it to work

# read about outtmpl
# https://github.com/ytdl-org/youtube-dl/#OUTPUT-TEMPLATE


with yt_dlp.YoutubeDL(options) as ydl:
    for url in urls:
        ydl.download(urls)
    quit()
# issues
# currently when --artist music is downloaded with minimal metadata
