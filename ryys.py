import subprocess
import sys
import re
import urllib.request
import json

_VALID_URL = r'''https?://(?:www\.)?ruutu\.fi/(?:video|movie|stream)/(?P<id>\d+)'''

for url in sys.argv[1:]:
    id = re.match(_VALID_URL, url)['id']
    meta_url = 'https://mcc.nm-ovp.nelonenmedia.fi/v2/media/%s' % id
    
    # meta = requests.get(meta_url).json()
    with urllib.request.urlopen(meta_url, timeout=10) as r:
        meta = json.load(r)

    video_url = meta['clip']['playback']['media']['streamUrls']['webHls']['url']
    program_name = meta['clip']['passthroughVariables']['program_name']

    parts = program_name.split(' - ')[:-2]
    parts.append(id)
    output_file = ' - '.join(parts)+'.mp4'

    cmd = ['ffmpeg', '-i', video_url, '-c', 'copy', output_file]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    for c in iter(lambda: process.stdout.read(1), b''):
        sys.stdout.buffer.write(c)
