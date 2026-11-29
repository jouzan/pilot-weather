"""Build a static weather snapshot from the official AWC bulk cache."""
import datetime
import gzip
import json
import pathlib
import urllib.request
import xml.etree.ElementTree as ET

BASE = 'https://aviationweather.gov/data/cache/'

def download(name):
    request = urllib.request.Request(BASE + name, headers={'User-Agent': 'JonesPilotWeather/1.0 (GitHub Pages weather snapshot)'})
    with urllib.request.urlopen(request, timeout=90) as response:
        return ET.fromstring(gzip.decompress(response.read()))

def value(node, tag):
    return node.findtext(tag)

def number(node, tag):
    text = value(node, tag)
    try:
        return float(text) if text is not None else None
    except ValueError:
        return None

metars = []
for report in download('metars.cache.xml.gz').iter('METAR'):
    metars.append({
        'icaoId': value(report, 'station_id'),
        'reportTime': value(report, 'observation_time'),
        'rawOb': value(report, 'raw_text'),
        'wspd': number(report, 'wind_speed_kt'),
        'wgst': number(report, 'wind_gust_kt'),
        'wdir': value(report, 'wind_dir_degrees'),
        'visib': value(report, 'visibility_statute_mi'),
        'temp': number(report, 'temp_c'),
        'dewp': number(report, 'dewpoint_c'),
        'fltCat': value(report, 'flight_category'),
        'wxString': value(report, 'wx_string'),
        'clouds': [{'cover': layer.get('sky_cover'), 'base': layer.get('cloud_base_ft_agl')} for layer in report.findall('sky_condition')],
    })
tafs = [{'icaoId': value(report, 'station_id'), 'rawTAF': value(report, 'raw_text')} for report in download('tafs.cache.xml.gz').iter('TAF')]
if not metars:
    raise RuntimeError('Empty METAR cache; refusing to publish an empty snapshot')
output = pathlib.Path('weather-data.json')
output.write_text(json.dumps({'generatedAt': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'metar': metars, 'taf': tafs}, separators=(',', ':')))
print(f'Prepared {len(metars)} METARs and {len(tafs)} TAFs')
