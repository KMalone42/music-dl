import yt_dlp

import argparse

def main():
    parser = argparse.ArgumentParser(
                        prog='dl-artist.yt',
                        description='fetches all albums from a given artist via yt-music. leverages yt-dlp.',
                        epilog='change the world...')

    # reverse option
    parser.add_argument('-r', '--reverse', action="store_true", help='reverses argument before printing to stdout')

    parser.add_argument("artist_name", help="artist name to download from")

    args = parser.parse_args()


    output = args.string[::-1] if args.reverse else args.string
    print(output)


    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"  # example URL

    ydl_opts = {}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    main()







