import argparse

class ReverseAction(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        print(values[::-1])
        setattr(namespace, self.dest, values)

parser = argparse.ArgumentParser(
                    prog='helloworld',
                    description='prints whatever argument is passed',
                    epilog='change the world...')

parser.add_argument('-r', '--reverse', metavar="STRING", help='reverses argument before printing to stdout', action=ReverseAction)
args = parser.parse_args()

#if args.reverse:
#    string_arg = string_arg[::-1]



import yt_dlp
import argparse

import os # necessary for creating directories associated to albums

import subprocess 


subprocess.run(["yt-dlp"])


yt_opts = {
    'verbose': False,
    'download_sections': [{
        'section': {
            'start_time': 2,
            'end_time': 7
        }
    '--extract-audio'
    '--add-metadata'
    '--embed-metadata'
    '--embed-thumbnail'
    }]
}

# This should match wherever your own music directory is.
path = "~/Digital_Media/Music/" 

os.makedirs(path, exist_ok=True)

class ConfigureAction(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        print(values[::-1])
        store path to json
        setattr(namespace, self.dest, values)

parser = argparse.ArgumentParser(
                    prog='dl-artist',
                    description='leverages yt-dlp to download and organize all music produced by a given artist',
                    epilog='change the world...')

parser.add_argument('-r', '--config', '--configure', metavar="STRING", help='specify configurable properties such as the location of your music dir')
args = parser.parse_args()


# Grabbing the artist then removing any superfluous information after the first comma. Some artists put every band memember into the artist field.

jq_artist=`echo $jsondata | jq -r '.artist'`
artist=${jq_artist%%,*}

echo "Album information retrieved..."


import mutagen # used for retagging 

mutagen.File("11. The Way It Is.ogg")





