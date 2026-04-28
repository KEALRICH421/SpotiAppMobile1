import base64
import json
import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path

env_text = Path('../.env').read_text().strip().splitlines()
vals = {line.split('=',1)[0]: line.split('=',1)[1] for line in env_text if '=' in line}
client_id = vals.get('SPOTIFY_CLIENT_ID')
client_secret = vals.get('SPOTIFY_CLIENT_SECRET')
creds = base64.b64encode(f'{client_id}:{client_secret}'.encode()).decode()
req = urllib.request.Request(
    'https://accounts.spotify.com/api/token',
    data=urllib.parse.urlencode({'grant_type': 'client_credentials'}).encode(),
    headers={'Authorization': f'Basic {creds}', 'Content-Type': 'application/x-www-form-urlencoded'}
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)
    token = data['access_token']
    print('token ok')
req2 = urllib.request.Request(
    'https://api.spotify.com/v1/search?q=genre:pop&type=artist&limit=8',
    headers={'Authorization': f'Bearer {token}'}
)
try:
    with urllib.request.urlopen(req2) as resp2:
        data2 = json.load(resp2)
        print('search ok', data2.get('artists', {}).get('total'))
except urllib.error.HTTPError as e:
    print('search failed', e.code)
    try:
        print(e.read().decode())
    except Exception:
        pass
