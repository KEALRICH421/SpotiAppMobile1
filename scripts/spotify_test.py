import base64
import json
import urllib.request
import urllib.error
from pathlib import Path

env_text = Path('../.env').read_text().strip().splitlines()
vals = {line.split('=',1)[0]: line.split('=',1)[1] for line in env_text if '=' in line}
client_id = vals.get('SPOTIFY_CLIENT_ID')
client_secret = vals.get('SPOTIFY_CLIENT_SECRET')
if not client_id or not client_secret:
    raise SystemExit('missing creds')
creds = base64.b64encode(f'{client_id}:{client_secret}'.encode()).decode()
req = urllib.request.Request(
    'https://accounts.spotify.com/api/token',
    data=urllib.parse.urlencode({'grant_type': 'client_credentials'}).encode(),
    headers={'Authorization': f'Basic {creds}', 'Content-Type': 'application/x-www-form-urlencoded'}
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)
    token = data['access_token']
    print('token ok', token[:10] + '...')
req2 = urllib.request.Request(
    'https://api.spotify.com/v1/browse/new-releases?limit=20&country=US',
    headers={'Authorization': f'Bearer {token}'}
)
try:
    with urllib.request.urlopen(req2) as resp2:
        data2 = json.load(resp2)
        print('new releases ok', list(data2.keys()))
except urllib.error.HTTPError as e:
    print('new releases failed', e.code, e.reason)
    try:
        print(e.read().decode())
    except Exception:
        pass
