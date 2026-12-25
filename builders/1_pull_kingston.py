"""One-time download of the City of Kingston layers that addresses and the map are made from.
Usage: python 1_pull_kingston.py folder
Only layers meant for the public are read. Run it once a season, not on a timer.
"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'YourKingston/1.0 (community site; yourcommunitydashboard@gmail.com)'}
H = 'https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/'
P = 'https://utility.arcgis.com/usrsvcs/servers/'
L = {  # name: (layer, fields)
 'addr': (P + 'd76e1fe447e84cb1983c76e1cb9dadb4/rest/services/Planning/Civic_Address_Point_Public/FeatureServer/0', 'ADDRESS_NUMBER,STREET,UNIT_TYPE,GARBAGE_DAY,RECYCLING_DAY,ELECTORAL_DISTRICT_NAME,NEIGHBOURHOOD,COLLECTION_TYPE'),
 'yard': (H + 'Yard_Waste_Collection_Areas/FeatureServer/0', 'SERVICE_AREA_NAME,Brush_Dates,Leaves_Dates'),
 'wastearea': (H + 'Waste_Collection_Area/FeatureServer/2', 'SERVICE_AREA_NAME,PICKUP'),
 'plow': (H + 'Road_Snow_Plow_Routes/FeatureServer/0', 'STREET_BELL_LOWER,STREET_CP,PLOW_PRIORITY,GIS_CLASS,ENG_CLASS,ORN_CLASS'),
 'former': (H + 'FormerMunicipalBoundaries/FeatureServer/0', 'ALIAS'),
 'parks': (H + 'Parks/FeatureServer/0', '*'),
 'water': (H + 'Waterbody/FeatureServer/0', 'GIS_CLASS_CODE'),
 'rinks': (H + 'Outdoor_Rinks_Public/FeatureServer/0', 'Name,Description,Type'),
 'tags': (H + 'Garbage_Bag_Tag_Puchase_Locations_Noneditable_layer/FeatureServer/0', 'STREET_NUM,STREET_NAME,NOTES'),
 'util': (H + 'Utilities_Kingston_Service_Area_Locator_WFL1/FeatureServer/0', 'Service_Type'),
 'work': (P + '3669e66d5a194216b7134009e6d99515/rest/services/CapitalProjects/CapitalProjects_v2/FeatureServer/1', '*'),
}
def get(u):
    for i in range(3):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
            if 'error' in d: raise RuntimeError(d['error'])
            return d
        except Exception as e:
            if i == 2: raise
            time.sleep(4)
for name, (u, fields) in L.items():
    n = get(u + '/query?where=1%3D1&returnCountOnly=true&f=json')['count']; out = []
    oid = next(f['name'] for f in get(u + '?f=json')['fields'] if f['type'] == 'esriFieldTypeOID')
    while len(out) < n:
        q = dict(where='1=1', outFields=fields, outSR=4326, geometryPrecision=5, orderByFields=oid, resultOffset=len(out), resultRecordCount=2000, f='geojson')
        fs = get(u + '/query?' + urllib.parse.urlencode(q)).get('features', [])
        if not fs: break
        out += fs; time.sleep(.5)
    json.dump(out, open(OUT / (name + '.json'), 'w')); print(name, len(out), 'of', n)
