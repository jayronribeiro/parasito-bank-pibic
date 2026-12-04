#Converte os formatos de anotação das caixas delimitadoras entre as bases e ferramentas de treino (1.3, 4.1)."""



#=++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

from typing import Any, Dict
from functools import wraps
import json
from copy import deepcopy




TO_EXTRACT = ['categories', 'images', 'annotations']
dict_extraido = {}

def validator(func):

    @wraps(func)
    def checker(*args, **kwargs):
        if not coco or not isinstance(coco, Dict):
            return {}

        return func(*args, **kwargs)

    return checker



@validator
def _extator_classes(classes: Dict[int, Any] = None) -> Dict[int, str]:
    temp_json = {}
    i = 1

    for key in classes:
        temp_json[i] = key['name']
        i += 1
    
    
    return temp_json
    

@validator
def _extrator_annotations(annotations: Dict[str, Any] = None, classes : Dict[int, str] = None) -> Dict[str, Any]:

    temp_json = {}
    copy_json = deepcopy(annotations)
    i = 1


    for annot in copy_json:
        annot['classe']   = annot.pop('category_id')
        annot['classe']   = classes.get(annot['classe']+1)
        del annot['id']
        annot['image_id'] = annot['image_id'] + 1
        temp_json[i]      = annot
        i+=1

    return temp_json



@validator
def _extrator_images(images : Dict[str, Any] = None)->Dict[str, int]:
    temp_json = {}
    copy_json = deepcopy(images)

    i = 1
    print(images[0].keys())

    for annot in copy_json:
        del annot['id']
        del annot['file_name']
        temp_json[i] = annot
        i+=1

    return temp_json



@validator
def extrator_COCO(coco : Dict[str, Any] = None) -> Dict[str, Any]:

    if not (TO_EXTRACT[0] and TO_EXTRACT[1] and TO_EXTRACT[2]) in coco.keys(): return {}

    temp_json = {}

    for e in TO_EXTRACT:
        for i in coco.keys():

            if i =='categories' and e == 'categories':
                if classes:=_extator_classes(coco[i]): temp_json[e] = classes
            
            elif i == 'images' and e == 'images':
                print('valor i', i, 'valor de e', e)

                if images:=_extrator_images(coco[i]): 
                    temp_json[e] = images

            elif i == 'annotations' and e == 'annotations' and 'images' in temp_json :
                if annotations:=_extrator_annotations(coco[i], temp_json['categories']): temp_json[e] = annotations

    print(temp_json)     




coco = {
    "info": {
        "year": "2024",
        "version": "1.00",
        "description": "ParasitoBank",
        "contributor": {
            "Jader Alejando Munoz": "https://orcid.org/0009-0001-9428-4192",
            "Luis Reinel Vasquez": "https://orcid.org/0000-0003-3538-6313",
            "Rubiel Vargas Canas": "https://orcid.org/0000-0003-1548-942X"
        }
    },
    "licenses": {
        "name": "Attribution 4.0 International License",
        "url": "https://creativecommons.org/licenses/by/4.0/"
    },
    "images": [
        {
            "id": 1,
            "file_name": "parasiteField1.jpg",
            "width": 2168,
            "height": 2035
        },
        {
            "id": 2,
            "file_name": "parasiteField2.jpg",
            "width": 2067,
            "height": 2106
        },
        {
            "id": 3,
            "file_name": "parasiteField3.jpg",
            "width": 2088,
            "height": 2100
        },
        {
            "id": 4,
            "file_name": "parasiteField4.jpg",
            "width": 2103,
            "height": 2111
        },
        {
            "id": 5,
            "file_name": "parasiteField5.jpg",
            "width": 2116,
            "height": 2072
        },
        {
            "id": 6,
            "file_name": "parasiteField6.jpg",
            "width": 2116,
            "height": 2076
        },
        {
            "id": 7,
            "file_name": "parasiteField7.jpg",
            "width": 2117,
            "height": 2120
        },
        {
            "id": 8,
            "file_name": "parasiteField8.jpg",
            "width": 2114,
            "height": 2089
        },
        {
            "id": 9,
            "file_name": "parasiteField9.jpg",
            "width": 2123,
            "height": 2131
        },
        {
            "id": 10,
            "file_name": "parasiteField10.jpg",
            "width": 2129,
            "height": 2133
        },
        {
            "id": 11,
            "file_name": "parasiteField11.jpg",
            "width": 2101,
            "height": 2113
        },
        {
            "id": 12,
            "file_name": "parasiteField12.jpg",
            "width": 2116,
            "height": 2023
        },
        {
            "id": 13,
            "file_name": "parasiteField13.jpg",
            "width": 2114,
            "height": 2098
        },
        {
            "id": 14,
            "file_name": "parasiteField14.jpg",
            "width": 2102,
            "height": 2124
        },
        {
            "id": 15,
            "file_name": "parasiteField15.jpg",
            "width": 2123,
            "height": 2128
        },
        {
            "id": 16,
            "file_name": "parasiteField16.jpg",
            "width": 2109,
            "height": 2092
        },
        {
            "id": 17,
            "file_name": "parasiteField17.jpg",
            "width": 2116,
            "height": 2121
        },
        {
            "id": 18,
            "file_name": "parasiteField18.jpg",
            "width": 2101,
            "height": 2128
        },
        {
            "id": 19,
            "file_name": "parasiteField19.jpg",
            "width": 2135,
            "height": 2070
        },
        {
            "id": 20,
            "file_name": "parasiteField20.jpg",
            "width": 2113,
            "height": 2116
        },
        {
            "id": 21,
            "file_name": "parasiteField21.jpg",
            "width": 2111,
            "height": 2129
        },
        {
            "id": 22,
            "file_name": "parasiteField22.jpg",
            "width": 2183,
            "height": 2201
        },
        {
            "id": 23,
            "file_name": "parasiteField23.jpg",
            "width": 2107,
            "height": 2131
        },
        {
            "id": 24,
            "file_name": "parasiteField24.jpg",
            "width": 2099,
            "height": 2122
        },
        {
            "id": 25,
            "file_name": "parasiteField25.jpg",
            "width": 2139,
            "height": 2114
        },
        {
            "id": 26,
            "file_name": "parasiteField26.jpg",
            "width": 2137,
            "height": 2150
        },
        {
            "id": 27,
            "file_name": "parasiteField27.jpg",
            "width": 2131,
            "height": 2116
        },
        {
            "id": 28,
            "file_name": "parasiteField28.jpg",
            "width": 2138,
            "height": 2104
        },
        {
            "id": 29,
            "file_name": "parasiteField29.jpg",
            "width": 2169,
            "height": 2186
        },
        {
            "id": 30,
            "file_name": "parasiteField30.jpg",
            "width": 2152,
            "height": 2163
        },
        {
            "id": 31,
            "file_name": "parasiteField31.jpg",
            "width": 2087,
            "height": 2081
        },
        {
            "id": 32,
            "file_name": "parasiteField32.jpg",
            "width": 2096,
            "height": 2101
        },
        {
            "id": 33,
            "file_name": "parasiteField33.jpg",
            "width": 2362,
            "height": 2095
        },
        {
            "id": 34,
            "file_name": "parasiteField34.jpg",
            "width": 2104,
            "height": 2102
        },
        {
            "id": 35,
            "file_name": "parasiteField35.jpg",
            "width": 2431,
            "height": 2110
        },
        {
            "id": 36,
            "file_name": "parasiteField36.jpg",
            "width": 2150,
            "height": 2120
        },
        {
            "id": 37,
            "file_name": "parasiteField37.jpg",
            "width": 2306,
            "height": 2157
        },
        {
            "id": 38,
            "file_name": "parasiteField38.jpg",
            "width": 2140,
            "height": 2084
        },
        {
            "id": 39,
            "file_name": "parasiteField39.jpg",
            "width": 2112,
            "height": 1987
        },
        {
            "id": 40,
            "file_name": "parasiteField40.jpg",
            "width": 2210,
            "height": 2139
        },
        {
            "id": 41,
            "file_name": "parasiteField41.jpg",
            "width": 2154,
            "height": 2149
        },
        {
            "id": 42,
            "file_name": "parasiteField42.jpg",
            "width": 2140,
            "height": 2157
        },
        {
            "id": 43,
            "file_name": "parasiteField43.jpg",
            "width": 2121,
            "height": 2140
        },
        {
            "id": 44,
            "file_name": "parasiteField44.jpg",
            "width": 2235,
            "height": 2098
        },
        {
            "id": 45,
            "file_name": "parasiteField45.jpg",
            "width": 2169,
            "height": 2164
        },
        {
            "id": 46,
            "file_name": "parasiteField46.jpg",
            "width": 2150,
            "height": 2111
        },
        {
            "id": 47,
            "file_name": "parasiteField47.jpg",
            "width": 2143,
            "height": 2152
        },
        {
            "id": 48,
            "file_name": "parasiteField48.jpg",
            "width": 2125,
            "height": 2132
        },
        {
            "id": 49,
            "file_name": "parasiteField49.jpg",
            "width": 2159,
            "height": 2172
        },
        {
            "id": 50,
            "file_name": "parasiteField50.jpg",
            "width": 2160,
            "height": 2151
        },
        {
            "id": 51,
            "file_name": "parasiteField51.jpg",
            "width": 2151,
            "height": 2109
        },
        {
            "id": 52,
            "file_name": "parasiteField52.jpg",
            "width": 4246,
            "height": 4239
        },
        {
            "id": 53,
            "file_name": "parasiteField53.jpg",
            "width": 2119,
            "height": 2125
        },
        {
            "id": 54,
            "file_name": "parasiteField54.jpg",
            "width": 2135,
            "height": 2149
        },
        {
            "id": 55,
            "file_name": "parasiteField55.jpg",
            "width": 2221,
            "height": 2059
        },
        {
            "id": 56,
            "file_name": "parasiteField56.jpg",
            "width": 2138,
            "height": 2144
        },
        {
            "id": 57,
            "file_name": "parasiteField57.jpg",
            "width": 2133,
            "height": 2132
        },
        {
            "id": 58,
            "file_name": "parasiteField58.jpg",
            "width": 2140,
            "height": 2124
        },
        {
            "id": 59,
            "file_name": "parasiteField59.jpg",
            "width": 2137,
            "height": 2139
        },
        {
            "id": 60,
            "file_name": "parasiteField60.jpg",
            "width": 2108,
            "height": 2113
        },
        {
            "id": 61,
            "file_name": "parasiteField61.jpg",
            "width": 2118,
            "height": 2131
        },
        {
            "id": 62,
            "file_name": "parasiteField62.jpg",
            "width": 2145,
            "height": 2126
        },
        {
            "id": 63,
            "file_name": "parasiteField63.jpg",
            "width": 2136,
            "height": 2133
        },
        {
            "id": 64,
            "file_name": "parasiteField64.jpg",
            "width": 2139,
            "height": 2134
        },
        {
            "id": 65,
            "file_name": "parasiteField65.jpg",
            "width": 2130,
            "height": 2140
        },
        {
            "id": 66,
            "file_name": "parasiteField66.jpg",
            "width": 2147,
            "height": 2156
        },
        {
            "id": 67,
            "file_name": "parasiteField67.jpg",
            "width": 2139,
            "height": 2134
        },
        {
            "id": 68,
            "file_name": "parasiteField68.jpg",
            "width": 2149,
            "height": 2063
        },
        {
            "id": 69,
            "file_name": "parasiteField69.jpg",
            "width": 2130,
            "height": 2136
        },
        {
            "id": 70,
            "file_name": "parasiteField70.jpg",
            "width": 2152,
            "height": 2161
        },
        {
            "id": 71,
            "file_name": "parasiteField71.jpg",
            "width": 2162,
            "height": 2159
        },
        {
            "id": 72,
            "file_name": "parasiteField72.jpg",
            "width": 2167,
            "height": 2106
        },
        {
            "id": 73,
            "file_name": "parasiteField73.jpg",
            "width": 2170,
            "height": 2155
        },
        {
            "id": 74,
            "file_name": "parasiteField74.jpg",
            "width": 2176,
            "height": 2191
        },
        {
            "id": 75,
            "file_name": "parasiteField75.jpg",
            "width": 2119,
            "height": 2139
        },
        {
            "id": 76,
            "file_name": "parasiteField76.jpg",
            "width": 2165,
            "height": 2117
        },
        {
            "id": 77,
            "file_name": "parasiteField77.jpg",
            "width": 2149,
            "height": 2139
        },
        {
            "id": 78,
            "file_name": "parasiteField78.jpg",
            "width": 2171,
            "height": 2169
        },
        {
            "id": 79,
            "file_name": "parasiteField79.jpg",
            "width": 2161,
            "height": 2134
        },
        {
            "id": 80,
            "file_name": "parasiteField80.jpg",
            "width": 2170,
            "height": 2108
        },
        {
            "id": 81,
            "file_name": "parasiteField81.jpg",
            "width": 2166,
            "height": 2136
        },
        {
            "id": 82,
            "file_name": "parasiteField82.jpg",
            "width": 2019,
            "height": 2158
        },
        {
            "id": 83,
            "file_name": "parasiteField83.jpg",
            "width": 2119,
            "height": 2132
        },
        {
            "id": 84,
            "file_name": "parasiteField84.jpg",
            "width": 2139,
            "height": 2076
        },
        {
            "id": 85,
            "file_name": "parasiteField85.jpg",
            "width": 2139,
            "height": 2112
        },
        {
            "id": 86,
            "file_name": "parasiteField86.jpg",
            "width": 2117,
            "height": 2134
        },
        {
            "id": 87,
            "file_name": "parasiteField87.jpg",
            "width": 2139,
            "height": 2082
        },
        {
            "id": 88,
            "file_name": "parasiteField88.jpg",
            "width": 2133,
            "height": 2069
        },
        {
            "id": 89,
            "file_name": "parasiteField89.jpg",
            "width": 2129,
            "height": 2135
        },
        {
            "id": 90,
            "file_name": "parasiteField90.jpg",
            "width": 2129,
            "height": 2073
        },
        {
            "id": 91,
            "file_name": "parasiteField91.jpg",
            "width": 2138,
            "height": 2140
        },
        {
            "id": 92,
            "file_name": "parasiteField92.jpg",
            "width": 2134,
            "height": 2134
        },
        {
            "id": 93,
            "file_name": "parasiteField93.jpg",
            "width": 2114,
            "height": 2098
        },
        {
            "id": 94,
            "file_name": "parasiteField94.jpg",
            "width": 2119,
            "height": 2117
        },
        {
            "id": 95,
            "file_name": "parasiteField95.jpg",
            "width": 2085,
            "height": 2086
        },
        {
            "id": 96,
            "file_name": "parasiteField96.jpg",
            "width": 2138,
            "height": 2140
        },
        {
            "id": 97,
            "file_name": "parasiteField97.jpg",
            "width": 2091,
            "height": 2150
        },
        {
            "id": 98,
            "file_name": "parasiteField98.jpg",
            "width": 2134,
            "height": 2117
        },
        {
            "id": 99,
            "file_name": "parasiteField99.jpg",
            "width": 2144,
            "height": 2144
        },
        {
            "id": 100,
            "file_name": "parasiteField100.jpg",
            "width": 2126,
            "height": 2124
        },
        {
            "id": 101,
            "file_name": "parasiteField101.jpg",
            "width": 2107,
            "height": 2103
        },
        {
            "id": 102,
            "file_name": "parasiteField102.jpg",
            "width": 2126,
            "height": 2129
        },
        {
            "id": 103,
            "file_name": "parasiteField103.jpg",
            "width": 2120,
            "height": 2119
        },
        {
            "id": 104,
            "file_name": "parasiteField104.jpg",
            "width": 2145,
            "height": 2163
        },
        {
            "id": 105,
            "file_name": "parasiteField105.jpg",
            "width": 2118,
            "height": 2136
        },
        {
            "id": 106,
            "file_name": "parasiteField106.jpg",
            "width": 2119,
            "height": 2111
        },
        {
            "id": 107,
            "file_name": "parasiteField107.jpg",
            "width": 2129,
            "height": 2124
        },
        {
            "id": 108,
            "file_name": "parasiteField108.jpg",
            "width": 2152,
            "height": 2157
        },
        {
            "id": 109,
            "file_name": "parasiteField109.jpg",
            "width": 2122,
            "height": 2146
        },
        {
            "id": 110,
            "file_name": "parasiteField110.jpg",
            "width": 2259,
            "height": 2124
        },
        {
            "id": 111,
            "file_name": "parasiteField111.jpg",
            "width": 2110,
            "height": 2116
        },
        {
            "id": 112,
            "file_name": "parasiteField112.jpg",
            "width": 2107,
            "height": 2114
        },
        {
            "id": 113,
            "file_name": "parasiteField113.jpg",
            "width": 2112,
            "height": 2131
        },
        {
            "id": 114,
            "file_name": "parasiteField114.jpg",
            "width": 2112,
            "height": 2136
        },
        {
            "id": 115,
            "file_name": "parasiteField115.jpg",
            "width": 2144,
            "height": 2169
        },
        {
            "id": 116,
            "file_name": "parasiteField116.jpg",
            "width": 2178,
            "height": 2226
        },
        {
            "id": 117,
            "file_name": "parasiteField117.jpg",
            "width": 2161,
            "height": 2199
        },
        {
            "id": 118,
            "file_name": "parasiteField118.jpg",
            "width": 2106,
            "height": 2142
        },
        {
            "id": 119,
            "file_name": "parasiteField119.jpg",
            "width": 2117,
            "height": 2143
        },
        {
            "id": 120,
            "file_name": "parasiteField120.jpg",
            "width": 2137,
            "height": 2177
        },
        {
            "id": 121,
            "file_name": "parasiteField121.jpg",
            "width": 2179,
            "height": 2096
        },
        {
            "id": 122,
            "file_name": "parasiteField122.jpg",
            "width": 2161,
            "height": 2083
        },
        {
            "id": 123,
            "file_name": "parasiteField123.jpg",
            "width": 2207,
            "height": 2139
        },
        {
            "id": 124,
            "file_name": "parasiteField124.jpg",
            "width": 2178,
            "height": 2191
        },
        {
            "id": 125,
            "file_name": "parasiteField125.jpg",
            "width": 2427,
            "height": 2085
        },
        {
            "id": 126,
            "file_name": "parasiteField126.jpg",
            "width": 2385,
            "height": 2075
        },
        {
            "id": 127,
            "file_name": "parasiteField127.jpg",
            "width": 2457,
            "height": 2211
        },
        {
            "id": 128,
            "file_name": "parasiteField128.jpg",
            "width": 2324,
            "height": 2083
        },
        {
            "id": 129,
            "file_name": "parasiteField129.jpg",
            "width": 2128,
            "height": 2153
        },
        {
            "id": 130,
            "file_name": "parasiteField130.jpg",
            "width": 2250,
            "height": 2087
        },
        {
            "id": 131,
            "file_name": "parasiteField131.jpg",
            "width": 2280,
            "height": 2121
        },
        {
            "id": 132,
            "file_name": "parasiteField132.jpg",
            "width": 2432,
            "height": 2099
        },
        {
            "id": 133,
            "file_name": "parasiteField133.jpg",
            "width": 2378,
            "height": 2196
        },
        {
            "id": 134,
            "file_name": "parasiteField134.jpg",
            "width": 2305,
            "height": 2095
        },
        {
            "id": 135,
            "file_name": "parasiteField135.jpg",
            "width": 2405,
            "height": 2216
        },
        {
            "id": 136,
            "file_name": "parasiteField136.jpg",
            "width": 2436,
            "height": 2231
        },
        {
            "id": 137,
            "file_name": "parasiteField137.jpg",
            "width": 2476,
            "height": 2097
        },
        {
            "id": 138,
            "file_name": "parasiteField138.jpg",
            "width": 2068,
            "height": 2047
        },
        {
            "id": 139,
            "file_name": "parasiteField139.jpg",
            "width": 2449,
            "height": 2174
        },
        {
            "id": 140,
            "file_name": "parasiteField140.jpg",
            "width": 2310,
            "height": 2194
        },
        {
            "id": 141,
            "file_name": "parasiteField141.jpg",
            "width": 2339,
            "height": 2078
        },
        {
            "id": 142,
            "file_name": "parasiteField142.jpg",
            "width": 2080,
            "height": 2078
        },
        {
            "id": 143,
            "file_name": "parasiteField143.jpg",
            "width": 2273,
            "height": 2103
        },
        {
            "id": 144,
            "file_name": "parasiteField144.jpg",
            "width": 2091,
            "height": 2087
        },
        {
            "id": 145,
            "file_name": "parasiteField145.jpg",
            "width": 2389,
            "height": 2137
        },
        {
            "id": 146,
            "file_name": "parasiteField146.jpg",
            "width": 2161,
            "height": 2096
        },
        {
            "id": 147,
            "file_name": "parasiteField147.jpg",
            "width": 2387,
            "height": 2083
        },
        {
            "id": 148,
            "file_name": "parasiteField148.jpg",
            "width": 2196,
            "height": 2098
        },
        {
            "id": 149,
            "file_name": "parasiteField149.jpg",
            "width": 2099,
            "height": 2112
        },
        {
            "id": 150,
            "file_name": "parasiteField150.jpg",
            "width": 2080,
            "height": 2077
        },
        {
            "id": 151,
            "file_name": "parasiteField151.jpg",
            "width": 2219,
            "height": 2202
        },
        {
            "id": 152,
            "file_name": "parasiteField152.jpg",
            "width": 2166,
            "height": 2171
        },
        {
            "id": 153,
            "file_name": "parasiteField153.jpg",
            "width": 2089,
            "height": 2092
        },
        {
            "id": 154,
            "file_name": "parasiteField154.jpg",
            "width": 2086,
            "height": 2091
        },
        {
            "id": 155,
            "file_name": "parasiteField155.jpg",
            "width": 2098,
            "height": 2094
        },
        {
            "id": 156,
            "file_name": "parasiteField156.jpg",
            "width": 2087,
            "height": 2093
        },
        {
            "id": 157,
            "file_name": "parasiteField157.jpg",
            "width": 2092,
            "height": 2099
        },
        {
            "id": 158,
            "file_name": "parasiteField158.jpg",
            "width": 2098,
            "height": 2097
        },
        {
            "id": 159,
            "file_name": "parasiteField159.jpg",
            "width": 2093,
            "height": 2088
        },
        {
            "id": 160,
            "file_name": "parasiteField160.jpg",
            "width": 2236,
            "height": 2236
        },
        {
            "id": 161,
            "file_name": "parasiteField161.jpg",
            "width": 2161,
            "height": 2133
        },
        {
            "id": 162,
            "file_name": "parasiteField162.jpg",
            "width": 2171,
            "height": 2132
        },
        {
            "id": 163,
            "file_name": "parasiteField163.jpg",
            "width": 2110,
            "height": 2140
        },
        {
            "id": 164,
            "file_name": "parasiteField164.jpg",
            "width": 2114,
            "height": 2130
        },
        {
            "id": 165,
            "file_name": "parasiteField165.jpg",
            "width": 2123,
            "height": 2119
        },
        {
            "id": 166,
            "file_name": "parasiteField166.jpg",
            "width": 2118,
            "height": 2124
        },
        {
            "id": 167,
            "file_name": "parasiteField167.jpg",
            "width": 2137,
            "height": 2116
        },
        {
            "id": 168,
            "file_name": "parasiteField168.jpg",
            "width": 2151,
            "height": 2152
        },
        {
            "id": 169,
            "file_name": "parasiteField169.jpg",
            "width": 2119,
            "height": 2101
        },
        {
            "id": 170,
            "file_name": "parasiteField170.jpg",
            "width": 2131,
            "height": 2130
        },
        {
            "id": 171,
            "file_name": "parasiteField171.jpg",
            "width": 2149,
            "height": 2172
        },
        {
            "id": 172,
            "file_name": "parasiteField172.jpg",
            "width": 2182,
            "height": 2181
        },
        {
            "id": 173,
            "file_name": "parasiteField173.jpg",
            "width": 2146,
            "height": 2168
        },
        {
            "id": 174,
            "file_name": "parasiteField174.jpg",
            "width": 2133,
            "height": 2134
        },
        {
            "id": 175,
            "file_name": "parasiteField175.jpg",
            "width": 2139,
            "height": 2169
        },
        {
            "id": 176,
            "file_name": "parasiteField176.jpg",
            "width": 2153,
            "height": 2156
        },
        {
            "id": 177,
            "file_name": "parasiteField177.jpg",
            "width": 2169,
            "height": 2190
        },
        {
            "id": 178,
            "file_name": "parasiteField178.jpg",
            "width": 2139,
            "height": 2129
        },
        {
            "id": 179,
            "file_name": "parasiteField179.jpg",
            "width": 2119,
            "height": 2114
        },
        {
            "id": 180,
            "file_name": "parasiteField180.jpg",
            "width": 2202,
            "height": 2143
        },
        {
            "id": 181,
            "file_name": "parasiteField181.jpg",
            "width": 2150,
            "height": 2142
        },
        {
            "id": 182,
            "file_name": "parasiteField182.jpg",
            "width": 2128,
            "height": 2120
        },
        {
            "id": 183,
            "file_name": "parasiteField183.jpg",
            "width": 2126,
            "height": 2139
        },
        {
            "id": 184,
            "file_name": "parasiteField184.jpg",
            "width": 2183,
            "height": 2111
        },
        {
            "id": 185,
            "file_name": "parasiteField185.jpg",
            "width": 2108,
            "height": 2110
        },
        {
            "id": 186,
            "file_name": "parasiteField186.jpg",
            "width": 2242,
            "height": 2207
        },
        {
            "id": 187,
            "file_name": "parasiteField187.jpg",
            "width": 2237,
            "height": 2201
        },
        {
            "id": 188,
            "file_name": "parasiteField188.jpg",
            "width": 2135,
            "height": 2112
        },
        {
            "id": 189,
            "file_name": "parasiteField189.jpg",
            "width": 2124,
            "height": 2102
        },
        {
            "id": 190,
            "file_name": "parasiteField190.jpg",
            "width": 2139,
            "height": 2126
        },
        {
            "id": 191,
            "file_name": "parasiteField191.jpg",
            "width": 2139,
            "height": 2147
        },
        {
            "id": 192,
            "file_name": "parasiteField192.jpg",
            "width": 2127,
            "height": 2134
        },
        {
            "id": 193,
            "file_name": "parasiteField193.jpg",
            "width": 2198,
            "height": 2152
        },
        {
            "id": 194,
            "file_name": "parasiteField194.jpg",
            "width": 2171,
            "height": 2145
        },
        {
            "id": 195,
            "file_name": "parasiteField195.jpg",
            "width": 2126,
            "height": 2115
        },
        {
            "id": 196,
            "file_name": "parasiteField196.jpg",
            "width": 2143,
            "height": 2145
        },
        {
            "id": 197,
            "file_name": "parasiteField197.jpg",
            "width": 2099,
            "height": 2091
        },
        {
            "id": 198,
            "file_name": "parasiteField198.jpg",
            "width": 2117,
            "height": 2116
        },
        {
            "id": 199,
            "file_name": "parasiteField199.jpg",
            "width": 2147,
            "height": 2123
        },
        {
            "id": 200,
            "file_name": "parasiteField200.jpg",
            "width": 2130,
            "height": 2105
        },
        {
            "id": 201,
            "file_name": "parasiteField201.jpg",
            "width": 2155,
            "height": 2114
        },
        {
            "id": 202,
            "file_name": "parasiteField202.jpg",
            "width": 2156,
            "height": 2118
        },
        {
            "id": 203,
            "file_name": "parasiteField203.jpg",
            "width": 2116,
            "height": 2142
        },
        {
            "id": 204,
            "file_name": "parasiteField204.jpg",
            "width": 2094,
            "height": 2154
        },
        {
            "id": 205,
            "file_name": "parasiteField205.jpg",
            "width": 2134,
            "height": 2115
        },
        {
            "id": 206,
            "file_name": "parasiteField206.jpg",
            "width": 2165,
            "height": 2134
        },
        {
            "id": 207,
            "file_name": "parasiteField207.jpg",
            "width": 2120,
            "height": 2099
        },
        {
            "id": 208,
            "file_name": "parasiteField208.jpg",
            "width": 2098,
            "height": 2088
        },
        {
            "id": 209,
            "file_name": "parasiteField209.jpg",
            "width": 2097,
            "height": 2092
        },
        {
            "id": 210,
            "file_name": "parasiteField210.jpg",
            "width": 2098,
            "height": 2087
        },
        {
            "id": 211,
            "file_name": "parasiteField211.jpg",
            "width": 2106,
            "height": 2088
        },
        {
            "id": 212,
            "file_name": "parasiteField212.jpg",
            "width": 2118,
            "height": 2109
        },
        {
            "id": 213,
            "file_name": "parasiteField213.jpg",
            "width": 2103,
            "height": 2111
        },
        {
            "id": 214,
            "file_name": "parasiteField214.jpg",
            "width": 2105,
            "height": 2085
        },
        {
            "id": 215,
            "file_name": "parasiteField215.jpg",
            "width": 2099,
            "height": 2113
        },
        {
            "id": 216,
            "file_name": "parasiteField216.jpg",
            "width": 2113,
            "height": 2097
        },
        {
            "id": 217,
            "file_name": "parasiteField217.jpg",
            "width": 2106,
            "height": 2099
        },
        {
            "id": 218,
            "file_name": "parasiteField218.jpg",
            "width": 2129,
            "height": 2120
        },
        {
            "id": 219,
            "file_name": "parasiteField219.jpg",
            "width": 2124,
            "height": 2109
        },
        {
            "id": 220,
            "file_name": "parasiteField220.jpg",
            "width": 2115,
            "height": 2111
        },
        {
            "id": 221,
            "file_name": "parasiteField221.jpg",
            "width": 2139,
            "height": 2129
        },
        {
            "id": 222,
            "file_name": "parasiteField222.jpg",
            "width": 2112,
            "height": 2094
        },
        {
            "id": 223,
            "file_name": "parasiteField223.jpg",
            "width": 2135,
            "height": 2121
        },
        {
            "id": 224,
            "file_name": "parasiteField224.jpg",
            "width": 2119,
            "height": 2107
        },
        {
            "id": 225,
            "file_name": "parasiteField225.jpg",
            "width": 2115,
            "height": 2104
        },
        {
            "id": 226,
            "file_name": "parasiteField226.jpg",
            "width": 2091,
            "height": 2083
        },
        {
            "id": 227,
            "file_name": "parasiteField227.jpg",
            "width": 2129,
            "height": 2104
        },
        {
            "id": 228,
            "file_name": "parasiteField228.jpg",
            "width": 2116,
            "height": 2098
        },
        {
            "id": 229,
            "file_name": "parasiteField229.jpg",
            "width": 2103,
            "height": 2095
        },
        {
            "id": 230,
            "file_name": "parasiteField230.jpg",
            "width": 2116,
            "height": 2095
        },
        {
            "id": 231,
            "file_name": "parasiteField231.jpg",
            "width": 2121,
            "height": 2116
        },
        {
            "id": 232,
            "file_name": "parasiteField232.jpg",
            "width": 2103,
            "height": 2087
        },
        {
            "id": 233,
            "file_name": "parasiteField233.jpg",
            "width": 2115,
            "height": 2094
        },
        {
            "id": 234,
            "file_name": "parasiteField234.jpg",
            "width": 2127,
            "height": 2104
        },
        {
            "id": 235,
            "file_name": "parasiteField235.jpg",
            "width": 2116,
            "height": 2098
        },
        {
            "id": 236,
            "file_name": "parasiteField236.jpg",
            "width": 2078,
            "height": 2115
        },
        {
            "id": 237,
            "file_name": "parasiteField237.jpg",
            "width": 2109,
            "height": 2091
        },
        {
            "id": 238,
            "file_name": "parasiteField238.jpg",
            "width": 2106,
            "height": 2088
        },
        {
            "id": 239,
            "file_name": "parasiteField239.jpg",
            "width": 2107,
            "height": 2090
        },
        {
            "id": 240,
            "file_name": "parasiteField240.jpg",
            "width": 2087,
            "height": 2085
        },
        {
            "id": 241,
            "file_name": "parasiteField241.jpg",
            "width": 2094,
            "height": 2100
        },
        {
            "id": 242,
            "file_name": "parasiteField242.jpg",
            "width": 2110,
            "height": 2094
        },
        {
            "id": 243,
            "file_name": "parasiteField243.jpg",
            "width": 2211,
            "height": 2200
        },
        {
            "id": 244,
            "file_name": "parasiteField244.jpg",
            "width": 2105,
            "height": 2104
        },
        {
            "id": 245,
            "file_name": "parasiteField245.jpg",
            "width": 2106,
            "height": 2101
        },
        {
            "id": 246,
            "file_name": "parasiteField246.jpg",
            "width": 2106,
            "height": 2090
        },
        {
            "id": 247,
            "file_name": "parasiteField247.jpg",
            "width": 2103,
            "height": 2087
        },
        {
            "id": 248,
            "file_name": "parasiteField248.jpg",
            "width": 2133,
            "height": 2113
        },
        {
            "id": 249,
            "file_name": "parasiteField249.jpg",
            "width": 2113,
            "height": 2108
        },
        {
            "id": 250,
            "file_name": "parasiteField250.jpg",
            "width": 2088,
            "height": 2077
        },
        {
            "id": 251,
            "file_name": "parasiteField251.jpg",
            "width": 2101,
            "height": 2087
        },
        {
            "id": 252,
            "file_name": "parasiteField252.jpg",
            "width": 2094,
            "height": 2088
        },
        {
            "id": 253,
            "file_name": "parasiteField253.jpg",
            "width": 2095,
            "height": 2085
        },
        {
            "id": 254,
            "file_name": "parasiteField254.jpg",
            "width": 2100,
            "height": 2094
        },
        {
            "id": 255,
            "file_name": "parasiteField255.jpg",
            "width": 2104,
            "height": 2088
        },
        {
            "id": 256,
            "file_name": "parasiteField256.jpg",
            "width": 2124,
            "height": 2102
        },
        {
            "id": 257,
            "file_name": "parasiteField257.jpg",
            "width": 2133,
            "height": 2102
        },
        {
            "id": 258,
            "file_name": "parasiteField258.jpg",
            "width": 2128,
            "height": 2100
        },
        {
            "id": 259,
            "file_name": "parasiteField259.jpg",
            "width": 2116,
            "height": 2094
        },
        {
            "id": 260,
            "file_name": "parasiteField260.jpg",
            "width": 2109,
            "height": 2076
        },
        {
            "id": 261,
            "file_name": "parasiteField261.jpg",
            "width": 2097,
            "height": 2087
        },
        {
            "id": 262,
            "file_name": "parasiteField262.jpg",
            "width": 2101,
            "height": 2086
        },
        {
            "id": 263,
            "file_name": "parasiteField263.jpg",
            "width": 2125,
            "height": 2107
        },
        {
            "id": 264,
            "file_name": "parasiteField264.jpg",
            "width": 2109,
            "height": 2095
        },
        {
            "id": 265,
            "file_name": "parasiteField265.jpg",
            "width": 2105,
            "height": 2088
        },
        {
            "id": 266,
            "file_name": "parasiteField266.jpg",
            "width": 2122,
            "height": 2101
        },
        {
            "id": 267,
            "file_name": "parasiteField267.jpg",
            "width": 2105,
            "height": 2089
        },
        {
            "id": 268,
            "file_name": "parasiteField268.jpg",
            "width": 2100,
            "height": 2090
        },
        {
            "id": 269,
            "file_name": "parasiteField269.jpg",
            "width": 2103,
            "height": 2090
        },
        {
            "id": 270,
            "file_name": "parasiteField270.jpg",
            "width": 2098,
            "height": 2083
        },
        {
            "id": 271,
            "file_name": "parasiteField271.jpg",
            "width": 2119,
            "height": 2099
        },
        {
            "id": 272,
            "file_name": "parasiteField272.jpg",
            "width": 2099,
            "height": 2094
        },
        {
            "id": 273,
            "file_name": "parasiteField273.jpg",
            "width": 2119,
            "height": 2101
        },
        {
            "id": 274,
            "file_name": "parasiteField274.jpg",
            "width": 2122,
            "height": 2111
        },
        {
            "id": 275,
            "file_name": "parasiteField275.jpg",
            "width": 2108,
            "height": 2103
        },
        {
            "id": 276,
            "file_name": "parasiteField276.jpg",
            "width": 2129,
            "height": 2107
        },
        {
            "id": 277,
            "file_name": "parasiteField277.jpg",
            "width": 2111,
            "height": 2094
        },
        {
            "id": 278,
            "file_name": "parasiteField278.jpg",
            "width": 2118,
            "height": 2096
        },
        {
            "id": 279,
            "file_name": "parasiteField279.jpg",
            "width": 2114,
            "height": 2109
        },
        {
            "id": 280,
            "file_name": "parasiteField280.jpg",
            "width": 2081,
            "height": 2113
        },
        {
            "id": 281,
            "file_name": "parasiteField281.jpg",
            "width": 2115,
            "height": 2099
        },
        {
            "id": 282,
            "file_name": "parasiteField282.jpg",
            "width": 2102,
            "height": 2087
        },
        {
            "id": 283,
            "file_name": "parasiteField283.jpg",
            "width": 2183,
            "height": 2206
        },
        {
            "id": 284,
            "file_name": "parasiteField284.jpg",
            "width": 2103,
            "height": 2109
        },
        {
            "id": 285,
            "file_name": "parasiteField285.jpg",
            "width": 2110,
            "height": 2126
        },
        {
            "id": 286,
            "file_name": "parasiteField286.jpg",
            "width": 2191,
            "height": 2210
        },
        {
            "id": 287,
            "file_name": "parasiteField287.jpg",
            "width": 2092,
            "height": 2094
        },
        {
            "id": 288,
            "file_name": "parasiteField288.jpg",
            "width": 2119,
            "height": 2133
        },
        {
            "id": 289,
            "file_name": "parasiteField289.jpg",
            "width": 2109,
            "height": 2112
        },
        {
            "id": 290,
            "file_name": "parasiteField290.jpg",
            "width": 2138,
            "height": 2115
        },
        {
            "id": 291,
            "file_name": "parasiteField291.jpg",
            "width": 2089,
            "height": 2091
        },
        {
            "id": 292,
            "file_name": "parasiteField292.jpg",
            "width": 2112,
            "height": 2118
        },
        {
            "id": 293,
            "file_name": "parasiteField293.jpg",
            "width": 2101,
            "height": 2118
        },
        {
            "id": 294,
            "file_name": "parasiteField294.jpg",
            "width": 2102,
            "height": 2111
        },
        {
            "id": 295,
            "file_name": "parasiteField295.jpg",
            "width": 2194,
            "height": 2026
        },
        {
            "id": 296,
            "file_name": "parasiteField296.jpg",
            "width": 2151,
            "height": 2112
        },
        {
            "id": 297,
            "file_name": "parasiteField297.jpg",
            "width": 2109,
            "height": 2118
        },
        {
            "id": 298,
            "file_name": "parasiteField298.jpg",
            "width": 2119,
            "height": 2117
        },
        {
            "id": 299,
            "file_name": "parasiteField299.jpg",
            "width": 2110,
            "height": 2109
        },
        {
            "id": 300,
            "file_name": "parasiteField300.jpg",
            "width": 2103,
            "height": 2110
        },
        {
            "id": 301,
            "file_name": "parasiteField301.jpg",
            "width": 2129,
            "height": 2064
        },
        {
            "id": 302,
            "file_name": "parasiteField302.jpg",
            "width": 2091,
            "height": 2095
        },
        {
            "id": 303,
            "file_name": "parasiteField303.jpg",
            "width": 2185,
            "height": 2186
        },
        {
            "id": 304,
            "file_name": "parasiteField304.jpg",
            "width": 2081,
            "height": 2074
        },
        {
            "id": 305,
            "file_name": "parasiteField305.jpg",
            "width": 2093,
            "height": 2081
        },
        {
            "id": 306,
            "file_name": "parasiteField306.jpg",
            "width": 2096,
            "height": 2083
        },
        {
            "id": 307,
            "file_name": "parasiteField307.jpg",
            "width": 2104,
            "height": 2107
        },
        {
            "id": 308,
            "file_name": "parasiteField308.jpg",
            "width": 2111,
            "height": 2098
        },
        {
            "id": 309,
            "file_name": "parasiteField309.jpg",
            "width": 2143,
            "height": 1986
        },
        {
            "id": 310,
            "file_name": "parasiteField310.jpg",
            "width": 2096,
            "height": 2111
        },
        {
            "id": 311,
            "file_name": "parasiteField311.jpg",
            "width": 2140,
            "height": 1925
        },
        {
            "id": 312,
            "file_name": "parasiteField312.jpg",
            "width": 2134,
            "height": 1996
        },
        {
            "id": 313,
            "file_name": "parasiteField313.jpg",
            "width": 2121,
            "height": 2135
        },
        {
            "id": 314,
            "file_name": "parasiteField314.jpg",
            "width": 2105,
            "height": 2104
        },
        {
            "id": 315,
            "file_name": "parasiteField315.jpg",
            "width": 2122,
            "height": 2046
        },
        {
            "id": 316,
            "file_name": "parasiteField316.jpg",
            "width": 2107,
            "height": 2075
        },
        {
            "id": 317,
            "file_name": "parasiteField317.jpg",
            "width": 2050,
            "height": 2104
        },
        {
            "id": 318,
            "file_name": "parasiteField318.jpg",
            "width": 2104,
            "height": 2114
        },
        {
            "id": 319,
            "file_name": "parasiteField319.jpg",
            "width": 2257,
            "height": 1924
        },
        {
            "id": 320,
            "file_name": "parasiteField320.jpg",
            "width": 2229,
            "height": 2044
        },
        {
            "id": 321,
            "file_name": "parasiteField321.jpg",
            "width": 2255,
            "height": 2033
        },
        {
            "id": 322,
            "file_name": "parasiteField322.jpg",
            "width": 2251,
            "height": 1992
        },
        {
            "id": 323,
            "file_name": "parasiteField323.jpg",
            "width": 2248,
            "height": 2235
        },
        {
            "id": 324,
            "file_name": "parasiteField324.jpg",
            "width": 2266,
            "height": 2255
        },
        {
            "id": 325,
            "file_name": "parasiteField325.jpg",
            "width": 2160,
            "height": 2142
        },
        {
            "id": 326,
            "file_name": "parasiteField326.jpg",
            "width": 2218,
            "height": 2233
        },
        {
            "id": 327,
            "file_name": "parasiteField327.jpg",
            "width": 2212,
            "height": 2109
        },
        {
            "id": 328,
            "file_name": "parasiteField328.jpg",
            "width": 2261,
            "height": 2217
        },
        {
            "id": 329,
            "file_name": "parasiteField329.jpg",
            "width": 2052,
            "height": 2071
        },
        {
            "id": 330,
            "file_name": "parasiteField330.jpg",
            "width": 2216,
            "height": 2166
        },
        {
            "id": 331,
            "file_name": "parasiteField331.jpg",
            "width": 2273,
            "height": 2182
        },
        {
            "id": 332,
            "file_name": "parasiteField332.jpg",
            "width": 2211,
            "height": 2166
        },
        {
            "id": 333,
            "file_name": "parasiteField333.jpg",
            "width": 2207,
            "height": 2212
        },
        {
            "id": 334,
            "file_name": "parasiteField334.jpg",
            "width": 2096,
            "height": 2105
        },
        {
            "id": 335,
            "file_name": "parasiteField335.jpg",
            "width": 2238,
            "height": 2247
        },
        {
            "id": 336,
            "file_name": "parasiteField336.jpg",
            "width": 2184,
            "height": 2197
        },
        {
            "id": 337,
            "file_name": "parasiteField337.jpg",
            "width": 2142,
            "height": 2141
        },
        {
            "id": 338,
            "file_name": "parasiteField338.jpg",
            "width": 2033,
            "height": 2035
        },
        {
            "id": 339,
            "file_name": "parasiteField339.jpg",
            "width": 2055,
            "height": 2060
        },
        {
            "id": 340,
            "file_name": "parasiteField340.jpg",
            "width": 2228,
            "height": 2236
        },
        {
            "id": 341,
            "file_name": "parasiteField341.jpg",
            "width": 2217,
            "height": 2219
        },
        {
            "id": 342,
            "file_name": "parasiteField342.jpg",
            "width": 2213,
            "height": 2219
        },
        {
            "id": 343,
            "file_name": "parasiteField343.jpg",
            "width": 2254,
            "height": 2267
        },
        {
            "id": 344,
            "file_name": "parasiteField344.jpg",
            "width": 2249,
            "height": 2232
        },
        {
            "id": 345,
            "file_name": "parasiteField345.jpg",
            "width": 2211,
            "height": 2218
        },
        {
            "id": 346,
            "file_name": "parasiteField346.jpg",
            "width": 2255,
            "height": 2150
        },
        {
            "id": 347,
            "file_name": "parasiteField347.jpg",
            "width": 2234,
            "height": 2230
        },
        {
            "id": 348,
            "file_name": "parasiteField348.jpg",
            "width": 2126,
            "height": 2132
        },
        {
            "id": 349,
            "file_name": "parasiteField349.jpg",
            "width": 2229,
            "height": 2236
        },
        {
            "id": 350,
            "file_name": "parasiteField350.jpg",
            "width": 2197,
            "height": 2197
        },
        {
            "id": 351,
            "file_name": "parasiteField351.jpg",
            "width": 2202,
            "height": 2212
        },
        {
            "id": 352,
            "file_name": "parasiteField352.jpg",
            "width": 2162,
            "height": 2177
        },
        {
            "id": 353,
            "file_name": "parasiteField353.jpg",
            "width": 2160,
            "height": 2179
        },
        {
            "id": 354,
            "file_name": "parasiteField354.jpg",
            "width": 2244,
            "height": 2256
        },
        {
            "id": 355,
            "file_name": "parasiteField355.jpg",
            "width": 2207,
            "height": 2221
        },
        {
            "id": 356,
            "file_name": "parasiteField356.jpg",
            "width": 2191,
            "height": 2200
        },
        {
            "id": 357,
            "file_name": "parasiteField357.jpg",
            "width": 2142,
            "height": 2156
        },
        {
            "id": 358,
            "file_name": "parasiteField358.jpg",
            "width": 2230,
            "height": 2238
        },
        {
            "id": 359,
            "file_name": "parasiteField359.jpg",
            "width": 2252,
            "height": 2206
        },
        {
            "id": 360,
            "file_name": "parasiteField360.jpg",
            "width": 2209,
            "height": 2214
        },
        {
            "id": 361,
            "file_name": "parasiteField361.jpg",
            "width": 2228,
            "height": 2237
        },
        {
            "id": 362,
            "file_name": "parasiteField362.jpg",
            "width": 2338,
            "height": 2113
        },
        {
            "id": 363,
            "file_name": "parasiteField363.jpg",
            "width": 2255,
            "height": 2269
        },
        {
            "id": 364,
            "file_name": "parasiteField364.jpg",
            "width": 2089,
            "height": 2089
        },
        {
            "id": 365,
            "file_name": "parasiteField365.jpg",
            "width": 2175,
            "height": 2178
        },
        {
            "id": 366,
            "file_name": "parasiteField366.jpg",
            "width": 2181,
            "height": 2191
        },
        {
            "id": 367,
            "file_name": "parasiteField367.jpg",
            "width": 2232,
            "height": 2184
        },
        {
            "id": 368,
            "file_name": "parasiteField368.jpg",
            "width": 2259,
            "height": 2189
        },
        {
            "id": 369,
            "file_name": "parasiteField369.jpg",
            "width": 2213,
            "height": 2205
        },
        {
            "id": 370,
            "file_name": "parasiteField370.jpg",
            "width": 2115,
            "height": 2129
        },
        {
            "id": 371,
            "file_name": "parasiteField371.jpg",
            "width": 2272,
            "height": 2210
        },
        {
            "id": 372,
            "file_name": "parasiteField372.jpg",
            "width": 2162,
            "height": 2168
        },
        {
            "id": 373,
            "file_name": "parasiteField373.jpg",
            "width": 2240,
            "height": 2251
        },
        {
            "id": 374,
            "file_name": "parasiteField374.jpg",
            "width": 2211,
            "height": 2221
        },
        {
            "id": 375,
            "file_name": "parasiteField375.jpg",
            "width": 2231,
            "height": 2229
        },
        {
            "id": 376,
            "file_name": "parasiteField376.jpg",
            "width": 2246,
            "height": 2243
        },
        {
            "id": 377,
            "file_name": "parasiteField377.jpg",
            "width": 2209,
            "height": 2222
        },
        {
            "id": 378,
            "file_name": "parasiteField378.jpg",
            "width": 2263,
            "height": 2260
        },
        {
            "id": 379,
            "file_name": "parasiteField379.jpg",
            "width": 2186,
            "height": 2202
        },
        {
            "id": 380,
            "file_name": "parasiteField380.jpg",
            "width": 2243,
            "height": 2246
        },
        {
            "id": 381,
            "file_name": "parasiteField381.jpg",
            "width": 2216,
            "height": 2230
        },
        {
            "id": 382,
            "file_name": "parasiteField382.jpg",
            "width": 2271,
            "height": 2186
        },
        {
            "id": 383,
            "file_name": "parasiteField383.jpg",
            "width": 2255,
            "height": 2227
        },
        {
            "id": 384,
            "file_name": "parasiteField384.jpg",
            "width": 2207,
            "height": 2206
        },
        {
            "id": 385,
            "file_name": "parasiteField385.jpg",
            "width": 2273,
            "height": 2223
        },
        {
            "id": 386,
            "file_name": "parasiteField386.jpg",
            "width": 2198,
            "height": 2211
        },
        {
            "id": 387,
            "file_name": "parasiteField387.jpg",
            "width": 2026,
            "height": 2024
        },
        {
            "id": 388,
            "file_name": "parasiteField388.jpg",
            "width": 2230,
            "height": 2247
        },
        {
            "id": 389,
            "file_name": "parasiteField389.jpg",
            "width": 2091,
            "height": 2093
        },
        {
            "id": 390,
            "file_name": "parasiteField390.jpg",
            "width": 2136,
            "height": 2146
        },
        {
            "id": 391,
            "file_name": "parasiteField391.jpg",
            "width": 2147,
            "height": 2160
        },
        {
            "id": 392,
            "file_name": "parasiteField392.jpg",
            "width": 2193,
            "height": 2130
        },
        {
            "id": 393,
            "file_name": "parasiteField393.jpg",
            "width": 2229,
            "height": 2251
        },
        {
            "id": 394,
            "file_name": "parasiteField394.jpg",
            "width": 2275,
            "height": 2188
        },
        {
            "id": 395,
            "file_name": "parasiteField395.jpg",
            "width": 1958,
            "height": 2160
        },
        {
            "id": 396,
            "file_name": "parasiteField396.jpg",
            "width": 2082,
            "height": 2136
        },
        {
            "id": 397,
            "file_name": "parasiteField397.jpg",
            "width": 1983,
            "height": 2128
        },
        {
            "id": 398,
            "file_name": "parasiteField398.jpg",
            "width": 2129,
            "height": 2136
        },
        {
            "id": 399,
            "file_name": "parasiteField399.jpg",
            "width": 2168,
            "height": 2148
        },
        {
            "id": 400,
            "file_name": "parasiteField400.jpg",
            "width": 2140,
            "height": 2142
        },
        {
            "id": 401,
            "file_name": "parasiteField401.jpg",
            "width": 2145,
            "height": 2137
        },
        {
            "id": 402,
            "file_name": "parasiteField402.jpg",
            "width": 2108,
            "height": 2090
        },
        {
            "id": 403,
            "file_name": "parasiteField403.jpg",
            "width": 2126,
            "height": 2099
        },
        {
            "id": 404,
            "file_name": "parasiteField404.jpg",
            "width": 2135,
            "height": 2122
        },
        {
            "id": 405,
            "file_name": "parasiteField405.jpg",
            "width": 2110,
            "height": 2106
        },
        {
            "id": 406,
            "file_name": "parasiteField406.jpg",
            "width": 2127,
            "height": 2134
        },
        {
            "id": 407,
            "file_name": "parasiteField407.jpg",
            "width": 2134,
            "height": 2136
        },
        {
            "id": 408,
            "file_name": "parasiteField408.jpg",
            "width": 2104,
            "height": 2103
        },
        {
            "id": 409,
            "file_name": "parasiteField409.jpg",
            "width": 2136,
            "height": 2117
        },
        {
            "id": 410,
            "file_name": "parasiteField410.jpg",
            "width": 2122,
            "height": 2107
        },
        {
            "id": 411,
            "file_name": "parasiteField411.jpg",
            "width": 2115,
            "height": 2123
        },
        {
            "id": 412,
            "file_name": "parasiteField412.jpg",
            "width": 2119,
            "height": 2112
        },
        {
            "id": 413,
            "file_name": "parasiteField413.jpg",
            "width": 2112,
            "height": 2101
        },
        {
            "id": 414,
            "file_name": "parasiteField414.jpg",
            "width": 2126,
            "height": 2112
        },
        {
            "id": 415,
            "file_name": "parasiteField415.jpg",
            "width": 2096,
            "height": 2093
        },
        {
            "id": 416,
            "file_name": "parasiteField416.jpg",
            "width": 2115,
            "height": 2104
        },
        {
            "id": 417,
            "file_name": "parasiteField417.jpg",
            "width": 2130,
            "height": 2132
        },
        {
            "id": 418,
            "file_name": "parasiteField418.jpg",
            "width": 2123,
            "height": 2111
        },
        {
            "id": 419,
            "file_name": "parasiteField419.jpg",
            "width": 2102,
            "height": 2103
        },
        {
            "id": 420,
            "file_name": "parasiteField420.jpg",
            "width": 2195,
            "height": 2181
        },
        {
            "id": 421,
            "file_name": "parasiteField421.jpg",
            "width": 2088,
            "height": 2077
        },
        {
            "id": 422,
            "file_name": "parasiteField422.jpg",
            "width": 2124,
            "height": 2130
        },
        {
            "id": 423,
            "file_name": "parasiteField423.jpg",
            "width": 2136,
            "height": 2120
        },
        {
            "id": 424,
            "file_name": "parasiteField424.jpg",
            "width": 2121,
            "height": 2123
        },
        {
            "id": 425,
            "file_name": "parasiteField425.jpg",
            "width": 2112,
            "height": 2104
        },
        {
            "id": 426,
            "file_name": "parasiteField426.jpg",
            "width": 2134,
            "height": 2132
        },
        {
            "id": 427,
            "file_name": "parasiteField427.jpg",
            "width": 2108,
            "height": 2105
        },
        {
            "id": 428,
            "file_name": "parasiteField428.jpg",
            "width": 2102,
            "height": 2083
        },
        {
            "id": 429,
            "file_name": "parasiteField429.jpg",
            "width": 2130,
            "height": 2115
        },
        {
            "id": 430,
            "file_name": "parasiteField430.jpg",
            "width": 2102,
            "height": 2107
        },
        {
            "id": 431,
            "file_name": "parasiteField431.jpg",
            "width": 2106,
            "height": 2092
        },
        {
            "id": 432,
            "file_name": "parasiteField432.jpg",
            "width": 2124,
            "height": 2118
        },
        {
            "id": 433,
            "file_name": "parasiteField433.jpg",
            "width": 2116,
            "height": 2125
        },
        {
            "id": 434,
            "file_name": "parasiteField434.jpg",
            "width": 2096,
            "height": 2088
        },
        {
            "id": 435,
            "file_name": "parasiteField435.jpg",
            "width": 2101,
            "height": 2095
        },
        {
            "id": 436,
            "file_name": "parasiteField436.jpg",
            "width": 2126,
            "height": 2124
        },
        {
            "id": 437,
            "file_name": "parasiteField437.jpg",
            "width": 2098,
            "height": 2098
        },
        {
            "id": 438,
            "file_name": "parasiteField438.jpg",
            "width": 2102,
            "height": 2106
        },
        {
            "id": 439,
            "file_name": "parasiteField439.jpg",
            "width": 2098,
            "height": 2100
        },
        {
            "id": 440,
            "file_name": "parasiteField440.jpg",
            "width": 2073,
            "height": 2112
        },
        {
            "id": 441,
            "file_name": "parasiteField441.jpg",
            "width": 2128,
            "height": 2107
        },
        {
            "id": 442,
            "file_name": "parasiteField442.jpg",
            "width": 2115,
            "height": 2109
        },
        {
            "id": 443,
            "file_name": "parasiteField443.jpg",
            "width": 2115,
            "height": 2090
        },
        {
            "id": 444,
            "file_name": "parasiteField444.jpg",
            "width": 2132,
            "height": 2103
        },
        {
            "id": 445,
            "file_name": "parasiteField445.jpg",
            "width": 2126,
            "height": 2098
        },
        {
            "id": 446,
            "file_name": "parasiteField446.jpg",
            "width": 2109,
            "height": 2092
        },
        {
            "id": 447,
            "file_name": "parasiteField447.jpg",
            "width": 2101,
            "height": 2086
        },
        {
            "id": 448,
            "file_name": "parasiteField448.jpg",
            "width": 2115,
            "height": 2090
        },
        {
            "id": 449,
            "file_name": "parasiteField449.jpg",
            "width": 2127,
            "height": 2101
        },
        {
            "id": 450,
            "file_name": "parasiteField450.jpg",
            "width": 2129,
            "height": 2109
        },
        {
            "id": 451,
            "file_name": "parasiteField451.jpg",
            "width": 2127,
            "height": 2101
        },
        {
            "id": 452,
            "file_name": "parasiteField452.jpg",
            "width": 2119,
            "height": 2101
        },
        {
            "id": 453,
            "file_name": "parasiteField453.jpg",
            "width": 2115,
            "height": 2102
        },
        {
            "id": 454,
            "file_name": "parasiteField454.jpg",
            "width": 2104,
            "height": 2089
        },
        {
            "id": 455,
            "file_name": "parasiteField455.jpg",
            "width": 2119,
            "height": 2091
        },
        {
            "id": 456,
            "file_name": "parasiteField456.jpg",
            "width": 2131,
            "height": 2105
        },
        {
            "id": 457,
            "file_name": "parasiteField457.jpg",
            "width": 2138,
            "height": 2122
        },
        {
            "id": 458,
            "file_name": "parasiteField458.jpg",
            "width": 2127,
            "height": 2109
        },
        {
            "id": 459,
            "file_name": "parasiteField459.jpg",
            "width": 2045,
            "height": 2124
        },
        {
            "id": 460,
            "file_name": "parasiteField460.jpg",
            "width": 2122,
            "height": 2103
        },
        {
            "id": 461,
            "file_name": "parasiteField461.jpg",
            "width": 2132,
            "height": 2106
        },
        {
            "id": 462,
            "file_name": "parasiteField462.jpg",
            "width": 2129,
            "height": 2101
        },
        {
            "id": 463,
            "file_name": "parasiteField463.jpg",
            "width": 2106,
            "height": 2087
        },
        {
            "id": 464,
            "file_name": "parasiteField464.jpg",
            "width": 2095,
            "height": 2119
        },
        {
            "id": 465,
            "file_name": "parasiteField465.jpg",
            "width": 2022,
            "height": 2118
        },
        {
            "id": 466,
            "file_name": "parasiteField466.jpg",
            "width": 2115,
            "height": 2102
        },
        {
            "id": 467,
            "file_name": "parasiteField467.jpg",
            "width": 2066,
            "height": 2111
        },
        {
            "id": 468,
            "file_name": "parasiteField468.jpg",
            "width": 2135,
            "height": 2113
        },
        {
            "id": 469,
            "file_name": "parasiteField469.jpg",
            "width": 2112,
            "height": 2093
        },
        {
            "id": 470,
            "file_name": "parasiteField470.jpg",
            "width": 2133,
            "height": 2105
        },
        {
            "id": 471,
            "file_name": "parasiteField471.jpg",
            "width": 2128,
            "height": 2102
        },
        {
            "id": 472,
            "file_name": "parasiteField472.jpg",
            "width": 2130,
            "height": 2100
        },
        {
            "id": 473,
            "file_name": "parasiteField473.jpg",
            "width": 2127,
            "height": 2099
        },
        {
            "id": 474,
            "file_name": "parasiteField474.jpg",
            "width": 2102,
            "height": 2107
        },
        {
            "id": 475,
            "file_name": "parasiteField475.jpg",
            "width": 2108,
            "height": 2089
        },
        {
            "id": 476,
            "file_name": "parasiteField476.jpg",
            "width": 2121,
            "height": 2115
        },
        {
            "id": 477,
            "file_name": "parasiteField477.jpg",
            "width": 2118,
            "height": 2094
        },
        {
            "id": 478,
            "file_name": "parasiteField478.jpg",
            "width": 2116,
            "height": 2096
        },
        {
            "id": 479,
            "file_name": "parasiteField479.jpg",
            "width": 2108,
            "height": 2091
        },
        {
            "id": 480,
            "file_name": "parasiteField480.jpg",
            "width": 2112,
            "height": 2088
        },
        {
            "id": 481,
            "file_name": "parasiteField481.jpg",
            "width": 2106,
            "height": 2089
        },
        {
            "id": 482,
            "file_name": "parasiteField482.jpg",
            "width": 2102,
            "height": 2086
        },
        {
            "id": 483,
            "file_name": "parasiteField483.jpg",
            "width": 2100,
            "height": 2096
        },
        {
            "id": 484,
            "file_name": "parasiteField484.jpg",
            "width": 2112,
            "height": 2092
        },
        {
            "id": 485,
            "file_name": "parasiteField485.jpg",
            "width": 2131,
            "height": 2107
        },
        {
            "id": 486,
            "file_name": "parasiteField486.jpg",
            "width": 2065,
            "height": 2116
        },
        {
            "id": 487,
            "file_name": "parasiteField487.jpg",
            "width": 2110,
            "height": 2112
        },
        {
            "id": 488,
            "file_name": "parasiteField488.jpg",
            "width": 2026,
            "height": 2126
        },
        {
            "id": 489,
            "file_name": "parasiteField489.jpg",
            "width": 2163,
            "height": 2096
        },
        {
            "id": 490,
            "file_name": "parasiteField490.jpg",
            "width": 2127,
            "height": 2099
        },
        {
            "id": 491,
            "file_name": "parasiteField491.jpg",
            "width": 2119,
            "height": 2107
        },
        {
            "id": 492,
            "file_name": "parasiteField492.jpg",
            "width": 2114,
            "height": 2099
        },
        {
            "id": 493,
            "file_name": "parasiteField493.jpg",
            "width": 2126,
            "height": 2099
        },
        {
            "id": 494,
            "file_name": "parasiteField494.jpg",
            "width": 2125,
            "height": 2114
        },
        {
            "id": 495,
            "file_name": "parasiteField495.jpg",
            "width": 2103,
            "height": 2098
        },
        {
            "id": 496,
            "file_name": "parasiteField496.jpg",
            "width": 2125,
            "height": 2108
        },
        {
            "id": 497,
            "file_name": "parasiteField497.jpg",
            "width": 2110,
            "height": 2095
        },
        {
            "id": 498,
            "file_name": "parasiteField498.jpg",
            "width": 2111,
            "height": 2138
        },
        {
            "id": 499,
            "file_name": "parasiteField499.jpg",
            "width": 2104,
            "height": 2091
        },
        {
            "id": 500,
            "file_name": "parasiteField500.jpg",
            "width": 2118,
            "height": 2096
        },
        {
            "id": 501,
            "file_name": "parasiteField501.jpg",
            "width": 2087,
            "height": 2081
        },
        {
            "id": 502,
            "file_name": "parasiteField502.jpg",
            "width": 2124,
            "height": 2100
        },
        {
            "id": 503,
            "file_name": "parasiteField503.jpg",
            "width": 2092,
            "height": 2080
        },
        {
            "id": 504,
            "file_name": "parasiteField504.jpg",
            "width": 2093,
            "height": 2083
        },
        {
            "id": 505,
            "file_name": "parasiteField505.jpg",
            "width": 2108,
            "height": 2094
        },
        {
            "id": 506,
            "file_name": "parasiteField506.jpg",
            "width": 2097,
            "height": 2104
        },
        {
            "id": 507,
            "file_name": "parasiteField507.jpg",
            "width": 2133,
            "height": 2127
        },
        {
            "id": 508,
            "file_name": "parasiteField508.jpg",
            "width": 2095,
            "height": 2091
        },
        {
            "id": 509,
            "file_name": "parasiteField509.jpg",
            "width": 2092,
            "height": 2091
        },
        {
            "id": 510,
            "file_name": "parasiteField510.jpg",
            "width": 2165,
            "height": 2087
        },
        {
            "id": 511,
            "file_name": "parasiteField511.jpg",
            "width": 2098,
            "height": 2100
        },
        {
            "id": 512,
            "file_name": "parasiteField512.jpg",
            "width": 2192,
            "height": 2135
        },
        {
            "id": 513,
            "file_name": "parasiteField513.jpg",
            "width": 2105,
            "height": 2082
        },
        {
            "id": 514,
            "file_name": "parasiteField514.jpg",
            "width": 2160,
            "height": 2137
        },
        {
            "id": 515,
            "file_name": "parasiteField515.jpg",
            "width": 2122,
            "height": 2101
        },
        {
            "id": 516,
            "file_name": "parasiteField516.jpg",
            "width": 2118,
            "height": 2096
        },
        {
            "id": 517,
            "file_name": "parasiteField517.jpg",
            "width": 2131,
            "height": 2111
        },
        {
            "id": 518,
            "file_name": "parasiteField518.jpg",
            "width": 2108,
            "height": 2087
        },
        {
            "id": 519,
            "file_name": "parasiteField519.jpg",
            "width": 2125,
            "height": 2106
        },
        {
            "id": 520,
            "file_name": "parasiteField520.jpg",
            "width": 2112,
            "height": 2106
        },
        {
            "id": 521,
            "file_name": "parasiteField521.jpg",
            "width": 2114,
            "height": 2108
        },
        {
            "id": 522,
            "file_name": "parasiteField522.jpg",
            "width": 2122,
            "height": 2097
        },
        {
            "id": 523,
            "file_name": "parasiteField523.jpg",
            "width": 2152,
            "height": 2148
        },
        {
            "id": 524,
            "file_name": "parasiteField524.jpg",
            "width": 2109,
            "height": 2091
        },
        {
            "id": 525,
            "file_name": "parasiteField525.jpg",
            "width": 2138,
            "height": 2107
        },
        {
            "id": 526,
            "file_name": "parasiteField526.jpg",
            "width": 2094,
            "height": 2081
        },
        {
            "id": 527,
            "file_name": "parasiteField527.jpg",
            "width": 2119,
            "height": 2092
        },
        {
            "id": 528,
            "file_name": "parasiteField528.jpg",
            "width": 2094,
            "height": 2111
        },
        {
            "id": 529,
            "file_name": "parasiteField529.jpg",
            "width": 2126,
            "height": 2101
        },
        {
            "id": 530,
            "file_name": "parasiteField530.jpg",
            "width": 2087,
            "height": 2108
        },
        {
            "id": 531,
            "file_name": "parasiteField531.jpg",
            "width": 2117,
            "height": 2112
        },
        {
            "id": 532,
            "file_name": "parasiteField532.jpg",
            "width": 2134,
            "height": 2103
        },
        {
            "id": 533,
            "file_name": "parasiteField533.jpg",
            "width": 2076,
            "height": 2100
        },
        {
            "id": 534,
            "file_name": "parasiteField534.jpg",
            "width": 2145,
            "height": 2094
        },
        {
            "id": 535,
            "file_name": "parasiteField535.jpg",
            "width": 2136,
            "height": 2106
        },
        {
            "id": 536,
            "file_name": "parasiteField536.jpg",
            "width": 2164,
            "height": 2091
        },
        {
            "id": 537,
            "file_name": "parasiteField537.jpg",
            "width": 2137,
            "height": 2085
        },
        {
            "id": 538,
            "file_name": "parasiteField538.jpg",
            "width": 2104,
            "height": 2081
        },
        {
            "id": 539,
            "file_name": "parasiteField539.jpg",
            "width": 2105,
            "height": 2203
        },
        {
            "id": 540,
            "file_name": "parasiteField540.jpg",
            "width": 2103,
            "height": 2088
        },
        {
            "id": 541,
            "file_name": "parasiteField541.jpg",
            "width": 2134,
            "height": 2112
        },
        {
            "id": 542,
            "file_name": "parasiteField542.jpg",
            "width": 2111,
            "height": 2095
        },
        {
            "id": 543,
            "file_name": "parasiteField543.jpg",
            "width": 2120,
            "height": 2115
        },
        {
            "id": 544,
            "file_name": "parasiteField544.jpg",
            "width": 2129,
            "height": 2100
        },
        {
            "id": 545,
            "file_name": "parasiteField545.jpg",
            "width": 2173,
            "height": 2107
        },
        {
            "id": 546,
            "file_name": "parasiteField546.jpg",
            "width": 2206,
            "height": 2117
        },
        {
            "id": 547,
            "file_name": "parasiteField547.jpg",
            "width": 2252,
            "height": 2164
        },
        {
            "id": 548,
            "file_name": "parasiteField548.jpg",
            "width": 2125,
            "height": 2099
        },
        {
            "id": 549,
            "file_name": "parasiteField549.jpg",
            "width": 2126,
            "height": 2096
        },
        {
            "id": 550,
            "file_name": "parasiteField550.jpg",
            "width": 2118,
            "height": 2103
        },
        {
            "id": 551,
            "file_name": "parasiteField551.jpg",
            "width": 2114,
            "height": 2098
        },
        {
            "id": 552,
            "file_name": "parasiteField552.jpg",
            "width": 2100,
            "height": 2087
        },
        {
            "id": 553,
            "file_name": "parasiteField553.jpg",
            "width": 2115,
            "height": 2094
        },
        {
            "id": 554,
            "file_name": "parasiteField554.jpg",
            "width": 2118,
            "height": 2096
        },
        {
            "id": 555,
            "file_name": "parasiteField555.jpg",
            "width": 2139,
            "height": 2110
        },
        {
            "id": 556,
            "file_name": "parasiteField556.jpg",
            "width": 2131,
            "height": 2137
        },
        {
            "id": 557,
            "file_name": "parasiteField557.jpg",
            "width": 2159,
            "height": 2097
        },
        {
            "id": 558,
            "file_name": "parasiteField558.jpg",
            "width": 2123,
            "height": 2104
        },
        {
            "id": 559,
            "file_name": "parasiteField559.jpg",
            "width": 2135,
            "height": 2121
        },
        {
            "id": 560,
            "file_name": "parasiteField560.jpg",
            "width": 2110,
            "height": 2123
        },
        {
            "id": 561,
            "file_name": "parasiteField561.jpg",
            "width": 2160,
            "height": 2111
        },
        {
            "id": 562,
            "file_name": "parasiteField562.jpg",
            "width": 2087,
            "height": 2075
        },
        {
            "id": 563,
            "file_name": "parasiteField563.jpg",
            "width": 2129,
            "height": 2116
        },
        {
            "id": 564,
            "file_name": "parasiteField564.jpg",
            "width": 2132,
            "height": 2112
        },
        {
            "id": 565,
            "file_name": "parasiteField565.jpg",
            "width": 2096,
            "height": 2083
        },
        {
            "id": 566,
            "file_name": "parasiteField566.jpg",
            "width": 2107,
            "height": 2092
        },
        {
            "id": 567,
            "file_name": "parasiteField567.jpg",
            "width": 2141,
            "height": 2092
        },
        {
            "id": 568,
            "file_name": "parasiteField568.jpg",
            "width": 2116,
            "height": 2097
        },
        {
            "id": 569,
            "file_name": "parasiteField569.jpg",
            "width": 2165,
            "height": 2119
        },
        {
            "id": 570,
            "file_name": "parasiteField570.jpg",
            "width": 2119,
            "height": 2096
        },
        {
            "id": 571,
            "file_name": "parasiteField571.jpg",
            "width": 2120,
            "height": 2128
        },
        {
            "id": 572,
            "file_name": "parasiteField572.jpg",
            "width": 2104,
            "height": 2101
        },
        {
            "id": 573,
            "file_name": "parasiteField573.jpg",
            "width": 2120,
            "height": 2097
        },
        {
            "id": 574,
            "file_name": "parasiteField574.jpg",
            "width": 2151,
            "height": 2112
        },
        {
            "id": 575,
            "file_name": "parasiteField575.jpg",
            "width": 2112,
            "height": 2094
        },
        {
            "id": 576,
            "file_name": "parasiteField576.jpg",
            "width": 2129,
            "height": 2104
        },
        {
            "id": 577,
            "file_name": "parasiteField577.jpg",
            "width": 2294,
            "height": 2125
        },
        {
            "id": 578,
            "file_name": "parasiteField578.jpg",
            "width": 2109,
            "height": 2096
        },
        {
            "id": 579,
            "file_name": "parasiteField579.jpg",
            "width": 2262,
            "height": 2112
        },
        {
            "id": 580,
            "file_name": "parasiteField580.jpg",
            "width": 2135,
            "height": 2160
        },
        {
            "id": 581,
            "file_name": "parasiteField581.jpg",
            "width": 2108,
            "height": 2092
        },
        {
            "id": 582,
            "file_name": "parasiteField582.jpg",
            "width": 2230,
            "height": 2086
        },
        {
            "id": 583,
            "file_name": "parasiteField583.jpg",
            "width": 2235,
            "height": 2104
        },
        {
            "id": 584,
            "file_name": "parasiteField584.jpg",
            "width": 2204,
            "height": 2118
        },
        {
            "id": 585,
            "file_name": "parasiteField585.jpg",
            "width": 2164,
            "height": 2095
        },
        {
            "id": 586,
            "file_name": "parasiteField586.jpg",
            "width": 2181,
            "height": 2094
        },
        {
            "id": 587,
            "file_name": "parasiteField587.jpg",
            "width": 2159,
            "height": 2097
        },
        {
            "id": 588,
            "file_name": "parasiteField588.jpg",
            "width": 2109,
            "height": 2111
        },
        {
            "id": 589,
            "file_name": "parasiteField589.jpg",
            "width": 2143,
            "height": 2095
        },
        {
            "id": 590,
            "file_name": "parasiteField590.jpg",
            "width": 2126,
            "height": 2108
        },
        {
            "id": 591,
            "file_name": "parasiteField591.jpg",
            "width": 2153,
            "height": 2110
        },
        {
            "id": 592,
            "file_name": "parasiteField592.jpg",
            "width": 2142,
            "height": 2099
        },
        {
            "id": 593,
            "file_name": "parasiteField593.jpg",
            "width": 2096,
            "height": 2091
        },
        {
            "id": 594,
            "file_name": "parasiteField594.jpg",
            "width": 2103,
            "height": 2127
        },
        {
            "id": 595,
            "file_name": "parasiteField595.jpg",
            "width": 2076,
            "height": 2124
        },
        {
            "id": 596,
            "file_name": "parasiteField596.jpg",
            "width": 2129,
            "height": 2095
        },
        {
            "id": 597,
            "file_name": "parasiteField597.jpg",
            "width": 2152,
            "height": 2100
        },
        {
            "id": 598,
            "file_name": "parasiteField598.jpg",
            "width": 2070,
            "height": 2149
        },
        {
            "id": 599,
            "file_name": "parasiteField599.jpg",
            "width": 2226,
            "height": 2117
        },
        {
            "id": 600,
            "file_name": "parasiteField600.jpg",
            "width": 2081,
            "height": 2111
        },
        {
            "id": 601,
            "file_name": "parasiteField601.jpg",
            "width": 2263,
            "height": 2099
        },
        {
            "id": 602,
            "file_name": "parasiteField602.jpg",
            "width": 2158,
            "height": 2099
        },
        {
            "id": 603,
            "file_name": "parasiteField603.jpg",
            "width": 2133,
            "height": 2105
        },
        {
            "id": 604,
            "file_name": "parasiteField604.jpg",
            "width": 2120,
            "height": 2098
        },
        {
            "id": 605,
            "file_name": "parasiteField605.jpg",
            "width": 2245,
            "height": 2097
        },
        {
            "id": 606,
            "file_name": "parasiteField606.jpg",
            "width": 2184,
            "height": 2097
        },
        {
            "id": 607,
            "file_name": "parasiteField607.jpg",
            "width": 2205,
            "height": 2109
        },
        {
            "id": 608,
            "file_name": "parasiteField608.jpg",
            "width": 2082,
            "height": 2085
        },
        {
            "id": 609,
            "file_name": "parasiteField609.jpg",
            "width": 2143,
            "height": 2106
        },
        {
            "id": 610,
            "file_name": "parasiteField610.jpg",
            "width": 2098,
            "height": 2110
        },
        {
            "id": 611,
            "file_name": "parasiteField611.jpg",
            "width": 2154,
            "height": 2142
        },
        {
            "id": 612,
            "file_name": "parasiteField612.jpg",
            "width": 2106,
            "height": 2104
        },
        {
            "id": 613,
            "file_name": "parasiteField613.jpg",
            "width": 2230,
            "height": 2112
        },
        {
            "id": 614,
            "file_name": "parasiteField614.jpg",
            "width": 2108,
            "height": 2108
        },
        {
            "id": 615,
            "file_name": "parasiteField615.jpg",
            "width": 2238,
            "height": 2113
        },
        {
            "id": 616,
            "file_name": "parasiteField616.jpg",
            "width": 2110,
            "height": 2089
        },
        {
            "id": 617,
            "file_name": "parasiteField617.jpg",
            "width": 2118,
            "height": 2095
        },
        {
            "id": 618,
            "file_name": "parasiteField618.jpg",
            "width": 2158,
            "height": 2099
        },
        {
            "id": 619,
            "file_name": "parasiteField619.jpg",
            "width": 2118,
            "height": 2096
        },
        {
            "id": 620,
            "file_name": "parasiteField620.jpg",
            "width": 2122,
            "height": 2091
        },
        {
            "id": 621,
            "file_name": "parasiteField621.jpg",
            "width": 2129,
            "height": 2122
        },
        {
            "id": 622,
            "file_name": "parasiteField622.jpg",
            "width": 2110,
            "height": 2104
        },
        {
            "id": 623,
            "file_name": "parasiteField623.jpg",
            "width": 2183,
            "height": 2143
        },
        {
            "id": 624,
            "file_name": "parasiteField624.jpg",
            "width": 2122,
            "height": 2099
        },
        {
            "id": 625,
            "file_name": "parasiteField625.jpg",
            "width": 2136,
            "height": 2110
        },
        {
            "id": 626,
            "file_name": "parasiteField626.jpg",
            "width": 2123,
            "height": 2105
        },
        {
            "id": 627,
            "file_name": "parasiteField627.jpg",
            "width": 2152,
            "height": 2091
        },
        {
            "id": 628,
            "file_name": "parasiteField628.jpg",
            "width": 2160,
            "height": 2091
        },
        {
            "id": 629,
            "file_name": "parasiteField629.jpg",
            "width": 2114,
            "height": 2094
        },
        {
            "id": 630,
            "file_name": "parasiteField630.jpg",
            "width": 2157,
            "height": 2110
        },
        {
            "id": 631,
            "file_name": "parasiteField631.jpg",
            "width": 2107,
            "height": 2111
        },
        {
            "id": 632,
            "file_name": "parasiteField632.jpg",
            "width": 2169,
            "height": 2099
        },
        {
            "id": 633,
            "file_name": "parasiteField633.jpg",
            "width": 2158,
            "height": 2117
        },
        {
            "id": 634,
            "file_name": "parasiteField634.jpg",
            "width": 2115,
            "height": 2114
        },
        {
            "id": 635,
            "file_name": "parasiteField635.jpg",
            "width": 2124,
            "height": 2101
        },
        {
            "id": 636,
            "file_name": "parasiteField636.jpg",
            "width": 2112,
            "height": 2103
        },
        {
            "id": 637,
            "file_name": "parasiteField637.jpg",
            "width": 2096,
            "height": 2097
        },
        {
            "id": 638,
            "file_name": "parasiteField638.jpg",
            "width": 2135,
            "height": 2111
        },
        {
            "id": 639,
            "file_name": "parasiteField639.jpg",
            "width": 2175,
            "height": 2112
        },
        {
            "id": 640,
            "file_name": "parasiteField640.jpg",
            "width": 2093,
            "height": 2091
        },
        {
            "id": 641,
            "file_name": "parasiteField641.jpg",
            "width": 2321,
            "height": 2120
        },
        {
            "id": 642,
            "file_name": "parasiteField642.jpg",
            "width": 2121,
            "height": 2104
        },
        {
            "id": 643,
            "file_name": "parasiteField643.jpg",
            "width": 2085,
            "height": 2082
        },
        {
            "id": 644,
            "file_name": "parasiteField644.jpg",
            "width": 2110,
            "height": 2086
        },
        {
            "id": 645,
            "file_name": "parasiteField645.jpg",
            "width": 2131,
            "height": 2140
        },
        {
            "id": 646,
            "file_name": "parasiteField646.jpg",
            "width": 2101,
            "height": 2094
        },
        {
            "id": 647,
            "file_name": "parasiteField647.jpg",
            "width": 2119,
            "height": 2095
        },
        {
            "id": 648,
            "file_name": "parasiteField648.jpg",
            "width": 2128,
            "height": 2097
        },
        {
            "id": 649,
            "file_name": "parasiteField649.jpg",
            "width": 2097,
            "height": 2086
        },
        {
            "id": 650,
            "file_name": "parasiteField650.jpg",
            "width": 2101,
            "height": 2084
        },
        {
            "id": 651,
            "file_name": "parasiteField651.jpg",
            "width": 2121,
            "height": 2098
        },
        {
            "id": 652,
            "file_name": "parasiteField652.jpg",
            "width": 2105,
            "height": 2107
        },
        {
            "id": 653,
            "file_name": "parasiteField653.jpg",
            "width": 2113,
            "height": 2112
        },
        {
            "id": 654,
            "file_name": "parasiteField654.jpg",
            "width": 2132,
            "height": 2099
        },
        {
            "id": 655,
            "file_name": "parasiteField655.jpg",
            "width": 2112,
            "height": 2094
        },
        {
            "id": 656,
            "file_name": "parasiteField656.jpg",
            "width": 2088,
            "height": 2120
        },
        {
            "id": 657,
            "file_name": "parasiteField657.jpg",
            "width": 2106,
            "height": 2092
        },
        {
            "id": 658,
            "file_name": "parasiteField658.jpg",
            "width": 2148,
            "height": 2096
        },
        {
            "id": 659,
            "file_name": "parasiteField659.jpg",
            "width": 2118,
            "height": 2091
        },
        {
            "id": 660,
            "file_name": "parasiteField660.jpg",
            "width": 2134,
            "height": 2107
        },
        {
            "id": 661,
            "file_name": "parasiteField661.jpg",
            "width": 2116,
            "height": 2097
        },
        {
            "id": 662,
            "file_name": "parasiteField662.jpg",
            "width": 2132,
            "height": 2113
        },
        {
            "id": 663,
            "file_name": "parasiteField663.jpg",
            "width": 2130,
            "height": 2114
        },
        {
            "id": 664,
            "file_name": "parasiteField664.jpg",
            "width": 2114,
            "height": 2099
        },
        {
            "id": 665,
            "file_name": "parasiteField665.jpg",
            "width": 2128,
            "height": 2114
        },
        {
            "id": 666,
            "file_name": "parasiteField666.jpg",
            "width": 2107,
            "height": 2094
        },
        {
            "id": 667,
            "file_name": "parasiteField667.jpg",
            "width": 2114,
            "height": 2093
        },
        {
            "id": 668,
            "file_name": "parasiteField668.jpg",
            "width": 2110,
            "height": 2111
        },
        {
            "id": 669,
            "file_name": "parasiteField669.jpg",
            "width": 2104,
            "height": 2092
        },
        {
            "id": 670,
            "file_name": "parasiteField670.jpg",
            "width": 2108,
            "height": 2087
        },
        {
            "id": 671,
            "file_name": "parasiteField671.jpg",
            "width": 2103,
            "height": 2086
        },
        {
            "id": 672,
            "file_name": "parasiteField672.jpg",
            "width": 2098,
            "height": 2084
        },
        {
            "id": 673,
            "file_name": "parasiteField673.jpg",
            "width": 2092,
            "height": 2092
        },
        {
            "id": 674,
            "file_name": "parasiteField674.jpg",
            "width": 2253,
            "height": 2238
        },
        {
            "id": 675,
            "file_name": "parasiteField675.jpg",
            "width": 2114,
            "height": 2110
        },
        {
            "id": 676,
            "file_name": "parasiteField676.jpg",
            "width": 2094,
            "height": 2090
        },
        {
            "id": 677,
            "file_name": "parasiteField677.jpg",
            "width": 2114,
            "height": 2103
        },
        {
            "id": 678,
            "file_name": "parasiteField678.jpg",
            "width": 2096,
            "height": 2090
        },
        {
            "id": 679,
            "file_name": "parasiteField679.jpg",
            "width": 2101,
            "height": 2086
        },
        {
            "id": 680,
            "file_name": "parasiteField680.jpg",
            "width": 2099,
            "height": 2092
        },
        {
            "id": 681,
            "file_name": "parasiteField681.jpg",
            "width": 2092,
            "height": 2082
        },
        {
            "id": 682,
            "file_name": "parasiteField682.jpg",
            "width": 2097,
            "height": 2087
        },
        {
            "id": 683,
            "file_name": "parasiteField683.jpg",
            "width": 2103,
            "height": 2087
        },
        {
            "id": 684,
            "file_name": "parasiteField684.jpg",
            "width": 2192,
            "height": 2183
        },
        {
            "id": 685,
            "file_name": "parasiteField685.jpg",
            "width": 2117,
            "height": 2096
        },
        {
            "id": 686,
            "file_name": "parasiteField686.jpg",
            "width": 2106,
            "height": 2092
        },
        {
            "id": 687,
            "file_name": "parasiteField687.jpg",
            "width": 2094,
            "height": 2082
        },
        {
            "id": 688,
            "file_name": "parasiteField688.jpg",
            "width": 2109,
            "height": 2100
        },
        {
            "id": 689,
            "file_name": "parasiteField689.jpg",
            "width": 2081,
            "height": 2072
        },
        {
            "id": 690,
            "file_name": "parasiteField690.jpg",
            "width": 2098,
            "height": 2076
        },
        {
            "id": 691,
            "file_name": "parasiteField691.jpg",
            "width": 2077,
            "height": 2072
        },
        {
            "id": 692,
            "file_name": "parasiteField692.jpg",
            "width": 2081,
            "height": 2073
        },
        {
            "id": 693,
            "file_name": "parasiteField693.jpg",
            "width": 2083,
            "height": 2072
        },
        {
            "id": 694,
            "file_name": "parasiteField694.jpg",
            "width": 2074,
            "height": 2066
        },
        {
            "id": 695,
            "file_name": "parasiteField695.jpg",
            "width": 2004,
            "height": 2076
        },
        {
            "id": 696,
            "file_name": "parasiteField696.jpg",
            "width": 2091,
            "height": 2077
        },
        {
            "id": 697,
            "file_name": "parasiteField697.jpg",
            "width": 2081,
            "height": 2071
        },
        {
            "id": 698,
            "file_name": "parasiteField698.jpg",
            "width": 2097,
            "height": 2082
        },
        {
            "id": 699,
            "file_name": "parasiteField699.jpg",
            "width": 2092,
            "height": 2080
        },
        {
            "id": 700,
            "file_name": "parasiteField700.jpg",
            "width": 2083,
            "height": 2071
        },
        {
            "id": 701,
            "file_name": "parasiteField701.jpg",
            "width": 2090,
            "height": 2076
        },
        {
            "id": 702,
            "file_name": "parasiteField702.jpg",
            "width": 2084,
            "height": 2071
        },
        {
            "id": 703,
            "file_name": "parasiteField703.jpg",
            "width": 2115,
            "height": 2097
        },
        {
            "id": 704,
            "file_name": "parasiteField704.jpg",
            "width": 2096,
            "height": 2085
        },
        {
            "id": 705,
            "file_name": "parasiteField705.jpg",
            "width": 2092,
            "height": 2084
        },
        {
            "id": 706,
            "file_name": "parasiteField706.jpg",
            "width": 2085,
            "height": 2078
        },
        {
            "id": 707,
            "file_name": "parasiteField707.jpg",
            "width": 2134,
            "height": 2110
        },
        {
            "id": 708,
            "file_name": "parasiteField708.jpg",
            "width": 2087,
            "height": 2080
        },
        {
            "id": 709,
            "file_name": "parasiteField709.jpg",
            "width": 2111,
            "height": 2099
        },
        {
            "id": 710,
            "file_name": "parasiteField710.jpg",
            "width": 2114,
            "height": 2121
        },
        {
            "id": 711,
            "file_name": "parasiteField711.jpg",
            "width": 2093,
            "height": 2084
        },
        {
            "id": 712,
            "file_name": "parasiteField712.jpg",
            "width": 2096,
            "height": 2106
        },
        {
            "id": 713,
            "file_name": "parasiteField713.jpg",
            "width": 2120,
            "height": 2099
        },
        {
            "id": 714,
            "file_name": "parasiteField714.jpg",
            "width": 2116,
            "height": 2108
        },
        {
            "id": 715,
            "file_name": "parasiteField715.jpg",
            "width": 2098,
            "height": 2087
        },
        {
            "id": 716,
            "file_name": "parasiteField716.jpg",
            "width": 2097,
            "height": 2090
        },
        {
            "id": 717,
            "file_name": "parasiteField717.jpg",
            "width": 2096,
            "height": 2077
        },
        {
            "id": 718,
            "file_name": "parasiteField718.jpg",
            "width": 2087,
            "height": 2086
        },
        {
            "id": 719,
            "file_name": "parasiteField719.jpg",
            "width": 2125,
            "height": 2080
        },
        {
            "id": 720,
            "file_name": "parasiteField720.jpg",
            "width": 2119,
            "height": 2080
        },
        {
            "id": 721,
            "file_name": "parasiteField721.jpg",
            "width": 2107,
            "height": 2103
        },
        {
            "id": 722,
            "file_name": "parasiteField722.jpg",
            "width": 2206,
            "height": 2088
        },
        {
            "id": 723,
            "file_name": "parasiteField723.jpg",
            "width": 2109,
            "height": 2080
        },
        {
            "id": 724,
            "file_name": "parasiteField724.jpg",
            "width": 2103,
            "height": 2088
        },
        {
            "id": 725,
            "file_name": "parasiteField725.jpg",
            "width": 2100,
            "height": 2094
        },
        {
            "id": 726,
            "file_name": "parasiteField726.jpg",
            "width": 2113,
            "height": 2102
        },
        {
            "id": 727,
            "file_name": "parasiteField727.jpg",
            "width": 2109,
            "height": 2096
        },
        {
            "id": 728,
            "file_name": "parasiteField728.jpg",
            "width": 2095,
            "height": 2080
        },
        {
            "id": 729,
            "file_name": "parasiteField729.jpg",
            "width": 2109,
            "height": 2087
        },
        {
            "id": 730,
            "file_name": "parasiteField730.jpg",
            "width": 2105,
            "height": 2088
        },
        {
            "id": 731,
            "file_name": "parasiteField731.jpg",
            "width": 2093,
            "height": 2116
        },
        {
            "id": 732,
            "file_name": "parasiteField732.jpg",
            "width": 2090,
            "height": 2105
        },
        {
            "id": 733,
            "file_name": "parasiteField733.jpg",
            "width": 2088,
            "height": 2087
        },
        {
            "id": 734,
            "file_name": "parasiteField734.jpg",
            "width": 2107,
            "height": 2107
        },
        {
            "id": 735,
            "file_name": "parasiteField735.jpg",
            "width": 2088,
            "height": 2077
        },
        {
            "id": 736,
            "file_name": "parasiteField736.jpg",
            "width": 2120,
            "height": 2090
        },
        {
            "id": 737,
            "file_name": "parasiteField737.jpg",
            "width": 2159,
            "height": 2108
        },
        {
            "id": 738,
            "file_name": "parasiteField738.jpg",
            "width": 2111,
            "height": 2091
        },
        {
            "id": 739,
            "file_name": "parasiteField739.jpg",
            "width": 2120,
            "height": 2092
        },
        {
            "id": 740,
            "file_name": "parasiteField740.jpg",
            "width": 2104,
            "height": 2087
        },
        {
            "id": 741,
            "file_name": "parasiteField741.jpg",
            "width": 2118,
            "height": 2116
        },
        {
            "id": 742,
            "file_name": "parasiteField742.jpg",
            "width": 2114,
            "height": 2090
        },
        {
            "id": 743,
            "file_name": "parasiteField743.jpg",
            "width": 2129,
            "height": 2099
        },
        {
            "id": 744,
            "file_name": "parasiteField744.jpg",
            "width": 2107,
            "height": 2091
        },
        {
            "id": 745,
            "file_name": "parasiteField745.jpg",
            "width": 2097,
            "height": 2097
        },
        {
            "id": 746,
            "file_name": "parasiteField746.jpg",
            "width": 2120,
            "height": 2102
        },
        {
            "id": 747,
            "file_name": "parasiteField747.jpg",
            "width": 2119,
            "height": 2096
        },
        {
            "id": 748,
            "file_name": "parasiteField748.jpg",
            "width": 2139,
            "height": 2097
        },
        {
            "id": 749,
            "file_name": "parasiteField749.jpg",
            "width": 2097,
            "height": 2109
        },
        {
            "id": 750,
            "file_name": "parasiteField750.jpg",
            "width": 2137,
            "height": 2097
        },
        {
            "id": 751,
            "file_name": "parasiteField751.jpg",
            "width": 2063,
            "height": 2111
        },
        {
            "id": 752,
            "file_name": "parasiteField752.jpg",
            "width": 2114,
            "height": 2088
        },
        {
            "id": 753,
            "file_name": "parasiteField753.jpg",
            "width": 2059,
            "height": 2110
        },
        {
            "id": 754,
            "file_name": "parasiteField754.jpg",
            "width": 2115,
            "height": 2090
        },
        {
            "id": 755,
            "file_name": "parasiteField755.jpg",
            "width": 2107,
            "height": 2102
        },
        {
            "id": 756,
            "file_name": "parasiteField756.jpg",
            "width": 2127,
            "height": 2105
        },
        {
            "id": 757,
            "file_name": "parasiteField757.jpg",
            "width": 2110,
            "height": 2113
        },
        {
            "id": 758,
            "file_name": "parasiteField758.jpg",
            "width": 2126,
            "height": 2101
        },
        {
            "id": 759,
            "file_name": "parasiteField759.jpg",
            "width": 2112,
            "height": 2102
        },
        {
            "id": 760,
            "file_name": "parasiteField760.jpg",
            "width": 2101,
            "height": 2096
        },
        {
            "id": 761,
            "file_name": "parasiteField761.jpg",
            "width": 2109,
            "height": 2108
        },
        {
            "id": 762,
            "file_name": "parasiteField762.jpg",
            "width": 2117,
            "height": 2096
        },
        {
            "id": 763,
            "file_name": "parasiteField763.jpg",
            "width": 2135,
            "height": 2123
        },
        {
            "id": 764,
            "file_name": "parasiteField764.jpg",
            "width": 2101,
            "height": 2103
        },
        {
            "id": 765,
            "file_name": "parasiteField765.jpg",
            "width": 2113,
            "height": 2088
        },
        {
            "id": 766,
            "file_name": "parasiteField766.jpg",
            "width": 2104,
            "height": 2083
        },
        {
            "id": 767,
            "file_name": "parasiteField767.jpg",
            "width": 2167,
            "height": 2105
        },
        {
            "id": 768,
            "file_name": "parasiteField768.jpg",
            "width": 2116,
            "height": 2098
        },
        {
            "id": 769,
            "file_name": "parasiteField769.jpg",
            "width": 2110,
            "height": 2088
        },
        {
            "id": 770,
            "file_name": "parasiteField770.jpg",
            "width": 2113,
            "height": 2092
        },
        {
            "id": 771,
            "file_name": "parasiteField771.jpg",
            "width": 2142,
            "height": 2104
        },
        {
            "id": 772,
            "file_name": "parasiteField772.jpg",
            "width": 2120,
            "height": 2092
        },
        {
            "id": 773,
            "file_name": "parasiteField773.jpg",
            "width": 2108,
            "height": 2084
        },
        {
            "id": 774,
            "file_name": "parasiteField774.jpg",
            "width": 2130,
            "height": 2105
        },
        {
            "id": 775,
            "file_name": "parasiteField775.jpg",
            "width": 2123,
            "height": 2102
        },
        {
            "id": 776,
            "file_name": "parasiteField776.jpg",
            "width": 2107,
            "height": 2112
        },
        {
            "id": 777,
            "file_name": "parasiteField777.jpg",
            "width": 2107,
            "height": 2090
        },
        {
            "id": 778,
            "file_name": "parasiteField778.jpg",
            "width": 2139,
            "height": 2118
        },
        {
            "id": 779,
            "file_name": "parasiteField779.jpg",
            "width": 2121,
            "height": 2095
        }
    ],
    "annotations": [
        {
            "id": 1,
            "image_id": 1,
            "category_id": 3,
            "bbox": [
                1036.999232,
                922.001152,
                130.00038400000017,
                132.0002559999998
            ],
            "area": 17160.0839680983
        },
        {
            "id": 2,
            "image_id": 2,
            "category_id": 3,
            "bbox": [
                878.0005120000001,
                963.9984640000001,
                132.0002559999998,
                124.00076800000011
            ],
            "area": 16368.133120196599
        },
        {
            "id": 3,
            "image_id": 2,
            "category_id": 6,
            "bbox": [
                863.9998719999998,
                806.999296,
                89.00147200000015,
                95.99948800000016
            ],
            "area": 8544.095743246364
        },
        {
            "id": 4,
            "image_id": 3,
            "category_id": 3,
            "bbox": [
                843.000832,
                975.001024,
                143.99948800000016,
                130.00038399999994
            ],
            "area": 18719.988735803403
        },
        {
            "id": 5,
            "image_id": 3,
            "category_id": 3,
            "bbox": [
                1113.000448,
                1335.9994239999999,
                130.0003839999997,
                143.99948800000016
            ],
            "area": 18719.98873580337
        },
        {
            "id": 6,
            "image_id": 3,
            "category_id": 6,
            "bbox": [
                573.9996160000001,
                969.999808,
                88.00000000000011,
                84.00025599999981
            ],
            "area": 7392.022527999993
        },
        {
            "id": 7,
            "image_id": 4,
            "category_id": 6,
            "bbox": [
                981.9985919999999,
                1047.9999360000002,
                82.00038399999994,
                84.99865599999998
            ],
            "area": 6969.9224314838975
        },
        {
            "id": 8,
            "image_id": 5,
            "category_id": 1,
            "bbox": [
                1034.0,
                1031.99872,
                70.00115200000027,
                72.00102400000014
            ],
            "area": 5040.154625179678
        },
        {
            "id": 9,
            "image_id": 6,
            "category_id": 1,
            "bbox": [
                983.998208,
                1040.0012799999997,
                74.00089600000001,
                78.99904000000015
            ],
            "area": 5845.999743139852
        },
        {
            "id": 10,
            "image_id": 7,
            "category_id": 1,
            "bbox": [
                966.0008959999999,
                1051.0005760000001,
                70.00115200000005,
                74.99929599999996
            ],
            "area": 5250.037119188993
        },
        {
            "id": 11,
            "image_id": 7,
            "category_id": 1,
            "bbox": [
                1026.998528,
                1079.0003199999999,
                82.00038399999994,
                74.00089599999978
            ],
            "area": 6068.101888344042
        },
        {
            "id": 12,
            "image_id": 8,
            "category_id": 1,
            "bbox": [
                1061.000128,
                1041.999616,
                84.00025600000004,
                70.00115200000005
            ],
            "area": 5880.114688294919
        },
        {
            "id": 13,
            "image_id": 9,
            "category_id": 1,
            "bbox": [
                783.0004480000001,
                1150.000448,
                72.00102399999992,
                74.00089599999978
            ],
            "area": 5328.140288917482
        },
        {
            "id": 14,
            "image_id": 10,
            "category_id": 1,
            "bbox": [
                1518.9994880000002,
                1281.9994239999996,
                74.000896,
                66.99980800000026
            ],
            "area": 4958.045823827987
        },
        {
            "id": 15,
            "image_id": 10,
            "category_id": 1,
            "bbox": [
                969.000896,
                848.9994879999999,
                72.99942400000009,
                66.00140800000008
            ],
            "area": 4818.064767189004
        },
        {
            "id": 16,
            "image_id": 11,
            "category_id": 10,
            "bbox": [
                1113.9991039999998,
                1204.9986560000002,
                362.000896,
                283.99974399999996
            ],
            "area": 102808.16179177062
        },
        {
            "id": 17,
            "image_id": 11,
            "category_id": 10,
            "bbox": [
                757.9988480000001,
                887.0005760000001,
                308.9996800000001,
                295.99897599999986
            ],
            "area": 91463.58886432767
        },
        {
            "id": 18,
            "image_id": 12,
            "category_id": 10,
            "bbox": [
                746.0014719999999,
                790.0003840000002,
                500.9996799999999,
                337.00095999999996
            ],
            "area": 168837.37311969275
        },
        {
            "id": 19,
            "image_id": 13,
            "category_id": 10,
            "bbox": [
                727.9994239999999,
                916.9984000000002,
                408.00102400000014,
                414.0006400000001
            ],
            "area": 168912.68505665546
        },
        {
            "id": 20,
            "image_id": 14,
            "category_id": 10,
            "bbox": [
                809.0008960000001,
                909.0008959999999,
                281.99987199999987,
                291.0008320000003
            ],
            "area": 82062.19737589355
        },
        {
            "id": 21,
            "image_id": 14,
            "category_id": 10,
            "bbox": [
                557.9985280000001,
                896.0017280000002,
                301.0001919999998,
                316.99916799999994
            ],
            "area": 95416.81043184017
        },
        {
            "id": 22,
            "image_id": 15,
            "category_id": 10,
            "bbox": [
                738.9998080000001,
                827.9980799999998,
                326.99852799999996,
                456.00102400000014
            ],
            "area": 149111.6636144927
        },
        {
            "id": 23,
            "image_id": 16,
            "category_id": 10,
            "bbox": [
                925.000832,
                860.0005120000001,
                312.00102400000014,
                314.0008959999998
            ],
            "area": 97968.60108891748
        },
        {
            "id": 24,
            "image_id": 17,
            "category_id": 10,
            "bbox": [
                959.000128,
                900.001344,
                289.99936,
                339.9992319999999
            ],
            "area": 98599.5596804915
        },
        {
            "id": 25,
            "image_id": 18,
            "category_id": 10,
            "bbox": [
                868.00032,
                938.9998719999999,
                424.0,
                306.99980800000003
            ],
            "area": 130167.91859200002
        },
        {
            "id": 26,
            "image_id": 19,
            "category_id": 3,
            "bbox": [
                986.999552,
                989.9998719999998,
                93.99961600000006,
                99.00083200000017
            ],
            "area": 9306.040191680535
        },
        {
            "id": 27,
            "image_id": 20,
            "category_id": 10,
            "bbox": [
                955.9983999999998,
                900.0010240000001,
                389.00070400000004,
                374.99852799999974
            ],
            "area": 145874.69139096362
        },
        {
            "id": 28,
            "image_id": 21,
            "category_id": 10,
            "bbox": [
                898.0012800000001,
                952.9988480000001,
                381.99961600000006,
                333.0012159999999
            ],
            "area": 127206.33663953304
        },
        {
            "id": 29,
            "image_id": 22,
            "category_id": 6,
            "bbox": [
                1021.001664,
                1103.9998719999996,
                105.99884799999995,
                101.99910399999999
            ],
            "area": 10811.787521032185
        },
        {
            "id": 30,
            "image_id": 23,
            "category_id": 10,
            "bbox": [
                746.99904,
                784.999232,
                761.0014719999998,
                685.9985919999999
            ],
            "area": 522045.93830192724
        },
        {
            "id": 31,
            "image_id": 24,
            "category_id": 10,
            "bbox": [
                549.9992320000002,
                299.9994880000001,
                385.00095999999985,
                445.99859200000003
            ],
            "area": 171709.88607864827
        },
        {
            "id": 32,
            "image_id": 24,
            "category_id": 10,
            "bbox": [
                939.9988479999997,
                1622.000896,
                356.0012800000002,
                304.9999359999997
            ],
            "area": 108580.36761591803
        },
        {
            "id": 33,
            "image_id": 25,
            "category_id": 10,
            "bbox": [
                333.998976,
                864.000256,
                414.00064,
                356.00127999999995
            ],
            "area": 147384.75776081916
        },
        {
            "id": 34,
            "image_id": 26,
            "category_id": 10,
            "bbox": [
                892.001088,
                961.0016,
                358.999552,
                326.99852799999985
            ],
            "area": 117392.3250566594
        },
        {
            "id": 35,
            "image_id": 27,
            "category_id": 10,
            "bbox": [
                778.0001920000001,
                908.998912,
                352.99993599999993,
                333.99961600000006
            ],
            "area": 117901.84307202458
        },
        {
            "id": 36,
            "image_id": 28,
            "category_id": 10,
            "bbox": [
                916.0007680000001,
                838.9987840000001,
                356.0012799999999,
                362.0008959999998
            ],
            "area": 128872.78233714677
        },
        {
            "id": 37,
            "image_id": 29,
            "category_id": 10,
            "bbox": [
                940.9994880000002,
                957.000256,
                352.99993599999993,
                362.000896
            ],
            "area": 127786.29311994264
        },
        {
            "id": 38,
            "image_id": 30,
            "category_id": 10,
            "bbox": [
                1662.9996800000001,
                993.0012160000001,
                356.00127999999995,
                324.0002559999998
            ],
            "area": 115344.5058563276
        },
        {
            "id": 39,
            "image_id": 31,
            "category_id": 11,
            "bbox": [
                963.001664,
                921.00128,
                239.99948800000038,
                216.9994240000001
            ],
            "area": 52079.750656295015
        },
        {
            "id": 40,
            "image_id": 32,
            "category_id": 11,
            "bbox": [
                958.9993599999998,
                1008.0008959999999,
                233.00147200000015,
                214.00115200000005
            ],
            "area": 49862.58342569579
        },
        {
            "id": 41,
            "image_id": 33,
            "category_id": 11,
            "bbox": [
                1595.9987199999998,
                1073.999104,
                237.00121599999989,
                185.00147200000015
            ],
            "area": 43845.573825789965
        },
        {
            "id": 42,
            "image_id": 34,
            "category_id": 11,
            "bbox": [
                899.0001279999999,
                1010.0005759999998,
                216.99942400000006,
                210.00140800000008
            ],
            "area": 45570.18457518902
        },
        {
            "id": 43,
            "image_id": 35,
            "category_id": 11,
            "bbox": [
                1114.0012159999999,
                1009.0015359999998,
                247.00057599999994,
                191.99948800000038
            ],
            "area": 47423.98412770517
        },
        {
            "id": 44,
            "image_id": 36,
            "category_id": 7,
            "bbox": [
                1023.999744,
                1058.998528,
                82.00038399999994,
                88.0
            ],
            "area": 7216.033791999995
        },
        {
            "id": 45,
            "image_id": 37,
            "category_id": 7,
            "bbox": [
                1109.000192,
                1116.999424,
                84.00025600000002,
                86.00012800000013
            ],
            "area": 7224.032768032781
        },
        {
            "id": 46,
            "image_id": 38,
            "category_id": 7,
            "bbox": [
                981.9997440000002,
                1033.0001919999997,
                76.99916799999983,
                76.00076800000011
            ],
            "area": 5851.995903361019
        },
        {
            "id": 47,
            "image_id": 39,
            "category_id": 7,
            "bbox": [
                971.0014079999997,
                1061.000384,
                82.99878400000011,
                91.00134400000024
            ],
            "area": 7553.000894365727
        },
        {
            "id": 48,
            "image_id": 40,
            "category_id": 7,
            "bbox": [
                995.0001920000001,
                1052.0016,
                84.00025600000004,
                93.99961600000006
            ],
            "area": 7895.991807901704
        },
        {
            "id": 49,
            "image_id": 41,
            "category_id": 7,
            "bbox": [
                1056.000384,
                1073.000448,
                97.99936000000025,
                101.00070400000004
            ],
            "area": 9898.004351549469
        },
        {
            "id": 50,
            "image_id": 42,
            "category_id": 7,
            "bbox": [
                979.999104,
                1093.9999999999998,
                103.99897599999986,
                93.00121599999989
            ],
            "area": 9672.03123075479
        },
        {
            "id": 51,
            "image_id": 43,
            "category_id": 7,
            "bbox": [
                1001.998912,
                1094.000256,
                82.00038399999994,
                86.99852799999985
            ],
            "area": 7133.912703434735
        },
        {
            "id": 52,
            "image_id": 44,
            "category_id": 7,
            "bbox": [
                1010.998656,
                1044.999424,
                88.0,
                84.00025599999981
            ],
            "area": 7392.022527999983
        },
        {
            "id": 53,
            "image_id": 45,
            "category_id": 7,
            "bbox": [
                1016.99968,
                1103.00032,
                84.00025600000004,
                86.00012800000013
            ],
            "area": 7224.032768032782
        },
        {
            "id": 54,
            "image_id": 45,
            "category_id": 7,
            "bbox": [
                968.9996799999999,
                1130.0001279999997,
                78.99904000000015,
                91.00134400000002
            ],
            "area": 7189.018814709775
        },
        {
            "id": 55,
            "image_id": 46,
            "category_id": 7,
            "bbox": [
                1090.0017919999998,
                1974.999808,
                101.99910399999999,
                91.00134400000024
            ],
            "area": 9282.0555507958
        },
        {
            "id": 56,
            "image_id": 46,
            "category_id": 7,
            "bbox": [
                1520.000384,
                1878.999808,
                74.99929599999996,
                78.0006400000002
            ],
            "area": 5849.993087549452
        },
        {
            "id": 57,
            "image_id": 47,
            "category_id": 7,
            "bbox": [
                1201.0014720000001,
                479.00108799999987,
                89.99987199999987,
                103.00057600000002
            ],
            "area": 9270.03865592626
        },
        {
            "id": 58,
            "image_id": 48,
            "category_id": 7,
            "bbox": [
                1104.001472,
                1060.998848,
                99.99923199999989,
                103.00057599999991
            ],
            "area": 10299.978495557612
        },
        {
            "id": 59,
            "image_id": 49,
            "category_id": 7,
            "bbox": [
                1030.99872,
                1079.0005760000001,
                88.0,
                105.99884799999973
            ],
            "area": 9327.898623999976
        },
        {
            "id": 60,
            "image_id": 50,
            "category_id": 7,
            "bbox": [
                997.9993599999998,
                1133.999232,
                86.00012800000013,
                82.00038400000017
            ],
            "area": 7052.0435200491775
        },
        {
            "id": 61,
            "image_id": 51,
            "category_id": 7,
            "bbox": [
                660.9991679999999,
                1127.0018560000003,
                91.00134400000002,
                84.99865599999998
            ],
            "area": 7734.991934193664
        },
        {
            "id": 62,
            "image_id": 51,
            "category_id": 7,
            "bbox": [
                1171.00032,
                1000.9991680000002,
                93.99961599999983,
                97.00095999999985
            ],
            "area": 9118.05299163133
        },
        {
            "id": 63,
            "image_id": 52,
            "category_id": 7,
            "bbox": [
                2343.9420084705885,
                2916.438779999999,
                111.12014305882347,
                134.12116000000083
            ],
            "area": 14903.562486415445
        },
        {
            "id": 64,
            "image_id": 52,
            "category_id": 7,
            "bbox": [
                3213.938552470588,
                1896.4347000000007,
                98.11943905882413,
                117.12388000000036
            ],
            "area": 11492.129405993064
        },
        {
            "id": 65,
            "image_id": 52,
            "category_id": 7,
            "bbox": [
                2077.9375284705884,
                2070.4385399999996,
                98.1194390588231,
                132.12196000000043
            ],
            "area": 12963.732602552305
        },
        {
            "id": 66,
            "image_id": 53,
            "category_id": 7,
            "bbox": [
                976.0003839999999,
                1062.9993600000003,
                107.0003200000001,
                91.99974399999996
            ],
            "area": 9844.002047918086
        },
        {
            "id": 67,
            "image_id": 54,
            "category_id": 7,
            "bbox": [
                1033.00032,
                1108.999808,
                95.99948799999993,
                91.99974399999996
            ],
            "area": 8831.928320131063
        },
        {
            "id": 68,
            "image_id": 54,
            "category_id": 7,
            "bbox": [
                625.9987199999999,
                1148.00192,
                82.00038400000005,
                78.99903999999992
            ],
            "area": 6477.9516156313575
        },
        {
            "id": 69,
            "image_id": 54,
            "category_id": 7,
            "bbox": [
                1024.000896,
                1669.0008319999997,
                84.99865599999998,
                82.99878400000034
            ],
            "area": 7054.785089634332
        },
        {
            "id": 70,
            "image_id": 55,
            "category_id": 7,
            "bbox": [
                1070.9990400000002,
                1034.998528,
                78.99903999999992,
                74.00089599999978
            ],
            "area": 5845.999743139817
        },
        {
            "id": 71,
            "image_id": 56,
            "category_id": 7,
            "bbox": [
                309.001984,
                1172.9996800000001,
                86.99852800000008,
                84.00025600000004
            ],
            "area": 7307.898623623178
        },
        {
            "id": 72,
            "image_id": 57,
            "category_id": 7,
            "bbox": [
                1097.999104,
                1060.0002559999998,
                86.00012800000013,
                86.99852799999985
            ],
            "area": 7481.884543811582
        },
        {
            "id": 73,
            "image_id": 58,
            "category_id": 7,
            "bbox": [
                989.0007679999999,
                1092.0010879999998,
                91.99974400000019,
                84.99865599999998
            ],
            "area": 7819.854592344079
        },
        {
            "id": 74,
            "image_id": 59,
            "category_id": 7,
            "bbox": [
                1045.998912,
                1097.001408,
                72.99942400000009,
                76.99916799999983
            ],
            "area": 5620.894912479226
        },
        {
            "id": 75,
            "image_id": 59,
            "category_id": 7,
            "bbox": [
                1136.000832,
                454.99948799999993,
                88.0,
                82.00038400000017
            ],
            "area": 7216.033792000015
        },
        {
            "id": 76,
            "image_id": 60,
            "category_id": 7,
            "bbox": [
                1149.00128,
                1168.9990400000002,
                86.00012800000013,
                97.99935999999978
            ],
            "area": 8427.957503918075
        },
        {
            "id": 77,
            "image_id": 61,
            "category_id": 7,
            "bbox": [
                1030.999296,
                1131.9982080000002,
                82.00038399999994,
                91.00134400000002
            ],
            "area": 7462.145152516092
        },
        {
            "id": 78,
            "image_id": 62,
            "category_id": 7,
            "bbox": [
                1098.9995519999998,
                1060.000576,
                91.99974400000019,
                86.99852799999985
            ],
            "area": 8003.842304376835
        },
        {
            "id": 79,
            "image_id": 63,
            "category_id": 7,
            "bbox": [
                778.9996159999998,
                1057.999872,
                72.99942400000009,
                78.99903999999992
            ],
            "area": 5766.884416552962
        },
        {
            "id": 80,
            "image_id": 64,
            "category_id": 7,
            "bbox": [
                941.0020480000001,
                1024.9989759999999,
                86.99852799999985,
                78.99904000000015
            ],
            "area": 6872.800193413122
        },
        {
            "id": 81,
            "image_id": 65,
            "category_id": 2,
            "bbox": [
                964.9990400000003,
                780.0007039999999,
                80.99891199999979,
                99.99923199999989
            ],
            "area": 8099.828992835554
        },
        {
            "id": 82,
            "image_id": 66,
            "category_id": 2,
            "bbox": [
                1027.0000640000003,
                1108.0017280000002,
                80.00051199999984,
                84.99865599999976
            ],
            "area": 6799.93599931184
        },
        {
            "id": 83,
            "image_id": 66,
            "category_id": 2,
            "bbox": [
                1373.9993600000003,
                1912.9993600000003,
                93.99961600000029,
                76.00076800000011
            ],
            "area": 7144.04300770512
        },
        {
            "id": 84,
            "image_id": 67,
            "category_id": 2,
            "bbox": [
                1029.9990400000002,
                1078.9986559999998,
                91.00134399999979,
                97.00096000000008
            ],
            "area": 8827.217729290227
        },
        {
            "id": 85,
            "image_id": 68,
            "category_id": 2,
            "bbox": [
                907.9995520000001,
                924.001024,
                103.99897600000008,
                89.99987199999987
            ],
            "area": 9359.894528131066
        },
        {
            "id": 86,
            "image_id": 68,
            "category_id": 7,
            "bbox": [
                1447.9987840000001,
                1135.9997440000004,
                93.00121599999989,
                93.99961599999983
            ],
            "area": 8742.078591533029
        },
        {
            "id": 87,
            "image_id": 69,
            "category_id": 2,
            "bbox": [
                1253.0000639999998,
                1454.0002559999998,
                80.99891199999979,
                91.00134400000024
            ],
            "area": 7371.009854537729
        },
        {
            "id": 88,
            "image_id": 69,
            "category_id": 2,
            "bbox": [
                902.0010240000001,
                950.998656,
                86.99852799999962,
                93.00121599999989
            ],
            "area": 8090.968894210003
        },
        {
            "id": 89,
            "image_id": 69,
            "category_id": 2,
            "bbox": [
                1240.999296,
                565.00032,
                97.00095999999985,
                86.00012800000002
            ],
            "area": 8342.09497612287
        },
        {
            "id": 90,
            "image_id": 69,
            "category_id": 2,
            "bbox": [
                1531.000704,
                507.99936,
                76.99916799999983,
                101.99910399999999
            ],
            "area": 7853.846144745454
        },
        {
            "id": 91,
            "image_id": 69,
            "category_id": 2,
            "bbox": [
                1713.0013439999998,
                1508.9998079999998,
                86.00012800000013,
                89.00147200000015
            ],
            "area": 7654.137984188441
        },
        {
            "id": 92,
            "image_id": 70,
            "category_id": 2,
            "bbox": [
                1328.000384,
                1328.99968,
                89.00147200000038,
                91.00134400000023
            ],
            "area": 8099.253569978423
        },
        {
            "id": 93,
            "image_id": 71,
            "category_id": 2,
            "bbox": [
                1025.999104,
                1054.000896,
                82.99878400000011,
                95.99948799999993
            ],
            "area": 7967.840768622597
        },
        {
            "id": 94,
            "image_id": 72,
            "category_id": 2,
            "bbox": [
                1051.0014720000001,
                1062.9998080000003,
                95.99948800000016,
                80.99891199999979
            ],
            "area": 7775.854080557048
        },
        {
            "id": 95,
            "image_id": 73,
            "category_id": 2,
            "bbox": [
                1087.999616,
                1122.999936,
                95.00108799999998,
                95.99948800000016
            ],
            "area": 9120.055807442957
        },
        {
            "id": 96,
            "image_id": 74,
            "category_id": 2,
            "bbox": [
                939.9994239999997,
                1267.998528,
                95.99948800000016,
                80.00051200000007
            ],
            "area": 7680.008191737876
        },
        {
            "id": 97,
            "image_id": 75,
            "category_id": 2,
            "bbox": [
                998.9992960000001,
                1055.99872,
                86.99852799999985,
                89.99987199999987
            ],
            "area": 7829.8563841883915
        },
        {
            "id": 98,
            "image_id": 76,
            "category_id": 2,
            "bbox": [
                1057.9996799999997,
                1079.0018559999996,
                99.00083199999995,
                76.99916800000028
            ],
            "area": 7622.9816953078
        },
        {
            "id": 99,
            "image_id": 77,
            "category_id": 2,
            "bbox": [
                787.9989120000001,
                1073.999616,
                78.00063999999998,
                93.00121599999989
            ],
            "area": 7254.154368778229
        },
        {
            "id": 100,
            "image_id": 77,
            "category_id": 2,
            "bbox": [
                1044.0009599999998,
                1067.998464,
                80.99891200000002,
                95.00108799999998
            ],
            "area": 7694.9847668162565
        },
        {
            "id": 101,
            "image_id": 78,
            "category_id": 2,
            "bbox": [
                1096.999168,
                1081.0000000000002,
                84.00025599999981,
                88.0
            ],
            "area": 7392.022527999983
        },
        {
            "id": 102,
            "image_id": 79,
            "category_id": 3,
            "bbox": [
                961.999808,
                994.0011519999999,
                147.00083199999995,
                134.00012800000013
            ],
            "area": 19698.130304106508
        },
        {
            "id": 103,
            "image_id": 80,
            "category_id": 3,
            "bbox": [
                1013.0009599999996,
                963.9984640000002,
                130.00038400000017,
                128.00051199999973
            ],
            "area": 16640.115712196595
        },
        {
            "id": 104,
            "image_id": 81,
            "category_id": 3,
            "bbox": [
                1011.998528,
                1028.000512,
                141.00121599999989,
                136.0
            ],
            "area": 19176.165375999983
        },
        {
            "id": 105,
            "image_id": 82,
            "category_id": 3,
            "bbox": [
                932.000512,
                1059.0018559999999,
                143.99948800000016,
                134.99852799999985
            ],
            "area": 19439.718912753662
        },
        {
            "id": 106,
            "image_id": 83,
            "category_id": 2,
            "bbox": [
                1009.99776,
                1068.9982719999998,
                89.00147200000013,
                89.00147200000038
            ],
            "area": 7921.26201816683
        },
        {
            "id": 107,
            "image_id": 83,
            "category_id": 2,
            "bbox": [
                1320.0009599999998,
                1650.001024,
                78.0006400000002,
                89.99987199999987
            ],
            "area": 7020.047615918088
        },
        {
            "id": 108,
            "image_id": 84,
            "category_id": 2,
            "bbox": [
                751.999744,
                981.9988480000001,
                78.99903999999992,
                91.99974400000019
            ],
            "area": 7267.891456245768
        },
        {
            "id": 109,
            "image_id": 85,
            "category_id": 7,
            "bbox": [
                957.0002559999999,
                1020.0010240000003,
                86.99852799999985,
                76.99916799999983
            ],
            "area": 6698.814273224678
        },
        {
            "id": 110,
            "image_id": 85,
            "category_id": 7,
            "bbox": [
                554.0014719999999,
                1411.0021120000001,
                84.99865599999998,
                84.99865599999998
            ],
            "area": 7224.771521806333
        },
        {
            "id": 111,
            "image_id": 85,
            "category_id": 7,
            "bbox": [
                742.0001920000001,
                1473.001216,
                82.99878400000011,
                84.99865600000021
            ],
            "area": 7054.785089634332
        },
        {
            "id": 112,
            "image_id": 86,
            "category_id": 7,
            "bbox": [
                1127.9995519999995,
                795.0003839999999,
                63.99846400000024,
                66.00140800000008
            ],
            "area": 4223.988733837333
        },
        {
            "id": 113,
            "image_id": 86,
            "category_id": 7,
            "bbox": [
                248.0005760000001,
                1024.999488,
                82.00038400000005,
                74.99929599999996
            ],
            "area": 6149.971071729665
        },
        {
            "id": 114,
            "image_id": 86,
            "category_id": 7,
            "bbox": [
                873.0005120000002,
                1031.9990400000002,
                72.00102399999992,
                78.00063999999975
            ],
            "area": 5616.125952655335
        },
        {
            "id": 115,
            "image_id": 87,
            "category_id": 7,
            "bbox": [
                951.9994879999999,
                1146.0006400000002,
                74.99929599999996,
                76.00076800000011
            ],
            "area": 5700.004095459333
        },
        {
            "id": 116,
            "image_id": 87,
            "category_id": 7,
            "bbox": [
                1164.9981440000001,
                883.998976,
                70.00115199999982,
                76.00076800000011
            ],
            "area": 5320.14131288473
        },
        {
            "id": 117,
            "image_id": 88,
            "category_id": 3,
            "bbox": [
                1736.0009599999998,
                1645.9993600000003,
                128.99891200000047,
                120.99942400000009
            ],
            "area": 15608.794048626756
        },
        {
            "id": 118,
            "image_id": 88,
            "category_id": 7,
            "bbox": [
                454.99999999999994,
                763.0005759999998,
                84.99865599999998,
                82.00038400000005
            ],
            "area": 6969.9224314839075
        },
        {
            "id": 119,
            "image_id": 88,
            "category_id": 7,
            "bbox": [
                495.00051200000007,
                435.000064,
                72.99942400000009,
                80.99891200000013
            ],
            "area": 5912.873920626705
        },
        {
            "id": 120,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                593.9999359999999,
                1084.001216,
                76.99916800000015,
                80.00051199999984
            ],
            "area": 6159.972863574017
        },
        {
            "id": 121,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                879.0001279999999,
                937.999808,
                74.99929599999996,
                76.99916799999983
            ],
            "area": 5774.883392585712
        },
        {
            "id": 122,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                855.0016639999998,
                1363.000256,
                78.99904000000015,
                74.99929599999996
            ],
            "area": 5924.872384675848
        },
        {
            "id": 123,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                982.9996160000002,
                1415.0,
                63.00006399999984,
                72.00102400000014
            ],
            "area": 4536.069120065534
        },
        {
            "id": 124,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                1057.0010240000001,
                1032.9983359999999,
                70.99955199999975,
                70.00115200000005
            ],
            "area": 4970.05043148389
        },
        {
            "id": 125,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                1092.00032,
                1059.998144,
                74.99929599999996,
                70.00115200000027
            ],
            "area": 5250.03711918901
        },
        {
            "id": 126,
            "image_id": 89,
            "category_id": 7,
            "bbox": [
                1114.000448,
                1991.0,
                72.99942400000009,
                78.9990399999997
            ],
            "area": 5766.8844165529445
        },
        {
            "id": 127,
            "image_id": 90,
            "category_id": 7,
            "bbox": [
                499.0001920000001,
                934.9987839999999,
                82.99878400000011,
                86.00012800000013
            ],
            "area": 7137.906047844373
        },
        {
            "id": 128,
            "image_id": 90,
            "category_id": 7,
            "bbox": [
                749.001088,
                1237.0009599999996,
                82.00038399999994,
                78.0006400000002
            ],
            "area": 6396.082432245772
        },
        {
            "id": 129,
            "image_id": 90,
            "category_id": 7,
            "bbox": [
                1607.9983359999997,
                1417.001728,
                72.00102399999969,
                72.99942400000009
            ],
            "area": 5256.03327941016
        },
        {
            "id": 130,
            "image_id": 90,
            "category_id": 7,
            "bbox": [
                1040.9992960000004,
                253.00096,
                80.00051199999984,
                80.00051200000001
            ],
            "area": 6400.081920262132
        },
        {
            "id": 131,
            "image_id": 91,
            "category_id": 7,
            "bbox": [
                1164.0012800000002,
                879.9992319999999,
                82.99878400000011,
                80.00051199999984
            ],
            "area": 6639.945215377405
        },
        {
            "id": 132,
            "image_id": 91,
            "category_id": 7,
            "bbox": [
                1203.0018559999999,
                1124.000512,
                76.99916800000028,
                78.00063999999996
            ],
            "area": 6005.984383467539
        },
        {
            "id": 133,
            "image_id": 91,
            "category_id": 7,
            "bbox": [
                1033.9988479999997,
                993.001216,
                70.00115200000027,
                82.00038399999994
            ],
            "area": 5740.1213444423865
        },
        {
            "id": 134,
            "image_id": 91,
            "category_id": 7,
            "bbox": [
                1297.001984,
                1024.0007679999999,
                59.99872000000005,
                64.99993599999993
            ],
            "area": 3899.912960081919
        },
        {
            "id": 135,
            "image_id": 92,
            "category_id": 7,
            "bbox": [
                768.9986560000001,
                1811.999872,
                74.0008959999999,
                78.00063999999996
            ],
            "area": 5772.11724857343
        },
        {
            "id": 136,
            "image_id": 93,
            "category_id": 7,
            "bbox": [
                656.999488,
                1551.0003840000002,
                78.00063999999998,
                76.99916799999983
            ],
            "area": 6005.984383467505
        },
        {
            "id": 137,
            "image_id": 93,
            "category_id": 7,
            "bbox": [
                1103.998528,
                1706.9996159999998,
                76.00076800000011,
                72.99942400000009
            ],
            "area": 5548.012287557646
        },
        {
            "id": 138,
            "image_id": 94,
            "category_id": 7,
            "bbox": [
                833.0011520000003,
                217.00051200000001,
                80.00051199999973,
                76.00076799999994
            ],
            "area": 6080.10035239319
        },
        {
            "id": 139,
            "image_id": 95,
            "category_id": 3,
            "bbox": [
                956.9995519999999,
                1010.9996160000002,
                112.99993599999993,
                107.99872000000005
            ],
            "area": 12203.848448081919
        },
        {
            "id": 140,
            "image_id": 96,
            "category_id": 3,
            "bbox": [
                794.9395764705883,
                1304.4365800000003,
                145.1179670588235,
                149.12331999999992
            ],
            "area": 21640.473039462384
        },
        {
            "id": 141,
            "image_id": 96,
            "category_id": 3,
            "bbox": [
                1148.9430324705884,
                1045.43818,
                121.1164310588236,
                163.12588000000005
            ],
            "area": 19757.224398929935
        },
        {
            "id": 142,
            "image_id": 96,
            "category_id": 3,
            "bbox": [
                1418.9411124705882,
                607.4379399999998,
                106.11892705882337,
                136.12444000000002
            ],
            "area": 14445.37951928318
        },
        {
            "id": 143,
            "image_id": 97,
            "category_id": 3,
            "bbox": [
                1006.9402804705879,
                1049.4362200000003,
                121.11643105882376,
                144.1253200000001
            ],
            "area": 17455.944383610928
        },
        {
            "id": 144,
            "image_id": 98,
            "category_id": 3,
            "bbox": [
                994.9428404705883,
                1010.43526,
                121.1164310588236,
                133.12563999999998
            ],
            "area": 16123.702399221766
        },
        {
            "id": 145,
            "image_id": 99,
            "category_id": 3,
            "bbox": [
                987.9404084705881,
                980.4347400000001,
                108.11879905882371,
                141.12651999999977
            ],
            "area": 15258.429857751042
        },
        {
            "id": 146,
            "image_id": 100,
            "category_id": 3,
            "bbox": [
                977.9424564705884,
                1068.4368199999997,
                125.1161750588234,
                143.12572000000023
            ],
            "area": 17907.342638940172
        },
        {
            "id": 147,
            "image_id": 101,
            "category_id": 3,
            "bbox": [
                1453.9409844705876,
                1295.4392600000003,
                112.11854305882383,
                157.12420000000006
            ],
            "area": 17616.536383283255
        },
        {
            "id": 148,
            "image_id": 101,
            "category_id": 6,
            "bbox": [
                951.9423924705883,
                1008.43982,
                77.11617505882339,
                97.12372000000022
            ],
            "area": 7489.809793884163
        },
        {
            "id": 149,
            "image_id": 102,
            "category_id": 6,
            "bbox": [
                979.9403444705881,
                1059.43506,
                88.1170070588236,
                112.12587999999992
            ],
            "area": 9880.196959436802
        },
        {
            "id": 150,
            "image_id": 103,
            "category_id": 6,
            "bbox": [
                1013.9409204705884,
                1032.43986,
                90.11687905882341,
                118.12348000000027
            ],
            "area": 10644.91936116737
        },
        {
            "id": 151,
            "image_id": 104,
            "category_id": 3,
            "bbox": [
                977.9414324705882,
                1098.43658,
                100.11623905882348,
                136.12444000000002
            ],
            "area": 13628.266976788476
        },
        {
            "id": 152,
            "image_id": 104,
            "category_id": 3,
            "bbox": [
                1507.942840470588,
                546.4370600000001,
                144.11649505882352,
                158.1237999999998
            ],
            "area": 22788.247841382366
        },
        {
            "id": 153,
            "image_id": 104,
            "category_id": 3,
            "bbox": [
                1327.9405364705883,
                1075.43558,
                92.11675105882357,
                135.1248399999998
            ],
            "area": 12447.261248143348
        },
        {
            "id": 154,
            "image_id": 105,
            "category_id": 3,
            "bbox": [
                965.9423924705883,
                898.4376599999999,
                132.11726305882348,
                157.12420000000006
            ],
            "area": 20758.8192643072
        },
        {
            "id": 155,
            "image_id": 105,
            "category_id": 3,
            "bbox": [
                1690.9405364705883,
                1020.4378199999999,
                128.11751905882335,
                142.12612000000001
            ],
            "area": 18208.845887856616
        },
        {
            "id": 156,
            "image_id": 105,
            "category_id": 6,
            "bbox": [
                406.94130447058825,
                951.4368600000001,
                75.1163030588235,
                100.1265999999999
            ],
            "area": 7521.14002984959
        },
        {
            "id": 157,
            "image_id": 106,
            "category_id": 3,
            "bbox": [
                1124.9400884705888,
                1099.43786,
                118.11815905882344,
                150.12700000000012
            ],
            "area": 17732.724865024
        },
        {
            "id": 158,
            "image_id": 106,
            "category_id": 3,
            "bbox": [
                1220.9400884705883,
                970.4384599999997,
                113.11694305882351,
                148.12371999999974
            ],
            "area": 16755.302400901088
        },
        {
            "id": 159,
            "image_id": 106,
            "category_id": 6,
            "bbox": [
                778.9422644705883,
                1161.43754,
                90.11687905882341,
                105.12460000000002
            ],
            "area": 9473.500864307189
        },
        {
            "id": 160,
            "image_id": 107,
            "category_id": 6,
            "bbox": [
                1069.9398964705883,
                1046.4396599999998,
                79.11911905882367,
                106.12419999999963
            ],
            "area": 8396.453214822386
        },
        {
            "id": 161,
            "image_id": 108,
            "category_id": 3,
            "bbox": [
                773.9404084705883,
                1174.4389,
                148.11623905882348,
                154.12539999999973
            ],
            "area": 22828.474591436752
        },
        {
            "id": 162,
            "image_id": 108,
            "category_id": 3,
            "bbox": [
                1643.940024470588,
                1337.4369399999998,
                129.1189910588235,
                166.12468000000007
            ],
            "area": 21449.851071569923
        },
        {
            "id": 163,
            "image_id": 109,
            "category_id": 3,
            "bbox": [
                1052.9404084705882,
                1024.4379800000002,
                127.11911905882366,
                155.12499999999994
            ],
            "area": 19719.353344000014
        },
        {
            "id": 164,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                814.9418164705883,
                783.4388999999998,
                82.11739105882364,
                105.12460000000002
            ],
            "area": 8632.557888102414
        },
        {
            "id": 165,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                1448.939640470588,
                965.4395400000001,
                81.11899105882364,
                107.12379999999985
            ],
            "area": 8689.7745743872
        },
        {
            "id": 166,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                1366.9418164705883,
                1196.4369000000002,
                88.1170070588236,
                99.127
            ],
            "area": 8734.774558720006
        },
        {
            "id": 167,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                1401.939576470588,
                1557.4353000000003,
                79.11911905882367,
                103.1253999999996
            ],
            "area": 8159.190800588783
        },
        {
            "id": 168,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                1491.9414964705884,
                1549.4364600000001,
                80.11751905882352,
                95.1245200000001
            ],
            "area": 7621.140544061447
        },
        {
            "id": 169,
            "image_id": 110,
            "category_id": 2,
            "bbox": [
                1506.940536470588,
                1904.43726,
                77.1161750588234,
                106.12419999999993
            ],
            "area": 8183.892385177581
        },
        {
            "id": 170,
            "image_id": 111,
            "category_id": 2,
            "bbox": [
                872.9428404705882,
                940.4389399999997,
                86.11713505882362,
                97.12372000000022
            ],
            "area": 8364.016512655387
        },
        {
            "id": 171,
            "image_id": 111,
            "category_id": 2,
            "bbox": [
                654.9429684705884,
                1258.44026,
                96.11649505882335,
                98.12331999999981
            ],
            "area": 9431.269601935324
        },
        {
            "id": 172,
            "image_id": 111,
            "category_id": 2,
            "bbox": [
                1436.940536470588,
                866.43794,
                86.11713505882379,
                109.12299999999995
            ],
            "area": 9397.360129024024
        },
        {
            "id": 173,
            "image_id": 112,
            "category_id": 2,
            "bbox": [
                887.9427764705881,
                673.4375799999999,
                111.11707105882354,
                119.12307999999986
            ],
            "area": 13236.607745105906
        },
        {
            "id": 174,
            "image_id": 112,
            "category_id": 3,
            "bbox": [
                658.9420724705884,
                1486.4387800000004,
                110.11867105882351,
                124.12515999999937
            ],
            "area": 13668.497664163768
        },
        {
            "id": 175,
            "image_id": 112,
            "category_id": 2,
            "bbox": [
                1785.9406004705882,
                1113.4390600000004,
                83.11886305882328,
                92.12571999999979
            ],
            "area": 7657.38510487548
        },
        {
            "id": 176,
            "image_id": 113,
            "category_id": 2,
            "bbox": [
                735.9424564705882,
                1223.4374200000004,
                76.11777505882354,
                115.12467999999994
            ],
            "area": 8763.034495959037
        },
        {
            "id": 177,
            "image_id": 113,
            "category_id": 2,
            "bbox": [
                836.9406004705884,
                912.4394200000002,
                84.11726305882348,
                104.12499999999982
            ],
            "area": 8758.710015999979
        },
        {
            "id": 178,
            "image_id": 113,
            "category_id": 2,
            "bbox": [
                1153.9402804705878,
                1281.4366599999998,
                81.11899105882364,
                92.12571999999979
            ],
            "area": 7473.1454569676725
        },
        {
            "id": 179,
            "image_id": 113,
            "category_id": 2,
            "bbox": [
                1495.9429684705883,
                1447.4355400000002,
                75.11630305882326,
                101.1261999999998
            ],
            "area": 7596.226286387158
        },
        {
            "id": 180,
            "image_id": 113,
            "category_id": 3,
            "bbox": [
                1203.9416884705881,
                153.43702000000008,
                98.11636705882351,
                126.12436000000007
            ],
            "area": 12374.864000819205
        },
        {
            "id": 181,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1022.9422004705882,
                1102.4379000000001,
                76.11777505882372,
                100.1265999999999
            ],
            "area": 7621.414016204812
        },
        {
            "id": 182,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                652.9413044705882,
                895.4391000000004,
                92.11675105882357,
                88.1232399999999
            ],
            "area": 8117.6265615769535
        },
        {
            "id": 183,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1693.9422644705883,
                1309.43874,
                77.11617505882339,
                96.1241199999997
            ],
            "area": 7412.724465295324
        },
        {
            "id": 184,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1927.9411124705885,
                1507.43706,
                92.11675105882323,
                98.12332000000012
            ],
            "area": 9038.801441505262
        },
        {
            "id": 185,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1155.9429044705882,
                1689.4377000000004,
                90.11687905882341,
                105.12459999999973
            ],
            "area": 9473.500864307163
        },
        {
            "id": 186,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1008.9415604705885,
                1564.4387400000003,
                87.11860705882341,
                96.1241200000003
            ],
            "area": 8374.199439155216
        },
        {
            "id": 187,
            "image_id": 114,
            "category_id": 2,
            "bbox": [
                1235.9408564705884,
                1937.4384600000003,
                73.1164310588236,
                97.12371999999931
            ],
            "area": 7101.339777556435
        },
        {
            "id": 188,
            "image_id": 114,
            "category_id": 7,
            "bbox": [
                882.9419444705882,
                459.4380600000002,
                60.1187990588237,
                84.12483999999996
            ],
            "area": 5057.484351815692
        },
        {
            "id": 189,
            "image_id": 115,
            "category_id": 2,
            "bbox": [
                1478.9414324705883,
                1833.4362199999998,
                83.11886305882328,
                100.1265999999999
            ],
            "area": 8322.409153945566
        },
        {
            "id": 190,
            "image_id": 115,
            "category_id": 2,
            "bbox": [
                1826.9406644705884,
                1512.4361000000006,
                95.11809505882317,
                107.12379999999985
            ],
            "area": 10189.411791462348
        },
        {
            "id": 191,
            "image_id": 115,
            "category_id": 2,
            "bbox": [
                1480.9413044705882,
                506.4366199999999,
                82.11739105882315,
                111.12628000000002
            ],
            "area": 9125.40019167228
        },
        {
            "id": 192,
            "image_id": 115,
            "category_id": 7,
            "bbox": [
                1050.9411764705885,
                1089.43802,
                69.11668705882364,
                90.12651999999997
            ],
            "area": 6229.246478540808
        },
        {
            "id": 193,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                943.9406644705881,
                854.4380600000002,
                76.11777505882372,
                115.12467999999994
            ],
            "area": 8763.034495959058
        },
        {
            "id": 194,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                973.9418164705883,
                986.4362599999998,
                88.1170070588236,
                107.12379999999999
            ],
            "area": 9439.428640768007
        },
        {
            "id": 195,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                451.94143247058815,
                1624.43606,
                93.11822305882362,
                93.12532
            ],
            "area": 8671.664320184329
        },
        {
            "id": 196,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                1250.9425204705883,
                1066.4369,
                78.11764705882354,
                109.12299999999996
            ],
            "area": 8524.431999999997
        },
        {
            "id": 197,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                1296.9426484705884,
                605.4397399999999,
                94.11662305882354,
                95.1245200000001
            ],
            "area": 8952.79859249153
        },
        {
            "id": 198,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                1539.9409204705883,
                104.43817999999996,
                82.11739105882349,
                114.12507999999997
            ],
            "area": 9371.653823979512
        },
        {
            "id": 199,
            "image_id": 116,
            "category_id": 2,
            "bbox": [
                1097.9400244705882,
                1856.4391399999997,
                88.1170070588236,
                92.12572000000009
            ],
            "area": 8117.842719539214
        },
        {
            "id": 200,
            "image_id": 117,
            "category_id": 3,
            "bbox": [
                1004.9409844705883,
                1378.4363,
                119.11655905882328,
                133.12563999999966
            ],
            "area": 15857.468159303608
        },
        {
            "id": 201,
            "image_id": 118,
            "category_id": 3,
            "bbox": [
                1545.9412404705886,
                922.4348200000004,
                130.11739105882313,
                141.1265199999998
            ],
            "area": 18363.014591610798
        },
        {
            "id": 202,
            "image_id": 118,
            "category_id": 2,
            "bbox": [
                682.9396404705884,
                1246.4357800000002,
                89.1184790588234,
                101.1262000000001
            ],
            "area": 9012.213136998394
        },
        {
            "id": 203,
            "image_id": 118,
            "category_id": 2,
            "bbox": [
                521.9407284705882,
                588.43786,
                94.11662305882354,
                110.12667999999981
            ],
            "area": 10364.751230279662
        },
        {
            "id": 204,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                701.9393204705884,
                1152.4375799999998,
                83.11886305882345,
                86.1240400000001
            ],
            "area": 7158.532286832641
        },
        {
            "id": 205,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                922.9405364705882,
                1112.4393,
                81.11899105882347,
                114.12508000000034
            ],
            "area": 9257.71134410754
        },
        {
            "id": 206,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                1041.9421364705881,
                948.4375800000001,
                78.11764705882354,
                102.12580000000001
            ],
            "area": 7977.8272000000015
        },
        {
            "id": 207,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                1305.940600470588,
                608.4369,
                87.11860705882359,
                112.12587999999978
            ],
            "area": 9768.250480844787
        },
        {
            "id": 208,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                1485.9413684705883,
                953.43762,
                87.11860705882359,
                96.1241199999997
            ],
            "area": 8374.19943915518
        },
        {
            "id": 209,
            "image_id": 119,
            "category_id": 2,
            "bbox": [
                256.9416884705881,
                1436.4361800000001,
                74.11790305882349,
                112.12587999999994
            ],
            "area": 8310.535104225271
        },
        {
            "id": 210,
            "image_id": 120,
            "category_id": 2,
            "bbox": [
                694.9406644705882,
                882.4392199999999,
                81.11899105882364,
                116.12428000000016
            ],
            "area": 9419.884431032346
        },
        {
            "id": 211,
            "image_id": 120,
            "category_id": 2,
            "bbox": [
                728.9400244705884,
                490.4368999999998,
                79.11911905882367,
                127.12396000000014
            ],
            "area": 10057.93572646915
        },
        {
            "id": 212,
            "image_id": 120,
            "category_id": 2,
            "bbox": [
                1248.9405364705885,
                1179.4366999999997,
                70.11815905882327,
                111.12628000000035
            ],
            "area": 7791.970176655355
        },
        {
            "id": 213,
            "image_id": 121,
            "category_id": 10,
            "bbox": [
                759.9403444705882,
                766.4371000000001,
                390.1191830588234,
                332.1235600000001
            ],
            "area": 129567.77190178816
        },
        {
            "id": 214,
            "image_id": 122,
            "category_id": 12,
            "bbox": [
                930.9405364705884,
                952.43762,
                352.1185430588233,
                240.12364000000005
            ],
            "area": 84551.9862707814
        },
        {
            "id": 215,
            "image_id": 123,
            "category_id": 12,
            "bbox": [
                915.9422644705882,
                1009.4362600000001,
                261.11668705882363,
                314.12667999999996
            ],
            "area": 82023.71799838722
        },
        {
            "id": 216,
            "image_id": 124,
            "category_id": 10,
            "bbox": [
                565.001514,
                785.0013395,
                353.999052,
                371.99893499999996
            ],
            "area": 131687.2703350096
        },
        {
            "id": 217,
            "image_id": 124,
            "category_id": 10,
            "bbox": [
                1050.999345,
                1192.000404,
                435.00105,
                344.00014600000003
            ],
            "area": 149640.4247101533
        },
        {
            "id": 218,
            "image_id": 125,
            "category_id": 10,
            "bbox": [
                720.9405364705881,
                965.4382600000001,
                409.11643105882365,
                405.1270000000001
            ],
            "area": 165744.1123655681
        },
        {
            "id": 219,
            "image_id": 126,
            "category_id": 10,
            "bbox": [
                920.941432470588,
                1111.43786,
                313.1164310588237,
                336.1260400000002
            ],
            "area": 105246.58603073549
        },
        {
            "id": 220,
            "image_id": 127,
            "category_id": 13,
            "bbox": [
                725.9403444705881,
                1037.4383,
                376.1170070588238,
                304.12660000000034
            ],
            "area": 114387.1865589762
        },
        {
            "id": 221,
            "image_id": 128,
            "category_id": 13,
            "bbox": [
                125.94335247058822,
                606.4391799999999,
                1204.1162390588238,
                984.12388
            ],
            "area": 1184999.545153577
        },
        {
            "id": 222,
            "image_id": 129,
            "category_id": 13,
            "bbox": [
                924.9409204705883,
                981.4378599999999,
                354.11841505882364,
                143.12572000000023
            ],
            "area": 50683.45312055306
        },
        {
            "id": 223,
            "image_id": 129,
            "category_id": 13,
            "bbox": [
                614.9407924705883,
                1080.4390600000004,
                297.11745505882374,
                444.1236399999996
            ],
            "area": 131956.8856482611
        },
        {
            "id": 224,
            "image_id": 130,
            "category_id": 10,
            "bbox": [
                869.9397044705884,
                916.4383799999998,
                391.11758305882324,
                375.1267599999997
            ],
            "area": 146718.67171188715
        },
        {
            "id": 225,
            "image_id": 131,
            "category_id": 13,
            "bbox": [
                945.9394484705882,
                778.43578,
                225.1189910588235,
                238.12443999999994
            ],
            "area": 53606.333679247335
        },
        {
            "id": 226,
            "image_id": 132,
            "category_id": 10,
            "bbox": [
                735.9397044705886,
                767.4355800000001,
                408.1180310588236,
                406.12660000000005
            ],
            "area": 165747.58835261443
        },
        {
            "id": 227,
            "image_id": 133,
            "category_id": 10,
            "bbox": [
                830.9425204705881,
                1072.4346200000005,
                382.11662305882373,
                375.1267599999997
            ],
            "area": 143342.17075019772
        },
        {
            "id": 228,
            "image_id": 134,
            "category_id": 13,
            "bbox": [
                611.9427764705883,
                619.4387000000004,
                816.1164950588236,
                425.1230799999997
            ],
            "area": 346949.9580182116
        },
        {
            "id": 229,
            "image_id": 135,
            "category_id": 13,
            "bbox": [
                108.94066447058816,
                724.4358999999997,
                1795.1168150588237,
                827.1254799999999
            ],
            "area": 1484786.8573116006
        },
        {
            "id": 230,
            "image_id": 136,
            "category_id": 13,
            "bbox": [
                258.94264847058827,
                736.4388600000001,
                1743.1170710588237,
                257.12500000000017
            ],
            "area": 448198.9768960003
        },
        {
            "id": 231,
            "image_id": 137,
            "category_id": 13,
            "bbox": [
                529.9419444705882,
                296.4404600000001,
                712.1170070588238,
                1190.1230799999996
            ],
            "area": 847506.8857612289
        },
        {
            "id": 232,
            "image_id": 138,
            "category_id": 13,
            "bbox": [
                717.9429684705881,
                385.4374999999998,
                470.11713505882335,
                1157.1240400000002
            ],
            "area": 543983.8385924913
        },
        {
            "id": 233,
            "image_id": 139,
            "category_id": 10,
            "bbox": [
                860.9420724705884,
                772.4384199999998,
                311.11655905882344,
                333.1231599999999
            ],
            "area": 103640.13128200186
        },
        {
            "id": 234,
            "image_id": 140,
            "category_id": 13,
            "bbox": [
                464.9422644705882,
                848.4356999999995,
                1282.1173910588238,
                753.1265200000006
            ],
            "area": 965596.6089596119
        },
        {
            "id": 235,
            "image_id": 141,
            "category_id": 13,
            "bbox": [
                242.94239247058843,
                638.4366199999998,
                1643.1173270588238,
                479.12596000000013
            ],
            "area": 787260.1667196931
        },
        {
            "id": 236,
            "image_id": 142,
            "category_id": 13,
            "bbox": [
                1224.9404724705882,
                1077.4363799999999,
                239.11809505882314,
                339.12483999999995
            ],
            "area": 81090.88572792818
        },
        {
            "id": 237,
            "image_id": 142,
            "category_id": 13,
            "bbox": [
                601.941944470588,
                863.43834,
                209.1169430588235,
                240.12364000000005
            ],
            "area": 50213.92155295744
        },
        {
            "id": 238,
            "image_id": 143,
            "category_id": 13,
            "bbox": [
                590.9393204705882,
                400.43842000000035,
                870.1191830588236,
                957.1265199999999
            ],
            "area": 832814.1456663348
        },
        {
            "id": 239,
            "image_id": 144,
            "category_id": 10,
            "bbox": [
                874.9397044705881,
                874.4368600000004,
                362.11790305882374,
                284.12643999999995
            ],
            "area": 102887.27065636868
        },
        {
            "id": 240,
            "image_id": 145,
            "category_id": 10,
            "bbox": [
                1007.9406644705883,
                1021.4366199999998,
                325.11873505882306,
                324.1267600000002
            ],
            "area": 105379.6822099148
        },
        {
            "id": 241,
            "image_id": 145,
            "category_id": 10,
            "bbox": [
                783.942712470588,
                968.4374199999997,
                253.11719905882373,
                321.12388
            ],
            "area": 81281.97705650183
        },
        {
            "id": 242,
            "image_id": 145,
            "category_id": 10,
            "bbox": [
                890.9404724705882,
                787.43842,
                350.1186710588235,
                302.1233199999997
            ],
            "area": 105779.01529427957
        },
        {
            "id": 243,
            "image_id": 146,
            "category_id": 10,
            "bbox": [
                556.9422004705882,
                694.43598,
                335.11809505882366,
                379.12516
            ],
            "area": 127051.70140807172
        },
        {
            "id": 244,
            "image_id": 147,
            "category_id": 13,
            "bbox": [
                582.941368470588,
                579.4357399999997,
                617.1184790588239,
                479.1259600000004
            ],
            "area": 295677.48371279915
        },
        {
            "id": 245,
            "image_id": 148,
            "category_id": 13,
            "bbox": [
                628.9430324705882,
                489.4374200000001,
                595.1168150588238,
                1031.12548
            ],
            "area": 613640.1115836009
        },
        {
            "id": 246,
            "image_id": 149,
            "category_id": 12,
            "bbox": [
                906.9401524705883,
                755.4346599999999,
                295.11758305882324,
                283.12684
            ],
            "area": 83555.70871988217
        },
        {
            "id": 247,
            "image_id": 150,
            "category_id": 10,
            "bbox": [
                698.9429044705884,
                817.43786,
                330.11687905882343,
                405.1270000000004
            ],
            "area": 133739.26086246409
        },
        {
            "id": 248,
            "image_id": 151,
            "category_id": 10,
            "bbox": [
                924.9414324705884,
                678.4347399999999,
                356.1182870588238,
                396.12652000000037
            ],
            "area": 141067.89776097305
        },
        {
            "id": 249,
            "image_id": 152,
            "category_id": 10,
            "bbox": [
                670.9404084705882,
                936.4390599999998,
                378.11687905882343,
                340.12444000000016
            ],
            "area": 128606.79174443011
        },
        {
            "id": 250,
            "image_id": 153,
            "category_id": 12,
            "bbox": [
                296.9425204705882,
                1104.4382599999997,
                334.1166230588235,
                240.12364000000005
            ],
            "area": 80229.29971339265
        },
        {
            "id": 251,
            "image_id": 153,
            "category_id": 12,
            "bbox": [
                1656.9399604705882,
                630.43814,
                274.11739105882316,
                319.12467999999984
            ],
            "area": 87477.62470408175
        },
        {
            "id": 252,
            "image_id": 154,
            "category_id": 10,
            "bbox": [
                489.9417524705881,
                619.4386199999999,
                351.1170710588237,
                366.12628
            ],
            "area": 128553.18707126279
        },
        {
            "id": 253,
            "image_id": 154,
            "category_id": 10,
            "bbox": [
                510.9404084705882,
                19.43789999999986,
                357.11668705882363,
                392.1240400000002
            ],
            "area": 140034.03808092172
        },
        {
            "id": 254,
            "image_id": 154,
            "category_id": 10,
            "bbox": [
                1189.9414964705882,
                1493.43582,
                382.11662305882373,
                357.1258000000003
            ],
            "area": 136463.704703181
        },
        {
            "id": 255,
            "image_id": 154,
            "category_id": 10,
            "bbox": [
                480.9407924705882,
                1719.4351800000002,
                313.11643105882365,
                357.1258000000003
            ],
            "area": 111821.95593502733
        },
        {
            "id": 256,
            "image_id": 155,
            "category_id": 10,
            "bbox": [
                878.9406004705884,
                737.4359400000005,
                382.11662305882356,
                405.1270000000001
            ],
            "area": 154805.76114995207
        },
        {
            "id": 257,
            "image_id": 155,
            "category_id": 10,
            "bbox": [
                1613.941176470588,
                519.4374600000001,
                386.11636705882364,
                393.12364000000014
            ],
            "area": 151791.4716817409
        },
        {
            "id": 258,
            "image_id": 155,
            "category_id": 12,
            "bbox": [
                860.9402164705881,
                1254.43722,
                226.11739105882367,
                249.12411999999978
            ],
            "area": 56331.296064225266
        },
        {
            "id": 259,
            "image_id": 156,
            "category_id": 12,
            "bbox": [
                561.9424564705884,
                880.4375799999996,
                217.11643105882362,
                279.1243600000004
            ],
            "area": 60602.48486477836
        },
        {
            "id": 260,
            "image_id": 156,
            "category_id": 10,
            "bbox": [
                1154.9398324705883,
                744.4368999999998,
                218.11790305882357,
                234.12604000000002
            ],
            "area": 51067.080896266256
        },
        {
            "id": 261,
            "image_id": 157,
            "category_id": 10,
            "bbox": [
                935.9422004705888,
                795.4389,
                349.11719905882353,
                402.12411999999983
            ],
            "area": 140388.44644839418
        },
        {
            "id": 262,
            "image_id": 158,
            "category_id": 12,
            "bbox": [
                792.9390644705884,
                962.4392600000002,
                252.1187990588237,
                257.1249999999999
            ],
            "area": 64826.046208000014
        },
        {
            "id": 263,
            "image_id": 159,
            "category_id": 12,
            "bbox": [
                1337.9400244705885,
                478.4363,
                300.1187990588232,
                266.12547999999987
            ],
            "area": 79869.25945655283
        },
        {
            "id": 264,
            "image_id": 159,
            "category_id": 12,
            "bbox": [
                163.94143247058835,
                921.4365799999999,
                304.11854305882343,
                214.12587999999988
            ],
            "area": 65119.65065678842
        },
        {
            "id": 265,
            "image_id": 160,
            "category_id": 10,
            "bbox": [
                1050.9398964705883,
                1095.4379800000002,
                412.1177750588239,
                401.12452000000025
            ],
            "area": 165310.5447039388
        },
        {
            "id": 266,
            "image_id": 161,
            "category_id": 2,
            "bbox": [
                955.9412404705882,
                1204.4359000000004,
                115.1168150588233,
                135.1248399999998
            ],
            "area": 15555.141216133068
        },
        {
            "id": 267,
            "image_id": 161,
            "category_id": 2,
            "bbox": [
                1095.9430324705882,
                979.4381800000001,
                113.11694305882351,
                123.12555999999977
            ],
            "area": 13927.586959605731
        },
        {
            "id": 268,
            "image_id": 161,
            "category_id": 2,
            "bbox": [
                883.9412404705882,
                81.44037999999985,
                89.1184790588234,
                119.12308000000017
            ],
            "area": 10616.06771040256
        },
        {
            "id": 269,
            "image_id": 161,
            "category_id": 2,
            "bbox": [
                1529.942904470588,
                250.43601999999998,
                88.1170070588236,
                121.12635999999995
            ],
            "area": 10673.292319129605
        },
        {
            "id": 270,
            "image_id": 161,
            "category_id": 2,
            "bbox": [
                1527.9414964705884,
                689.43586,
                86.11713505882345,
                114.12508000000034
            ],
            "area": 9828.12492795906
        },
        {
            "id": 271,
            "image_id": 162,
            "category_id": 2,
            "bbox": [
                1161.9419444705884,
                1063.4363000000003,
                86.11713505882362,
                104.12499999999982
            ],
            "area": 8966.946687999993
        },
        {
            "id": 272,
            "image_id": 162,
            "category_id": 2,
            "bbox": [
                667.9413044705882,
                683.43938,
                101.11771105882353,
                129.1231599999998
            ],
            "area": 13056.638383882222
        },
        {
            "id": 273,
            "image_id": 162,
            "category_id": 2,
            "bbox": [
                317.9422004705882,
                593.43662,
                96.11649505882356,
                126.12436000000008
            ],
            "area": 12122.631424737292
        },
        {
            "id": 274,
            "image_id": 163,
            "category_id": 3,
            "bbox": [
                596.941944470588,
                1214.4369399999998,
                160.11854305882358,
                157.12420000000006
            ],
            "area": 25158.497983283218
        },
        {
            "id": 275,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                1052.9404084705882,
                804.4356999999998,
                101.11771105882362,
                101.1262000000001
            ],
            "area": 10225.649872076818
        },
        {
            "id": 276,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                909.9403444705883,
                662.43946,
                98.11636705882368,
                125.12475999999987
            ],
            "area": 12276.786880307207
        },
        {
            "id": 277,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                485.9413684705882,
                1081.4371,
                102.1191830588236,
                113.12547999999984
            ],
            "area": 11552.281600737271
        },
        {
            "id": 278,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                941.9429044705882,
                1097.4368200000001,
                88.1170070588236,
                110.12667999999981
            ],
            "area": 9704.033438924791
        },
        {
            "id": 279,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                870.9397684705884,
                2002.4379400000003,
                106.11892705882337,
                103.12539999999991
            ],
            "area": 10943.556800511975
        },
        {
            "id": 280,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                1889.9421364705881,
                1000.4388999999995,
                90.11687905882341,
                123.12556000000006
            ],
            "area": 11095.691199569912
        },
        {
            "id": 281,
            "image_id": 163,
            "category_id": 2,
            "bbox": [
                1677.941880470588,
                877.43914,
                71.11655905882397,
                107.12380000000012
            ],
            "area": 7618.276049305655
        },
        {
            "id": 282,
            "image_id": 164,
            "category_id": 2,
            "bbox": [
                1371.940984470588,
                728.4360999999999,
                91.11835105882355,
                103.12540000000021
            ],
            "area": 9396.616400281622
        },
        {
            "id": 283,
            "image_id": 164,
            "category_id": 2,
            "bbox": [
                809.9416244705886,
                582.4373799999997,
                96.11649505882335,
                114.12508000000034
            ],
            "area": 10969.302687907852
        },
        {
            "id": 284,
            "image_id": 164,
            "category_id": 2,
            "bbox": [
                809.9416244705882,
                1477.4363800000006,
                92.11675105882357,
                111.12627999999972
            ],
            "area": 10236.591870853099
        },
        {
            "id": 285,
            "image_id": 164,
            "category_id": 2,
            "bbox": [
                964.9424564705884,
                1379.43886,
                72.11803105882359,
                119.12307999999956
            ],
            "area": 8590.921983262695
        },
        {
            "id": 286,
            "image_id": 165,
            "category_id": 4,
            "bbox": [
                1001.9403444705881,
                1083.4393000000002,
                81.11899105882364,
                107.12379999999985
            ],
            "area": 8689.7745743872
        },
        {
            "id": 287,
            "image_id": 166,
            "category_id": 2,
            "bbox": [
                1151.940984470588,
                1025.4361399999998,
                126.1176470588232,
                113.12548000000014
            ],
            "area": 14267.119359999979
        },
        {
            "id": 288,
            "image_id": 166,
            "category_id": 2,
            "bbox": [
                932.9427124705883,
                127.4383399999999,
                98.11636705882351,
                141.12652000000008
            ],
            "area": 13846.821438054407
        },
        {
            "id": 289,
            "image_id": 166,
            "category_id": 2,
            "bbox": [
                925.9416244705882,
                1844.4390199999996,
                107.11732705882356,
                117.12388000000036
            ],
            "area": 12545.996960358441
        },
        {
            "id": 290,
            "image_id": 166,
            "category_id": 2,
            "bbox": [
                1312.9398964705888,
                1762.4391799999999,
                107.11732705882305,
                115.12467999999994
            ],
            "area": 12331.848000102338
        },
        {
            "id": 291,
            "image_id": 167,
            "category_id": 3,
            "bbox": [
                1081.9406004705884,
                1526.43738,
                123.1163030588234,
                145.12492
            ],
            "area": 17867.243632107504
        },
        {
            "id": 292,
            "image_id": 167,
            "category_id": 2,
            "bbox": [
                1108.9419444705884,
                461.43906000000015,
                100.11623905882348,
                123.12555999999991
            ],
            "area": 12326.867999211505
        },
        {
            "id": 293,
            "image_id": 167,
            "category_id": 2,
            "bbox": [
                1487.9391924705878,
                728.4363000000004,
                83.11886305882345,
                120.12676000000005
            ],
            "area": 9984.799714140154
        },
        {
            "id": 294,
            "image_id": 167,
            "category_id": 2,
            "bbox": [
                884.9424564705884,
                1006.4372999999999,
                95.11809505882351,
                112.12587999999964
            ],
            "area": 10665.200112394205
        },
        {
            "id": 295,
            "image_id": 168,
            "category_id": 2,
            "bbox": [
                1028.9416884705884,
                722.4363,
                85.1187350588236,
                104.12499999999967
            ],
            "area": 8862.98828799998
        },
        {
            "id": 296,
            "image_id": 168,
            "category_id": 2,
            "bbox": [
                1041.9423924705882,
                1529.437860000001,
                92.11675105882357,
                103.1253999999993
            ],
            "area": 9499.57679964154
        },
        {
            "id": 297,
            "image_id": 168,
            "category_id": 2,
            "bbox": [
                772.9411764705884,
                1955.4367800000007,
                82.11739105882366,
                97.12371999999961
            ],
            "area": 7975.54649632766
        },
        {
            "id": 298,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                819.9413044705883,
                855.43746,
                88.11700705882343,
                134.1252400000002
            ],
            "area": 11818.714719846404
        },
        {
            "id": 299,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                703.9410484705882,
                1116.4371000000003,
                116.11828705882363,
                111.12628000000002
            ],
            "area": 12903.793280819213
        },
        {
            "id": 300,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                1506.9418804705883,
                938.4369000000002,
                93.11822305882336,
                109.12299999999995
            ],
            "area": 10161.339854847976
        },
        {
            "id": 301,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                1660.941240470588,
                1112.4366599999998,
                84.11726305882365,
                109.12299999999995
            ],
            "area": 9179.128096768009
        },
        {
            "id": 302,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                1974.9411124705878,
                1106.43906,
                87.11860705882391,
                105.12460000000002
            ],
            "area": 9158.308719616041
        },
        {
            "id": 303,
            "image_id": 169,
            "category_id": 2,
            "bbox": [
                1531.9418164705883,
                745.4365799999999,
                76.11777505882372,
                101.1262000000001
            ],
            "area": 7697.5013441536275
        },
        {
            "id": 304,
            "image_id": 170,
            "category_id": 2,
            "bbox": [
                749.939512470588,
                183.43874000000002,
                116.11828705882363,
                116.12427999999986
            ],
            "area": 13484.152479539194
        },
        {
            "id": 305,
            "image_id": 170,
            "category_id": 2,
            "bbox": [
                246.94098447058812,
                1149.4358600000003,
                105.11745505882351,
                134.12523999999988
            ],
            "area": 14098.903887953904
        },
        {
            "id": 306,
            "image_id": 170,
            "category_id": 2,
            "bbox": [
                976.9418804705881,
                1809.4370599999997,
                107.11732705882356,
                112.12588000000054
            ],
            "area": 12010.62455971846
        },
        {
            "id": 307,
            "image_id": 171,
            "category_id": 2,
            "bbox": [
                143.9420724705882,
                1457.4381800000003,
                89.11847905882357,
                110.12667999999981
            ],
            "area": 9814.322225397747
        },
        {
            "id": 308,
            "image_id": 171,
            "category_id": 2,
            "bbox": [
                500.94226447058816,
                1327.4371400000002,
                88.1170070588236,
                132.12604000000007
            ],
            "area": 11642.551199334417
        },
        {
            "id": 309,
            "image_id": 171,
            "category_id": 2,
            "bbox": [
                1107.940280470588,
                162.43597999999994,
                107.11732705882356,
                124.12516000000011
            ],
            "area": 13295.955359948815
        },
        {
            "id": 310,
            "image_id": 171,
            "category_id": 2,
            "bbox": [
                1067.9413044705884,
                252.4387399999999,
                89.11847905882323,
                118.1234800000002
            ],
            "area": 10526.984878735342
        },
        {
            "id": 311,
            "image_id": 172,
            "category_id": 3,
            "bbox": [
                1235.9425844705881,
                1010.4370999999999,
                125.1161750588234,
                155.12500000000023
            ],
            "area": 19408.646656000008
        },
        {
            "id": 312,
            "image_id": 173,
            "category_id": 3,
            "bbox": [
                1106.9409844705885,
                93.43705999999995,
                157.11719905882336,
                176.12475999999998
            ],
            "area": 27672.228976107486
        },
        {
            "id": 313,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                727.9426484705882,
                1571.43646,
                107.11732705882356,
                122.12596000000015
            ],
            "area": 13081.80639969282
        },
        {
            "id": 314,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                1559.9416244705883,
                1863.4379799999995,
                107.11732705882339,
                117.12388000000036
            ],
            "area": 12545.996960358421
        },
        {
            "id": 315,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                959.9400884705883,
                1998.43702,
                99.11783905882331,
                108.12339999999973
            ],
            "area": 10716.95775969275
        },
        {
            "id": 316,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                1876.9397684705882,
                1317.4381,
                93.11822305882336,
                98.12332000000012
            ],
            "area": 9137.069199032314
        },
        {
            "id": 317,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                530.9414324705881,
                976.4357799999999,
                104.11905505882355,
                114.12508000000005
            ],
            "area": 11882.595488112647
        },
        {
            "id": 318,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                1051.9418804705886,
                803.4356200000001,
                84.11726305882348,
                121.12635999999995
            ],
            "area": 10188.81788747775
        },
        {
            "id": 319,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                973.9407284705882,
                818.43778,
                92.11675105882374,
                110.12667999999981
            ],
            "area": 10144.511966494725
        },
        {
            "id": 320,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                1582.9416884705877,
                932.4370600000002,
                86.11713505882379,
                110.12667999999981
            ],
            "area": 9483.794175139852
        },
        {
            "id": 321,
            "image_id": 174,
            "category_id": 2,
            "bbox": [
                1784.941048470588,
                691.4355400000002,
                91.11835105882355,
                110.12667999999996
            ],
            "area": 10034.561489182719
        },
        {
            "id": 322,
            "image_id": 175,
            "category_id": 2,
            "bbox": [
                1465.9400884705883,
                1845.4359000000002,
                88.11700705882343,
                104.1249999999995
            ],
            "area": 9175.183359999946
        },
        {
            "id": 323,
            "image_id": 175,
            "category_id": 3,
            "bbox": [
                1066.9410484705882,
                1031.4351000000001,
                123.11630305882358,
                140.12691999999984
            ],
            "area": 17251.908349419507
        },
        {
            "id": 324,
            "image_id": 176,
            "category_id": 2,
            "bbox": [
                1255.9429044705885,
                1141.43922,
                77.11617505882339,
                109.12299999999995
            ],
            "area": 8415.14837094398
        },
        {
            "id": 325,
            "image_id": 176,
            "category_id": 2,
            "bbox": [
                1201.9402164705884,
                1123.4382600000004,
                91.11835105882355,
                114.12508000000005
            ],
            "area": 10398.889104056327
        },
        {
            "id": 326,
            "image_id": 176,
            "category_id": 2,
            "bbox": [
                920.9413044705885,
                1080.4370999999996,
                86.11713505882362,
                113.12547999999984
            ],
            "area": 9742.042239754237
        },
        {
            "id": 327,
            "image_id": 176,
            "category_id": 2,
            "bbox": [
                701.9414964705882,
                1409.4360599999998,
                91.11835105882355,
                93.1253200000003
            ],
            "area": 8485.42560022531
        },
        {
            "id": 328,
            "image_id": 176,
            "category_id": 2,
            "bbox": [
                1087.9429044705882,
                565.4370600000001,
                96.11649505882335,
                121.12635999999995
            ],
            "area": 11642.241182433252
        },
        {
            "id": 329,
            "image_id": 177,
            "category_id": 3,
            "bbox": [
                1253.9420724705883,
                1342.4387399999996,
                110.11867105882351,
                132.12604000000007
            ],
            "area": 14549.543937064966
        },
        {
            "id": 330,
            "image_id": 177,
            "category_id": 2,
            "bbox": [
                1060.9421364705881,
                310.4374200000001,
                98.11636705882368,
                133.12564000000012
            ],
            "area": 13061.804159180832
        },
        {
            "id": 331,
            "image_id": 177,
            "category_id": 2,
            "bbox": [
                1312.942904470588,
                1175.43822,
                84.11726305882348,
                119.12308000000017
            ],
            "area": 10020.30745673729
        },
        {
            "id": 332,
            "image_id": 177,
            "category_id": 2,
            "bbox": [
                1191.9429684705883,
                1953.4371000000006,
                88.1170070588236,
                108.12339999999973
            ],
            "area": 9527.510401023985
        },
        {
            "id": 333,
            "image_id": 178,
            "category_id": 2,
            "bbox": [
                677.9422004705882,
                891.4362599999997,
                120.11803105882359,
                138.1236400000001
            ],
            "area": 16591.139679477783
        },
        {
            "id": 334,
            "image_id": 178,
            "category_id": 2,
            "bbox": [
                821.942200470588,
                1123.4393400000001,
                82.11739105882366,
                128.12355999999988
            ],
            "area": 10521.172480368647
        },
        {
            "id": 335,
            "image_id": 178,
            "category_id": 2,
            "bbox": [
                1501.9401524705884,
                1121.4381,
                92.11675105882357,
                112.12587999999992
            ],
            "area": 10328.671775211516
        },
        {
            "id": 336,
            "image_id": 179,
            "category_id": 2,
            "bbox": [
                1439.942456470588,
                645.4358599999998,
                78.11764705882354,
                110.12667999999981
            ],
            "area": 8602.837119999986
        },
        {
            "id": 337,
            "image_id": 179,
            "category_id": 2,
            "bbox": [
                1317.9410484705882,
                502.43798000000015,
                83.11886305882345,
                115.12467999999994
            ],
            "area": 9569.032511610865
        },
        {
            "id": 338,
            "image_id": 179,
            "category_id": 2,
            "bbox": [
                295.9404084705882,
                771.4384999999999,
                80.1175190588236,
                127.12395999999998
            ],
            "area": 10184.856288133127
        },
        {
            "id": 339,
            "image_id": 179,
            "category_id": 2,
            "bbox": [
                869.9420724705883,
                1411.4375,
                99.1178390588233,
                124.12515999999937
            ],
            "area": 12303.017632030627
        },
        {
            "id": 340,
            "image_id": 179,
            "category_id": 2,
            "bbox": [
                985.9423284705883,
                1336.4369000000006,
                84.11726305882348,
                110.12667999999951
            ],
            "area": 9263.554911354833
        },
        {
            "id": 341,
            "image_id": 180,
            "category_id": 4,
            "bbox": [
                1088.9415604705885,
                1163.4350999999997,
                89.11847905882338,
                100.1265999999999
            ],
            "area": 8923.130305331177
        },
        {
            "id": 342,
            "image_id": 181,
            "category_id": 2,
            "bbox": [
                36.94149647058821,
                1200.43818,
                92.11675105882355,
                98.12331999999981
            ],
            "area": 9038.801441505264
        },
        {
            "id": 343,
            "image_id": 182,
            "category_id": 4,
            "bbox": [
                980.9403444705881,
                1121.4370199999998,
                90.11687905882341,
                115.12467999999994
            ],
            "area": 10374.676864245741
        },
        {
            "id": 344,
            "image_id": 183,
            "category_id": 1,
            "bbox": [
                1226.9398324705883,
                932.4393800000004,
                76.11777505882337,
                98.12331999999952
            ],
            "area": 7468.928799784908
        },
        {
            "id": 345,
            "image_id": 183,
            "category_id": 1,
            "bbox": [
                901.9422004705882,
                565.43522,
                87.11860705882359,
                99.12700000000014
            ],
            "area": 8635.806161920018
        },
        {
            "id": 346,
            "image_id": 184,
            "category_id": 1,
            "bbox": [
                1072.942136470588,
                945.43582,
                65.11694305882351,
                100.1265999999999
            ],
            "area": 6519.9381108735915
        },
        {
            "id": 347,
            "image_id": 185,
            "category_id": 1,
            "bbox": [
                672.9416884705881,
                1134.4371,
                74.11790305882349,
                102.12580000000001
            ],
            "area": 7569.350144204796
        },
        {
            "id": 348,
            "image_id": 185,
            "category_id": 1,
            "bbox": [
                1044.9393844705885,
                1017.43902,
                70.11815905882327,
                104.12499999999982
            ],
            "area": 7301.05331199996
        },
        {
            "id": 349,
            "image_id": 186,
            "category_id": 1,
            "bbox": [
                1116.9393844705883,
                978.4347799999999,
                79.11911905882367,
                89.12691999999976
            ],
            "area": 7051.643394826233
        },
        {
            "id": 350,
            "image_id": 186,
            "category_id": 1,
            "bbox": [
                829.9393204705883,
                1470.43994,
                68.11828705882346,
                96.1241200000003
            ],
            "area": 6547.810399436814
        },
        {
            "id": 351,
            "image_id": 187,
            "category_id": 1,
            "bbox": [
                1131.9425844705881,
                1113.4369799999997,
                80.11751905882352,
                105.12460000000002
            ],
            "area": 8422.3221440512
        },
        {
            "id": 352,
            "image_id": 188,
            "category_id": 1,
            "bbox": [
                1107.939128470588,
                988.4366999999997,
                85.11873505882376,
                100.12659999999991
            ],
            "area": 8522.649537740816
        },
        {
            "id": 353,
            "image_id": 188,
            "category_id": 1,
            "bbox": [
                1868.9411124705878,
                1256.43558,
                81.11899105882347,
                93.12531999999969
            ],
            "area": 7554.232000430049
        },
        {
            "id": 354,
            "image_id": 189,
            "category_id": 1,
            "bbox": [
                1089.9397044705881,
                1019.4375400000002,
                78.11764705882354,
                90.12651999999997
            ],
            "area": 7040.471679999999
        },
        {
            "id": 355,
            "image_id": 190,
            "category_id": 1,
            "bbox": [
                1026.939640470588,
                1069.43646,
                81.11899105882364,
                100.1265999999999
            ],
            "area": 8122.168770150402
        },
        {
            "id": 356,
            "image_id": 190,
            "category_id": 1,
            "bbox": [
                1176.942328470588,
                505.43562,
                72.11803105882359,
                99.12700000000014
            ],
            "area": 7148.844064768016
        },
        {
            "id": 357,
            "image_id": 190,
            "category_id": 1,
            "bbox": [
                1208.9402804705885,
                451.4388600000001,
                67.11681505882349,
                95.1245200000001
            ],
            "area": 6384.454816399363
        },
        {
            "id": 358,
            "image_id": 190,
            "category_id": 1,
            "bbox": [
                562.9416884705882,
                678.4378199999998,
                80.1175190588236,
                95.1245200000001
            ],
            "area": 7621.140544061455
        },
        {
            "id": 359,
            "image_id": 190,
            "category_id": 1,
            "bbox": [
                1403.9400884705883,
                1472.4364200000002,
                74.11790305882391,
                94.12491999999989
            ],
            "area": 6976.341695979548
        },
        {
            "id": 360,
            "image_id": 191,
            "category_id": 1,
            "bbox": [
                1125.9412404705884,
                1089.4368199999997,
                65.11694305882351,
                101.1262000000001
            ],
            "area": 6585.029007155204
        },
        {
            "id": 361,
            "image_id": 191,
            "category_id": 1,
            "bbox": [
                1406.9432244705881,
                1581.4399399999998,
                77.11617505882322,
                96.1241200000003
            ],
            "area": 7412.724465295353
        },
        {
            "id": 362,
            "image_id": 192,
            "category_id": 1,
            "bbox": [
                989.9423284705883,
                997.4368999999996,
                80.11751905882335,
                96.12412
            ],
            "area": 7701.226016112623
        },
        {
            "id": 363,
            "image_id": 193,
            "category_id": 1,
            "bbox": [
                1078.9413684705883,
                1159.4362199999996,
                81.11899105882364,
                91.12612000000017
            ],
            "area": 7392.058913505304
        },
        {
            "id": 364,
            "image_id": 194,
            "category_id": 1,
            "bbox": [
                1126.9414324705883,
                1072.4380999999998,
                61.117199058823545,
                85.12444000000018
            ],
            "area": 5202.567344250892
        },
        {
            "id": 365,
            "image_id": 194,
            "category_id": 1,
            "bbox": [
                1498.9422004705884,
                1640.4373400000002,
                77.11617505882339,
                86.1240400000001
            ],
            "area": 6641.556545413115
        },
        {
            "id": 366,
            "image_id": 195,
            "category_id": 1,
            "bbox": [
                1025.939192470588,
                922.4360999999998,
                83.11886305882345,
                103.12539999999991
            ],
            "area": 8571.666000486384
        },
        {
            "id": 367,
            "image_id": 196,
            "category_id": 1,
            "bbox": [
                1110.941112470588,
                995.43986,
                73.1164310588236,
                87.1236400000003
            ],
            "area": 6370.169617653787
        },
        {
            "id": 368,
            "image_id": 196,
            "category_id": 1,
            "bbox": [
                732.9407284705883,
                1206.4370600000002,
                83.11886305882345,
                94.12491999999989
            ],
            "area": 7823.556335902704
        },
        {
            "id": 369,
            "image_id": 197,
            "category_id": 1,
            "bbox": [
                1094.9410484705884,
                1291.4349800000002,
                69.11668705882364,
                90.12651999999967
            ],
            "area": 6229.246478540787
        },
        {
            "id": 370,
            "image_id": 197,
            "category_id": 1,
            "bbox": [
                1031.9404724705882,
                980.4369800000003,
                70.11815905882344,
                92.12571999999979
            ],
            "area": 6459.685888368616
        },
        {
            "id": 371,
            "image_id": 197,
            "category_id": 1,
            "bbox": [
                791.9404724705881,
                511.4369,
                66.11841505882364,
                96.12412
            ],
            "area": 6355.574463324171
        },
        {
            "id": 372,
            "image_id": 197,
            "category_id": 1,
            "bbox": [
                842.9402804705883,
                9.435740000000024,
                71.11655905882346,
                93.12531999999985
            ],
            "area": 6622.752319651822
        },
        {
            "id": 373,
            "image_id": 197,
            "category_id": 1,
            "bbox": [
                1582.9420724705883,
                1225.4389399999995,
                68.11828705882346,
                95.1245200000001
            ],
            "area": 6479.7193596928
        },
        {
            "id": 374,
            "image_id": 198,
            "category_id": 1,
            "bbox": [
                1067.9428404705884,
                981.4390200000001,
                73.1164310588236,
                102.12580000000001
            ],
            "area": 7467.074015027208
        },
        {
            "id": 375,
            "image_id": 198,
            "category_id": 1,
            "bbox": [
                1701.9422004705882,
                1115.43846,
                65.11694305882351,
                89.12692000000037
            ],
            "area": 5803.672574648343
        },
        {
            "id": 376,
            "image_id": 198,
            "category_id": 1,
            "bbox": [
                709.9396404705881,
                557.4372599999998,
                68.11828705882346,
                93.1253200000003
            ],
            "area": 6343.537280204813
        },
        {
            "id": 377,
            "image_id": 199,
            "category_id": 1,
            "bbox": [
                1129.9406004705882,
                1046.4351800000002,
                79.11911905882367,
                100.1265999999999
            ],
            "area": 7921.928386355206
        },
        {
            "id": 378,
            "image_id": 200,
            "category_id": 1,
            "bbox": [
                1208.9406644705882,
                724.4362199999999,
                86.11713505882379,
                95.1245200000001
            ],
            "area": 8191.851136245794
        },
        {
            "id": 379,
            "image_id": 201,
            "category_id": 1,
            "bbox": [
                1103.9402164705882,
                967.4368199999999,
                62.118671058823516,
                101.1262000000001
            ],
            "area": 6281.825153228805
        },
        {
            "id": 380,
            "image_id": 201,
            "category_id": 1,
            "bbox": [
                780.9393844705883,
                687.4386599999999,
                68.11828705882346,
                92.12572000000009
            ],
            "area": 6275.446240460799
        },
        {
            "id": 381,
            "image_id": 201,
            "category_id": 1,
            "bbox": [
                1481.9406004705884,
                234.43829999999994,
                70.11815905882327,
                93.1253200000003
            ],
            "area": 6529.776000163836
        },
        {
            "id": 382,
            "image_id": 202,
            "category_id": 1,
            "bbox": [
                1072.9406644705882,
                1041.4381400000002,
                77.11617505882339,
                100.1265999999999
            ],
            "area": 7721.380413644778
        },
        {
            "id": 383,
            "image_id": 202,
            "category_id": 1,
            "bbox": [
                821.942904470588,
                231.43574000000018,
                73.11643105882376,
                100.1265999999999
            ],
            "area": 7320.899646054416
        },
        {
            "id": 384,
            "image_id": 203,
            "category_id": 1,
            "bbox": [
                1061.9413684705878,
                1101.43654,
                80.11751905882352,
                95.1245200000001
            ],
            "area": 7621.140544061447
        },
        {
            "id": 385,
            "image_id": 203,
            "category_id": 1,
            "bbox": [
                477.94188047058816,
                691.4373400000003,
                81.11899105882355,
                106.12419999999963
            ],
            "area": 8608.688030924774
        },
        {
            "id": 386,
            "image_id": 204,
            "category_id": 1,
            "bbox": [
                1049.9421364705884,
                1038.4379,
                75.11630305882359,
                95.1245200000001
            ],
            "area": 7145.402272645134
        },
        {
            "id": 387,
            "image_id": 205,
            "category_id": 1,
            "bbox": [
                1082.9416884705884,
                980.4402200000004,
                91.11835105882355,
                108.12340000000005
            ],
            "area": 9852.025918873607
        },
        {
            "id": 388,
            "image_id": 205,
            "category_id": 1,
            "bbox": [
                1020.9395124705884,
                672.4369400000004,
                79.11911905882384,
                100.1265999999999
            ],
            "area": 7921.928386355223
        },
        {
            "id": 389,
            "image_id": 205,
            "category_id": 1,
            "bbox": [
                1731.9416244705883,
                1307.4359000000004,
                65.11694305882351,
                100.1265999999999
            ],
            "area": 6519.9381108735915
        },
        {
            "id": 390,
            "image_id": 206,
            "category_id": 1,
            "bbox": [
                1017.9404084705883,
                1057.43598,
                66.11841505882364,
                89.12692000000037
            ],
            "area": 5892.930689474594
        },
        {
            "id": 391,
            "image_id": 207,
            "category_id": 2,
            "bbox": [
                1031.9409204705883,
                887.4363800000001,
                80.11751905882335,
                106.12419999999993
            ],
            "area": 8502.407616102375
        },
        {
            "id": 392,
            "image_id": 207,
            "category_id": 2,
            "bbox": [
                975.9414324705884,
                1400.4392599999996,
                84.11726305882348,
                95.1245200000001
            ],
            "area": 8001.614272184324
        },
        {
            "id": 393,
            "image_id": 207,
            "category_id": 2,
            "bbox": [
                1551.9398964705879,
                1094.4372199999998,
                79.11911905882367,
                110.12668000000012
            ],
            "area": 8713.125906472986
        },
        {
            "id": 394,
            "image_id": 208,
            "category_id": 4,
            "bbox": [
                1095.9427764705881,
                999.43578,
                63.117071058823534,
                90.12651999999997
            ],
            "area": 5688.521967124479
        },
        {
            "id": 395,
            "image_id": 209,
            "category_id": 2,
            "bbox": [
                934.9418164705883,
                1083.4365799999996,
                84.11726305882348,
                92.12571999999979
            ],
            "area": 7749.363423723498
        },
        {
            "id": 396,
            "image_id": 209,
            "category_id": 2,
            "bbox": [
                39.93919247058822,
                883.4370200000001,
                106.11892705882354,
                115.12467999999994
            ],
            "area": 12216.907519590395
        },
        {
            "id": 397,
            "image_id": 210,
            "category_id": 2,
            "bbox": [
                1588.0001279999997,
                882.9982719999998,
                84.00025600000026,
                89.00147200000038
            ],
            "area": 7476.146432376887
        },
        {
            "id": 398,
            "image_id": 210,
            "category_id": 5,
            "bbox": [
                1121.999232,
                913.9993599999999,
                78.99903999999992,
                82.00038399999971
            ],
            "area": 6477.951615631331
        },
        {
            "id": 399,
            "image_id": 211,
            "category_id": 2,
            "bbox": [
                853.0012160000001,
                946.0010240000001,
                93.99961599999983,
                88.0
            ],
            "area": 8271.966207999985
        },
        {
            "id": 400,
            "image_id": 212,
            "category_id": 2,
            "bbox": [
                574.999104,
                1541.001088,
                78.00063999999998,
                97.99936000000025
            ],
            "area": 7644.012799590418
        },
        {
            "id": 401,
            "image_id": 212,
            "category_id": 2,
            "bbox": [
                1047.001152,
                1096.0003839999997,
                88.0,
                99.00083199999995
            ],
            "area": 8712.073215999995
        },
        {
            "id": 402,
            "image_id": 212,
            "category_id": 2,
            "bbox": [
                1303.998528,
                656.9992960000002,
                84.00025599999981,
                89.99987199999987
            ],
            "area": 7560.0122879672035
        },
        {
            "id": 403,
            "image_id": 213,
            "category_id": 2,
            "bbox": [
                137.001984,
                1207.000448,
                84.99865599999998,
                91.99974399999996
            ],
            "area": 7819.85459234406
        },
        {
            "id": 404,
            "image_id": 213,
            "category_id": 2,
            "bbox": [
                1440.0,
                1358.9999360000002,
                95.00108799999975,
                76.00076800000011
            ],
            "area": 7220.155648835575
        },
        {
            "id": 405,
            "image_id": 213,
            "category_id": 2,
            "bbox": [
                1519.0010879999998,
                235.99961599999997,
                91.99974399999974,
                93.00121600000006
            ],
            "area": 8556.088063688685
        },
        {
            "id": 406,
            "image_id": 214,
            "category_id": 2,
            "bbox": [
                328.999552,
                1444.0003839999997,
                88.0,
                97.99936000000025
            ],
            "area": 8623.943680000022
        },
        {
            "id": 407,
            "image_id": 214,
            "category_id": 2,
            "bbox": [
                552.9990399999998,
                1328.9985279999999,
                89.99987199999998,
                89.00147200000015
            ],
            "area": 8010.121087811596
        },
        {
            "id": 408,
            "image_id": 214,
            "category_id": 2,
            "bbox": [
                1388.9992960000004,
                1449.9999999999998,
                91.99974399999974,
                93.99961600000029
            ],
            "area": 8647.940608098306
        },
        {
            "id": 409,
            "image_id": 214,
            "category_id": 2,
            "bbox": [
                1762.0,
                720.0006399999999,
                95.00108799999975,
                91.00134400000002
            ],
            "area": 8645.226689462252
        },
        {
            "id": 410,
            "image_id": 215,
            "category_id": 2,
            "bbox": [
                594.99968,
                1304.999168,
                99.00083199999983,
                97.00095999999985
            ],
            "area": 9603.17574479869
        },
        {
            "id": 411,
            "image_id": 215,
            "category_id": 2,
            "bbox": [
                492.00166400000006,
                1195.9999999999998,
                105.99884799999984,
                82.00038399999994
            ],
            "area": 8691.946239557612
        },
        {
            "id": 412,
            "image_id": 215,
            "category_id": 2,
            "bbox": [
                1415.0009599999998,
                377.00019199999997,
                84.00025600000026,
                103.99897600000008
            ],
            "area": 8735.94060773789
        },
        {
            "id": 413,
            "image_id": 216,
            "category_id": 2,
            "bbox": [
                903.999168,
                998.9999999999999,
                86.00012800000015,
                82.00038399999994
            ],
            "area": 7052.043520049158
        },
        {
            "id": 414,
            "image_id": 216,
            "category_id": 2,
            "bbox": [
                955.0005120000001,
                1122.999744,
                95.00108799999998,
                89.00147200000015
            ],
            "area": 8455.236673601548
        },
        {
            "id": 415,
            "image_id": 216,
            "category_id": 2,
            "bbox": [
                939.999936,
                1842.0013440000005,
                95.00108800000021,
                86.99852799999962
            ],
            "area": 8264.954814398447
        },
        {
            "id": 416,
            "image_id": 216,
            "category_id": 2,
            "bbox": [
                1571.9978879999999,
                611.0002560000001,
                89.00147200000015,
                80.99891200000002
            ],
            "area": 7209.022398398478
        },
        {
            "id": 417,
            "image_id": 217,
            "category_id": 4,
            "bbox": [
                1030.00064,
                983.0004480000003,
                109.00019199999974,
                105.99884799999973
            ],
            "area": 11553.894783778758
        },
        {
            "id": 418,
            "image_id": 218,
            "category_id": 2,
            "bbox": [
                418.00108799999987,
                1161.0007679999999,
                95.99948800000004,
                95.99948800000016
            ],
            "area": 9215.901696262163
        },
        {
            "id": 419,
            "image_id": 218,
            "category_id": 2,
            "bbox": [
                827.0010239999999,
                1317.9984,
                88.0,
                76.00076799999988
            ],
            "area": 6688.067583999989
        },
        {
            "id": 420,
            "image_id": 218,
            "category_id": 2,
            "bbox": [
                1038.9997440000002,
                1115.0006400000004,
                88.0,
                86.99852799999985
            ],
            "area": 7655.870463999987
        },
        {
            "id": 421,
            "image_id": 218,
            "category_id": 4,
            "bbox": [
                1111.9996800000001,
                1005.0000000000001,
                88.0,
                91.00134400000002
            ],
            "area": 8008.1182720000015
        },
        {
            "id": 422,
            "image_id": 219,
            "category_id": 2,
            "bbox": [
                1230.000192,
                713.000512,
                78.00063999999998,
                95.00108799999998
            ],
            "area": 7410.145664696316
        },
        {
            "id": 423,
            "image_id": 219,
            "category_id": 2,
            "bbox": [
                974.9996160000001,
                1300.999744,
                82.00038399999994,
                103.00057599999991
            ],
            "area": 8446.08678422117
        },
        {
            "id": 424,
            "image_id": 220,
            "category_id": 4,
            "bbox": [
                1087.998784,
                1057.000512,
                91.99974400000019,
                86.00012800000013
            ],
            "area": 7911.98975996726
        },
        {
            "id": 425,
            "image_id": 220,
            "category_id": 2,
            "bbox": [
                1116.0016000000003,
                1195.999296,
                105.99884799999995,
                91.00134400000002
            ],
            "area": 9646.03763045171
        },
        {
            "id": 426,
            "image_id": 220,
            "category_id": 2,
            "bbox": [
                755.9985279999999,
                1510.0022399999998,
                89.00147200000015,
                86.99852800000008
            ],
            "area": 7742.997053833236
        },
        {
            "id": 427,
            "image_id": 220,
            "category_id": 2,
            "bbox": [
                943.0003839999998,
                1643.9982720000003,
                91.99974399999996,
                82.00038399999971
            ],
            "area": 7544.0143359016665
        },
        {
            "id": 428,
            "image_id": 221,
            "category_id": 4,
            "bbox": [
                428.998272,
                1435.9988480000002,
                82.00038400000005,
                82.00038399999971
            ],
            "area": 6724.0629761474365
        },
        {
            "id": 429,
            "image_id": 221,
            "category_id": 4,
            "bbox": [
                705.998976,
                1470.99968,
                76.000768,
                80.00051200000007
            ],
            "area": 6080.100352393221
        },
        {
            "id": 430,
            "image_id": 221,
            "category_id": 4,
            "bbox": [
                1091.998848,
                777.0010879999999,
                84.00025600000004,
                88.0
            ],
            "area": 7392.022528000003
        },
        {
            "id": 431,
            "image_id": 221,
            "category_id": 4,
            "bbox": [
                1028.999808,
                780.0008960000001,
                89.99987199999987,
                84.99865599999998
            ],
            "area": 7649.868160172019
        },
        {
            "id": 432,
            "image_id": 221,
            "category_id": 2,
            "bbox": [
                702.000768,
                711.9991040000001,
                95.0010880000001,
                80.9989119999999
            ],
            "area": 7694.984766816255
        },
        {
            "id": 433,
            "image_id": 222,
            "category_id": 3,
            "bbox": [
                1022.0005119999996,
                987.0002560000001,
                124.99916800000005,
                114.99980800000003
            ],
            "area": 14374.880320159755
        },
        {
            "id": 434,
            "image_id": 222,
            "category_id": 2,
            "bbox": [
                1059.999616,
                838.9989759999999,
                74.00089600000001,
                91.99974400000019
            ],
            "area": 6808.063487770639
        },
        {
            "id": 435,
            "image_id": 223,
            "category_id": 4,
            "bbox": [
                1039.9998080000003,
                1082.999296,
                78.00063999999998,
                82.00038399999994
            ],
            "area": 6396.082432245753
        },
        {
            "id": 436,
            "image_id": 223,
            "category_id": 2,
            "bbox": [
                1028.000576,
                788.9981439999999,
                82.00038399999994,
                101.00070400000004
            ],
            "area": 8282.096512270333
        },
        {
            "id": 437,
            "image_id": 223,
            "category_id": 2,
            "bbox": [
                1049.0007679999999,
                721.0009599999998,
                84.99865599999998,
                93.99961599999995
            ],
            "area": 7989.841024516089
        },
        {
            "id": 438,
            "image_id": 224,
            "category_id": 2,
            "bbox": [
                1013.9998080000001,
                1036.000832,
                91.00134400000002,
                109.00019199999997
            ],
            "area": 9919.163968258048
        },
        {
            "id": 439,
            "image_id": 224,
            "category_id": 2,
            "bbox": [
                541.000896,
                1053.99968,
                82.00038400000005,
                91.99974400000019
            ],
            "area": 7544.014335901717
        },
        {
            "id": 440,
            "image_id": 224,
            "category_id": 2,
            "bbox": [
                1128.000192,
                969.9989119999999,
                74.99929599999996,
                93.00121599999989
            ],
            "area": 6975.025727143923
        },
        {
            "id": 441,
            "image_id": 225,
            "category_id": 1,
            "bbox": [
                1115.9994880000002,
                998.9991040000001,
                78.00063999999998,
                82.99878400000011
            ],
            "area": 6473.958271221767
        },
        {
            "id": 442,
            "image_id": 226,
            "category_id": 1,
            "bbox": [
                1027.0006400000002,
                956.0003839999999,
                76.00076800000011,
                66.99980800000003
            ],
            "area": 5092.036863852553
        },
        {
            "id": 443,
            "image_id": 226,
            "category_id": 1,
            "bbox": [
                276.99948799999993,
                1273.9984639999998,
                74.99929599999996,
                76.00076800000011
            ],
            "area": 5700.004095459333
        },
        {
            "id": 444,
            "image_id": 226,
            "category_id": 1,
            "bbox": [
                1149.9989119999998,
                585.9994879999999,
                68.99968000000013,
                72.00102400000014
            ],
            "area": 4968.047615672339
        },
        {
            "id": 445,
            "image_id": 227,
            "category_id": 1,
            "bbox": [
                1022.0000000000002,
                1069.001216,
                78.00063999999998,
                74.99929599999996
            ],
            "area": 5849.993087549435
        },
        {
            "id": 446,
            "image_id": 228,
            "category_id": 1,
            "bbox": [
                1077.9998720000003,
                1009.9983360000001,
                78.99903999999992,
                72.00102399999992
            ],
            "area": 5688.0117750169475
        },
        {
            "id": 447,
            "image_id": 228,
            "category_id": 1,
            "bbox": [
                1583.9997440000002,
                1076.001792,
                78.00063999999975,
                84.99865599999998
            ],
            "area": 6629.949567139817
        },
        {
            "id": 448,
            "image_id": 229,
            "category_id": 1,
            "bbox": [
                1072.998784,
                1038.99968,
                70.999552,
                82.00038400000017
            ],
            "area": 5821.990527827979
        },
        {
            "id": 449,
            "image_id": 230,
            "category_id": 1,
            "bbox": [
                1078.001472,
                1053.998784,
                78.99904000000015,
                68.99968000000013
            ],
            "area": 5450.90848030722
        },
        {
            "id": 450,
            "image_id": 230,
            "category_id": 1,
            "bbox": [
                543.998784,
                902.9992320000002,
                80.00051200000007,
                72.00102399999992
            ],
            "area": 5760.118784524287
        },
        {
            "id": 451,
            "image_id": 231,
            "category_id": 1,
            "bbox": [
                1114.9999359999997,
                998.9992960000001,
                78.00063999999998,
                80.99891199999979
            ],
            "area": 6317.9669753036615
        },
        {
            "id": 452,
            "image_id": 231,
            "category_id": 1,
            "bbox": [
                1210.0,
                1807.9997440000002,
                78.99904000000015,
                76.00076799999988
            ],
            "area": 6003.987711262722
        },
        {
            "id": 453,
            "image_id": 232,
            "category_id": 1,
            "bbox": [
                1068.999488,
                953.999424,
                78.00063999999998,
                80.00051199999984
            ],
            "area": 6240.0911363276655
        },
        {
            "id": 454,
            "image_id": 233,
            "category_id": 1,
            "bbox": [
                1071.998528,
                965.0010879999999,
                76.00076800000011,
                76.99916799999983
            ],
            "area": 5851.995903361019
        },
        {
            "id": 455,
            "image_id": 234,
            "category_id": 1,
            "bbox": [
                1088.9991680000003,
                1005.9991679999999,
                76.99916799999983,
                68.00127999999995
            ],
            "area": 5236.041982935025
        },
        {
            "id": 456,
            "image_id": 234,
            "category_id": 1,
            "bbox": [
                1135.000832,
                942.000192,
                72.00102400000014,
                66.99980800000003
            ],
            "area": 4824.054783803404
        },
        {
            "id": 457,
            "image_id": 235,
            "category_id": 1,
            "bbox": [
                1088.001216,
                966.999872,
                78.99903999999992,
                74.00089600000024
            ],
            "area": 5845.999743139853
        },
        {
            "id": 458,
            "image_id": 236,
            "category_id": 1,
            "bbox": [
                1051.000576,
                979.9992320000001,
                82.00038399999994,
                78.99903999999992
            ],
            "area": 6477.951615631349
        },
        {
            "id": 459,
            "image_id": 237,
            "category_id": 1,
            "bbox": [
                1124.998144,
                1105.9984000000004,
                74.00089600000001,
                86.00012800000013
            ],
            "area": 6364.086528114699
        },
        {
            "id": 460,
            "image_id": 237,
            "category_id": 1,
            "bbox": [
                1066.000384,
                916.9982079999999,
                68.99968000000013,
                76.00076799999988
            ],
            "area": 5244.028671754241
        },
        {
            "id": 461,
            "image_id": 237,
            "category_id": 1,
            "bbox": [
                1476.0002559999998,
                1364.99872,
                70.99955200000022,
                68.99967999999967
            ],
            "area": 4898.946368143352
        },
        {
            "id": 462,
            "image_id": 237,
            "category_id": 1,
            "bbox": [
                1739.0018559999996,
                1527.0006399999997,
                80.99891200000025,
                74.00089600000024
            ],
            "area": 5993.99206302519
        },
        {
            "id": 463,
            "image_id": 238,
            "category_id": 1,
            "bbox": [
                1088.0007679999999,
                945.0006399999999,
                70.00115200000027,
                82.99878400000011
            ],
            "area": 5810.010494599199
        },
        {
            "id": 464,
            "image_id": 239,
            "category_id": 1,
            "bbox": [
                906.001088,
                1605.0016,
                76.00076800000012,
                80.99891200000002
            ],
            "area": 6155.979519164427
        },
        {
            "id": 465,
            "image_id": 239,
            "category_id": 1,
            "bbox": [
                1094.9982080000002,
                958.0000000000002,
                78.00063999999998,
                82.99878400000011
            ],
            "area": 6473.958271221767
        },
        {
            "id": 466,
            "image_id": 240,
            "category_id": 1,
            "bbox": [
                1065.9988480000002,
                957.9983999999998,
                68.99968000000013,
                76.00076800000011
            ],
            "area": 5244.028671754257
        },
        {
            "id": 467,
            "image_id": 240,
            "category_id": 1,
            "bbox": [
                756.998656,
                763.000128,
                86.00012800000013,
                78.99904000000015
            ],
            "area": 6793.927551877144
        },
        {
            "id": 468,
            "image_id": 241,
            "category_id": 1,
            "bbox": [
                1155.000384,
                1036.9992319999997,
                78.0006400000002,
                82.99878400000011
            ],
            "area": 6473.958271221786
        },
        {
            "id": 469,
            "image_id": 241,
            "category_id": 1,
            "bbox": [
                1191.9995519999998,
                1164.99872,
                78.0006400000002,
                74.00089600000001
            ],
            "area": 5772.117248573456
        },
        {
            "id": 470,
            "image_id": 241,
            "category_id": 1,
            "bbox": [
                1263.001152,
                758.0017280000001,
                78.9990399999997,
                84.99865599999998
            ],
            "area": 6714.812225290213
        },
        {
            "id": 471,
            "image_id": 241,
            "category_id": 1,
            "bbox": [
                988.99872,
                1039.0006399999997,
                89.99987199999987,
                80.99891199999979
            ],
            "area": 7289.891712139234
        },
        {
            "id": 472,
            "image_id": 242,
            "category_id": 1,
            "bbox": [
                1067.001728,
                1029.0018559999999,
                72.99942400000009,
                80.99891199999979
            ],
            "area": 5912.87392062668
        },
        {
            "id": 473,
            "image_id": 242,
            "category_id": 1,
            "bbox": [
                1125.001088,
                1019.99936,
                78.0006400000002,
                86.99852799999985
            ],
            "area": 6785.940863057926
        },
        {
            "id": 474,
            "image_id": 243,
            "category_id": 3,
            "bbox": [
                953.0007039999999,
                1041.998592,
                182.00012800000013,
                159.00006400000007
            ],
            "area": 28938.032000008225
        },
        {
            "id": 475,
            "image_id": 244,
            "category_id": 3,
            "bbox": [
                1037.0007679999999,
                993.9989759999999,
                139.9997440000002,
                130.00038400000017
            ],
            "area": 18200.020479901745
        },
        {
            "id": 476,
            "image_id": 244,
            "category_id": 3,
            "bbox": [
                1615.9990400000004,
                1339.998336,
                139.99974399999974,
                139.0013439999998
            ],
            "area": 19460.15257565587
        },
        {
            "id": 477,
            "image_id": 245,
            "category_id": 3,
            "bbox": [
                935.0010879999999,
                1009.9994879999999,
                126.0006400000002,
                120.99942400000009
            ],
            "area": 15246.004863631397
        },
        {
            "id": 478,
            "image_id": 245,
            "category_id": 3,
            "bbox": [
                1399.000576,
                1561.999488,
                122.99929599999996,
                118.99955200000022
            ],
            "area": 14636.861120315414
        },
        {
            "id": 479,
            "image_id": 246,
            "category_id": 3,
            "bbox": [
                1035.0021120000001,
                1143.999872,
                132.99865599999998,
                139.00134400000002
            ],
            "area": 18486.991934193666
        },
        {
            "id": 480,
            "image_id": 247,
            "category_id": 3,
            "bbox": [
                958.998976,
                1074.9988480000004,
                149.99910400000022,
                147.9992319999999
            ],
            "area": 22199.752192688145
        },
        {
            "id": 481,
            "image_id": 248,
            "category_id": 5,
            "bbox": [
                1117.0005760000001,
                1019.0004479999999,
                76.99916800000028,
                78.00063999999998
            ],
            "area": 6005.98438346754
        },
        {
            "id": 482,
            "image_id": 249,
            "category_id": 3,
            "bbox": [
                325.9985280000001,
                863.0016639999999,
                147.000832,
                141.99961600000006
            ],
            "area": 20874.06169568052
        },
        {
            "id": 483,
            "image_id": 249,
            "category_id": 5,
            "bbox": [
                1084.0007039999998,
                1022.0007039999999,
                72.99942400000009,
                76.99916799999984
            ],
            "area": 5620.894912479227
        },
        {
            "id": 484,
            "image_id": 250,
            "category_id": 3,
            "bbox": [
                278.999808,
                1184.001024,
                159.00006400000007,
                159.99846399999979
            ],
            "area": 25439.766015901674
        },
        {
            "id": 485,
            "image_id": 250,
            "category_id": 3,
            "bbox": [
                1817.99808,
                781.000704,
                143.00108799999953,
                139.9997440000002
            ],
            "area": 20020.11571172143
        },
        {
            "id": 486,
            "image_id": 251,
            "category_id": 3,
            "bbox": [
                1032.0010240000001,
                987.9994879999999,
                132.0002559999998,
                134.99852799999985
            ],
            "area": 17819.840255623123
        },
        {
            "id": 487,
            "image_id": 251,
            "category_id": 3,
            "bbox": [
                1105.99936,
                710.0003839999999,
                118.999552,
                139.00134400000027
            ],
            "area": 16541.09766339792
        },
        {
            "id": 488,
            "image_id": 251,
            "category_id": 6,
            "bbox": [
                885.0012160000001,
                1086.9992960000002,
                86.99852799999985,
                91.99974400000019
            ],
            "area": 8003.842304376835
        },
        {
            "id": 489,
            "image_id": 252,
            "category_id": 3,
            "bbox": [
                975.999104,
                872.0,
                145.99936000000002,
                141.99961600000006
            ],
            "area": 20731.85305624577
        },
        {
            "id": 490,
            "image_id": 253,
            "category_id": 3,
            "bbox": [
                930.998464,
                1018.9987839999999,
                149.00070400000004,
                141.99961600000006
            ],
            "area": 21158.042751729678
        },
        {
            "id": 491,
            "image_id": 253,
            "category_id": 6,
            "bbox": [
                1036.0009599999998,
                654.00064,
                101.00070400000004,
                86.00012800000013
            ],
            "area": 8686.07347209013
        },
        {
            "id": 492,
            "image_id": 254,
            "category_id": 3,
            "bbox": [
                981.0005759999999,
                857.0016000000002,
                155.99872000000005,
                159.998464
            ],
            "area": 24959.55558596609
        },
        {
            "id": 493,
            "image_id": 254,
            "category_id": 6,
            "bbox": [
                713.0008319999998,
                1446.9991679999998,
                114.00140800000008,
                107.99872000000005
            ],
            "area": 12312.006142197775
        },
        {
            "id": 494,
            "image_id": 255,
            "category_id": 3,
            "bbox": [
                996.9982719999997,
                926.0004480000002,
                143.0010880000002,
                153.000448
            ],
            "area": 21879.230528487456
        },
        {
            "id": 495,
            "image_id": 256,
            "category_id": 3,
            "bbox": [
                982.000384,
                1024.001088,
                155.99871999999993,
                137.99987199999987
            ],
            "area": 21527.80339216381
        },
        {
            "id": 496,
            "image_id": 257,
            "category_id": 3,
            "bbox": [
                1132.001536,
                869.9982079999999,
                124.99916800000028,
                143.0010880000002
            ],
            "area": 17875.01702309485
        },
        {
            "id": 497,
            "image_id": 258,
            "category_id": 6,
            "bbox": [
                1070.0017920000003,
                938.9998720000001,
                105.99884799999995,
                101.00070400000006
            ],
            "area": 10705.958271188993
        },
        {
            "id": 498,
            "image_id": 259,
            "category_id": 3,
            "bbox": [
                1053.0005760000001,
                1030.9985920000001,
                141.00121599999989,
                145.00096000000008
            ],
            "area": 20445.311681167354
        },
        {
            "id": 499,
            "image_id": 260,
            "category_id": 3,
            "bbox": [
                962.000896,
                982.997952,
                149.00070400000004,
                141.00121599999989
            ],
            "area": 21009.280448856054
        },
        {
            "id": 500,
            "image_id": 261,
            "category_id": 6,
            "bbox": [
                1071.999936,
                1360.999552,
                105.99884799999973,
                99.00083200000017
            ],
            "area": 10493.974143041527
        },
        {
            "id": 501,
            "image_id": 261,
            "category_id": 3,
            "bbox": [
                973.9985280000002,
                928.9995519999999,
                168.00102399999992,
                143.99948800000038
            ],
            "area": 24192.061439475765
        },
        {
            "id": 502,
            "image_id": 262,
            "category_id": 3,
            "bbox": [
                1235.9982079999997,
                418.9995519999998,
                143.00108799999998,
                139.99974400000008
            ],
            "area": 20020.11571172148
        },
        {
            "id": 503,
            "image_id": 263,
            "category_id": 6,
            "bbox": [
                933.000192,
                1068.00096,
                89.99987199999987,
                97.99936000000025
            ],
            "area": 8819.92985608193
        },
        {
            "id": 504,
            "image_id": 264,
            "category_id": 3,
            "bbox": [
                1038.0003199999999,
                933.0002559999997,
                134.00012800000013,
                143.0010880000002
            ],
            "area": 19162.16409613931
        },
        {
            "id": 505,
            "image_id": 265,
            "category_id": 3,
            "bbox": [
                1023.0003200000003,
                924.9999359999999,
                128.9989119999998,
                126.99903999999992
            ],
            "area": 16382.737985044443
        },
        {
            "id": 506,
            "image_id": 265,
            "category_id": 3,
            "bbox": [
                1401.0007040000003,
                1797.0009600000003,
                126.00063999999998,
                130.00038399999994
            ],
            "area": 16380.13158424575
        },
        {
            "id": 507,
            "image_id": 266,
            "category_id": 6,
            "bbox": [
                996.9992960000001,
                1063.99936,
                88.0,
                86.00012800000013
            ],
            "area": 7568.011264000012
        },
        {
            "id": 508,
            "image_id": 266,
            "category_id": 6,
            "bbox": [
                1037.9997440000002,
                1192.9987839999997,
                89.99987199999987,
                86.00012800000013
            ],
            "area": 7740.000511983617
        },
        {
            "id": 509,
            "image_id": 267,
            "category_id": 6,
            "bbox": [
                1040.000192,
                1014.9998080000004,
                103.00057599999991,
                89.99987199999987
            ],
            "area": 9270.03865592625
        },
        {
            "id": 510,
            "image_id": 267,
            "category_id": 3,
            "bbox": [
                1308.999872,
                140.00051200000007,
                143.99948800000016,
                147.00083199999995
            ],
            "area": 21168.04454357403
        },
        {
            "id": 511,
            "image_id": 268,
            "category_id": 6,
            "bbox": [
                1059.0010880000002,
                1020.9994239999997,
                105.99884799999995,
                95.99948800000016
            ],
            "area": 10175.835136589836
        },
        {
            "id": 512,
            "image_id": 269,
            "category_id": 3,
            "bbox": [
                955.9998080000001,
                1008.0002559999998,
                120.00102399999992,
                145.99936000000025
            ],
            "area": 17520.072703344656
        },
        {
            "id": 513,
            "image_id": 270,
            "category_id": 3,
            "bbox": [
                973.0001920000001,
                985.0008319999996,
                155.99872000000005,
                130.99878400000034
            ],
            "area": 20435.64262555654
        },
        {
            "id": 514,
            "image_id": 271,
            "category_id": 3,
            "bbox": [
                966.0014079999999,
                975.9990400000002,
                126.99904000000015,
                118.99955199999977
            ],
            "area": 15112.828864430068
        },
        {
            "id": 515,
            "image_id": 272,
            "category_id": 3,
            "bbox": [
                932.998912,
                989.000384,
                149.999104,
                136.0
            ],
            "area": 20399.878144
        },
        {
            "id": 516,
            "image_id": 273,
            "category_id": 3,
            "bbox": [
                1050.000832,
                959.9996160000002,
                120.00102400000014,
                118.999552
            ],
            "area": 14280.068095541264
        },
        {
            "id": 517,
            "image_id": 274,
            "category_id": 3,
            "bbox": [
                629.9998720000001,
                1075.001536,
                157.99859199999992,
                157.99859199999992
            ],
            "area": 24963.55507398244
        },
        {
            "id": 518,
            "image_id": 274,
            "category_id": 3,
            "bbox": [
                1390.000384,
                493.000384,
                143.00108799999998,
                141.001216
            ],
            "area": 20163.327297323005
        },
        {
            "id": 519,
            "image_id": 275,
            "category_id": 3,
            "bbox": [
                1075.99808,
                1163.999296,
                139.00134400000002,
                134.00012800000013
            ],
            "area": 18626.197888172053
        },
        {
            "id": 520,
            "image_id": 276,
            "category_id": 3,
            "bbox": [
                938.0016639999999,
                1424.998656,
                132.9986560000001,
                134.00012800000016
            ],
            "area": 17821.836927828
        },
        {
            "id": 521,
            "image_id": 276,
            "category_id": 3,
            "bbox": [
                1024.0007679999999,
                1046.9998080000003,
                153.00044800000023,
                149.0007039999998
            ],
            "area": 22797.174464315398
        },
        {
            "id": 522,
            "image_id": 276,
            "category_id": 6,
            "bbox": [
                1032.0002559999998,
                903.9997439999999,
                99.00083200000017,
                95.99948800000014
            ],
            "area": 9504.029183574046
        },
        {
            "id": 523,
            "image_id": 277,
            "category_id": 3,
            "bbox": [
                1036.9994239999999,
                998.0001919999999,
                120.00102400000014,
                120.00102400000014
            ],
            "area": 14400.24576104861
        },
        {
            "id": 524,
            "image_id": 278,
            "category_id": 3,
            "bbox": [
                982.0007039999999,
                870.9998079999999,
                159.99846400000024,
                168.99942399999986
            ],
            "area": 27039.648256884753
        },
        {
            "id": 525,
            "image_id": 278,
            "category_id": 6,
            "bbox": [
                994.9998720000002,
                1286.999296,
                114.00140800000008,
                118.00115199999982
            ],
            "area": 13452.297473622006
        },
        {
            "id": 526,
            "image_id": 279,
            "category_id": 5,
            "bbox": [
                1012.0012800000003,
                1045.9992960000002,
                80.00051199999984,
                78.00063999999998
            ],
            "area": 6240.0911363276655
        },
        {
            "id": 527,
            "image_id": 280,
            "category_id": 5,
            "bbox": [
                986.0001280000001,
                1089.99968,
                80.99891200000002,
                70.999552
            ],
            "area": 5750.886464487425
        },
        {
            "id": 528,
            "image_id": 281,
            "category_id": 5,
            "bbox": [
                1003.0005119999996,
                1044.999616,
                76.99916800000005,
                78.00063999999975
            ],
            "area": 6005.984383467505
        },
        {
            "id": 529,
            "image_id": 281,
            "category_id": 7,
            "bbox": [
                954.998976,
                1424.9998719999999,
                70.999552,
                76.99916799999983
            ],
            "area": 5466.906432372723
        },
        {
            "id": 530,
            "image_id": 282,
            "category_id": 5,
            "bbox": [
                994.00032,
                1018.0005119999998,
                82.00038399999994,
                84.00025600000026
            ],
            "area": 6888.05324809832
        },
        {
            "id": 531,
            "image_id": 283,
            "category_id": 5,
            "bbox": [
                966.0007680000002,
                987.001088,
                80.00051199999984,
                78.0006400000002
            ],
            "area": 6240.091136327684
        },
        {
            "id": 532,
            "image_id": 284,
            "category_id": 5,
            "bbox": [
                1016.9988480000001,
                877.001792,
                82.00038400000017,
                78.9990399999997
            ],
            "area": 6477.951615631348
        },
        {
            "id": 533,
            "image_id": 285,
            "category_id": 5,
            "bbox": [
                615.9995520000002,
                827.001088,
                84.99865599999998,
                76.00076800000033
            ],
            "area": 6459.963134967835
        },
        {
            "id": 534,
            "image_id": 286,
            "category_id": 5,
            "bbox": [
                1034.0004480000002,
                1093.9989120000002,
                80.00051199999962,
                76.99916799999983
            ],
            "area": 6159.972863573973
        },
        {
            "id": 535,
            "image_id": 287,
            "category_id": 7,
            "bbox": [
                923.9994240000001,
                1170.000256,
                70.99955199999977,
                70.00115199999982
            ],
            "area": 4970.0504314838745
        },
        {
            "id": 536,
            "image_id": 288,
            "category_id": 5,
            "bbox": [
                1038.998848,
                869.9999359999998,
                74.00089600000001,
                74.99929599999996
            ],
            "area": 5550.015103369214
        },
        {
            "id": 537,
            "image_id": 288,
            "category_id": 5,
            "bbox": [
                370.00019199999997,
                607.999808,
                78.00063999999998,
                80.99891200000002
            ],
            "area": 6317.96697530368
        },
        {
            "id": 538,
            "image_id": 289,
            "category_id": 5,
            "bbox": [
                949.000704,
                1186.0010240000001,
                80.99891200000002,
                78.9990399999997
            ],
            "area": 6398.836289044457
        },
        {
            "id": 539,
            "image_id": 289,
            "category_id": 5,
            "bbox": [
                1140.0007679999999,
                984.0001280000002,
                78.99904000000015,
                76.99916799999983
            ],
            "area": 6082.860352798718
        },
        {
            "id": 540,
            "image_id": 290,
            "category_id": 5,
            "bbox": [
                1066.9985920000001,
                771.0006400000001,
                84.00025599999981,
                80.00051199999984
            ],
            "area": 6720.063488131043
        },
        {
            "id": 541,
            "image_id": 291,
            "category_id": 5,
            "bbox": [
                1033.000192,
                1020.0015359999998,
                80.99891200000002,
                80.99891200000047
            ],
            "area": 6560.823745183784
        },
        {
            "id": 542,
            "image_id": 292,
            "category_id": 5,
            "bbox": [
                1018.999424,
                1091.9981440000001,
                80.00051199999984,
                78.00063999999998
            ],
            "area": 6240.0911363276655
        },
        {
            "id": 543,
            "image_id": 293,
            "category_id": 5,
            "bbox": [
                959.0005120000002,
                656.9981440000003,
                74.99929599999996,
                78.00063999999998
            ],
            "area": 5849.993087549435
        },
        {
            "id": 544,
            "image_id": 294,
            "category_id": 5,
            "bbox": [
                988.0011520000002,
                917.0007040000003,
                72.99942400000009,
                78.00063999999998
            ],
            "area": 5694.001791631365
        },
        {
            "id": 545,
            "image_id": 295,
            "category_id": 5,
            "bbox": [
                1058.001728,
                911.99936,
                82.99878400000011,
                89.99987199999987
            ],
            "area": 7469.879936155648
        },
        {
            "id": 546,
            "image_id": 296,
            "category_id": 5,
            "bbox": [
                954.0003200000002,
                770.000192,
                86.00012800000013,
                78.00063999999975
            ],
            "area": 6708.065024081909
        },
        {
            "id": 547,
            "image_id": 296,
            "category_id": 5,
            "bbox": [
                1593.999296,
                767.0003839999999,
                89.99987199999987,
                89.00147200000038
            ],
            "area": 8010.121087811606
        },
        {
            "id": 548,
            "image_id": 297,
            "category_id": 5,
            "bbox": [
                967.0008320000001,
                843.0004480000002,
                82.00038400000017,
                80.00051199999962
            ],
            "area": 6560.07270419659
        },
        {
            "id": 549,
            "image_id": 298,
            "category_id": 5,
            "bbox": [
                639.9985920000001,
                843.9986559999999,
                74.00089599999978,
                78.00063999999998
            ],
            "area": 5772.117248573421
        },
        {
            "id": 550,
            "image_id": 299,
            "category_id": 7,
            "bbox": [
                750.000448,
                1037.999936,
                74.99929599999996,
                72.99942400000009
            ],
            "area": 5474.905408405508
        },
        {
            "id": 551,
            "image_id": 300,
            "category_id": 5,
            "bbox": [
                952.000192,
                683.001152,
                72.00102400000014,
                72.99942399999986
            ],
            "area": 5256.033279410177
        },
        {
            "id": 552,
            "image_id": 301,
            "category_id": 5,
            "bbox": [
                805.9993599999999,
                971.001088,
                86.99852799999985,
                78.9990399999997
            ],
            "area": 6872.800193413082
        },
        {
            "id": 553,
            "image_id": 301,
            "category_id": 5,
            "bbox": [
                1041.001216,
                307.00057600000014,
                84.00025599999981,
                84.00025599999981
            ],
            "area": 7056.043008065504
        },
        {
            "id": 554,
            "image_id": 302,
            "category_id": 5,
            "bbox": [
                806.9987199999999,
                939.9995519999998,
                76.00076800000011,
                74.00089600000047
            ],
            "area": 5624.124928688171
        },
        {
            "id": 555,
            "image_id": 303,
            "category_id": 5,
            "bbox": [
                977.9996799999998,
                848.000256,
                89.00147200000015,
                86.00012800000013
            ],
            "area": 7654.137984188441
        },
        {
            "id": 556,
            "image_id": 304,
            "category_id": 5,
            "bbox": [
                909.001728,
                1207.998528,
                78.99903999999992,
                80.00051200000007
            ],
            "area": 6319.96364750848
        },
        {
            "id": 557,
            "image_id": 305,
            "category_id": 5,
            "bbox": [
                777.9991679999999,
                929.001536,
                78.00063999999998,
                78.99904000000015
            ],
            "area": 6161.9756793856095
        },
        {
            "id": 558,
            "image_id": 306,
            "category_id": 5,
            "bbox": [
                888.000768,
                964.0011520000003,
                86.99852799999985,
                82.00038399999949
            ],
            "area": 7133.912703434695
        },
        {
            "id": 559,
            "image_id": 307,
            "category_id": 5,
            "bbox": [
                990.9996799999998,
                953.0003839999999,
                80.99891200000002,
                78.0006400000002
            ],
            "area": 6317.966975303698
        },
        {
            "id": 560,
            "image_id": 308,
            "category_id": 5,
            "bbox": [
                1063.00128,
                1105.9992320000001,
                84.00025600000026,
                80.00051200000007
            ],
            "area": 6720.063488131099
        },
        {
            "id": 561,
            "image_id": 309,
            "category_id": 5,
            "bbox": [
                923.0,
                948.0006400000004,
                78.99904000000015,
                78.00063999999975
            ],
            "area": 6161.975679385592
        },
        {
            "id": 562,
            "image_id": 310,
            "category_id": 5,
            "bbox": [
                1085.0004479999998,
                844.0010880000001,
                76.00076800000011,
                72.99942400000009
            ],
            "area": 5548.012287557646
        },
        {
            "id": 563,
            "image_id": 311,
            "category_id": 5,
            "bbox": [
                748.999296,
                835.999296,
                78.99904000000015,
                76.99916799999983
            ],
            "area": 6082.860352798718
        },
        {
            "id": 564,
            "image_id": 312,
            "category_id": 7,
            "bbox": [
                1090.999488,
                446.0011520000003,
                74.00089600000001,
                80.00051199999962
            ],
            "area": 5920.109568458724
        },
        {
            "id": 565,
            "image_id": 313,
            "category_id": 5,
            "bbox": [
                1060.999424,
                1016.000512,
                78.00063999999998,
                80.00051200000007
            ],
            "area": 6240.091136327684
        },
        {
            "id": 566,
            "image_id": 314,
            "category_id": 5,
            "bbox": [
                892.9986559999998,
                960.9985279999997,
                84.00025600000004,
                88.0
            ],
            "area": 7392.022528000003
        },
        {
            "id": 567,
            "image_id": 314,
            "category_id": 5,
            "bbox": [
                1119.0010880000002,
                794.0000000000001,
                76.99916799999981,
                76.99916799999983
            ],
            "area": 5928.871872692196
        },
        {
            "id": 568,
            "image_id": 315,
            "category_id": 5,
            "bbox": [
                1235.0012799999997,
                1044.0014079999994,
                80.99891200000025,
                80.99891200000047
            ],
            "area": 6560.823745183802
        },
        {
            "id": 569,
            "image_id": 315,
            "category_id": 5,
            "bbox": [
                843.0002559999998,
                1574.9996799999997,
                82.99878400000034,
                86.00012800000013
            ],
            "area": 7137.906047844393
        },
        {
            "id": 570,
            "image_id": 315,
            "category_id": 7,
            "bbox": [
                1821.00064,
                952.0011520000003,
                70.00115199999982,
                68.99967999999944
            ],
            "area": 4830.057087631309
        },
        {
            "id": 571,
            "image_id": 316,
            "category_id": 5,
            "bbox": [
                988.0017280000001,
                884.9980799999998,
                72.99942400000009,
                74.00089600000001
            ],
            "area": 5402.022783483912
        },
        {
            "id": 572,
            "image_id": 317,
            "category_id": 5,
            "bbox": [
                825.9987840000002,
                1010.002048,
                80.00051199999984,
                82.99878400000011
            ],
            "area": 6639.945215377405
        },
        {
            "id": 573,
            "image_id": 318,
            "category_id": 5,
            "bbox": [
                928.0014719999999,
                996.0011520000004,
                86.00012800000013,
                82.00038399999949
            ],
            "area": 7052.043520049118
        },
        {
            "id": 574,
            "image_id": 319,
            "category_id": 5,
            "bbox": [
                913.9999999999999,
                871.000064,
                80.00051199999984,
                76.99916800000005
            ],
            "area": 6159.972863574008
        },
        {
            "id": 575,
            "image_id": 320,
            "category_id": 5,
            "bbox": [
                977.999488,
                887.9989760000005,
                78.00063999999998,
                82.00038399999971
            ],
            "area": 6396.082432245736
        },
        {
            "id": 576,
            "image_id": 321,
            "category_id": 5,
            "bbox": [
                866.0006400000001,
                801.000768,
                78.99903999999992,
                78.00063999999998
            ],
            "area": 6161.975679385592
        },
        {
            "id": 577,
            "image_id": 322,
            "category_id": 5,
            "bbox": [
                1043.0011520000003,
                1005.9988480000003,
                78.9990399999997,
                80.00051199999962
            ],
            "area": 6319.963647508425
        },
        {
            "id": 578,
            "image_id": 323,
            "category_id": 3,
            "bbox": [
                1044.0007679999999,
                1145.9990400000002,
                132.99865599999998,
                130.00038399999949
            ],
            "area": 17289.876351483832
        },
        {
            "id": 579,
            "image_id": 324,
            "category_id": 3,
            "bbox": [
                1057.0002559999998,
                1159.00032,
                134.00012800000013,
                126.9990399999997
            ],
            "area": 17017.887615877095
        },
        {
            "id": 580,
            "image_id": 325,
            "category_id": 5,
            "bbox": [
                913.999552,
                1102.9999360000002,
                84.00025600000004,
                84.99865599999998
            ],
            "area": 7139.908863655937
        },
        {
            "id": 581,
            "image_id": 325,
            "category_id": 5,
            "bbox": [
                962.997952,
                1111.0009599999998,
                68.00127999999995,
                78.99904000000015
            ],
            "area": 5372.035838771207
        },
        {
            "id": 582,
            "image_id": 325,
            "category_id": 5,
            "bbox": [
                904.9985920000001,
                1329.999232,
                80.00051199999984,
                80.99891200000025
            ],
            "area": 6479.954431442951
        },
        {
            "id": 583,
            "image_id": 325,
            "category_id": 5,
            "bbox": [
                1151.0012800000004,
                679.00096,
                84.00025599999981,
                86.99852799999985
            ],
            "area": 7307.8986236231385
        },
        {
            "id": 584,
            "image_id": 325,
            "category_id": 5,
            "bbox": [
                942.999232,
                326.00204799999995,
                91.99974399999996,
                84.99865599999998
            ],
            "area": 7819.85459234406
        },
        {
            "id": 585,
            "image_id": 326,
            "category_id": 5,
            "bbox": [
                921.9992320000001,
                1472.0003199999996,
                89.99987199999987,
                82.0003839999995
            ],
            "area": 7380.024063950792
        },
        {
            "id": 586,
            "image_id": 327,
            "category_id": 5,
            "bbox": [
                714.0018559999999,
                860.9987199999996,
                82.99878400000011,
                93.99961600000051
            ],
            "area": 7801.853824466997
        },
        {
            "id": 587,
            "image_id": 328,
            "category_id": 5,
            "bbox": [
                903.00096,
                705.9986559999999,
                80.99891200000002,
                78.00063999999998
            ],
            "area": 6317.96697530368
        },
        {
            "id": 588,
            "image_id": 328,
            "category_id": 5,
            "bbox": [
                808.000896,
                725.0005119999998,
                76.00076799999988,
                88.0
            ],
            "area": 6688.067583999989
        },
        {
            "id": 589,
            "image_id": 328,
            "category_id": 5,
            "bbox": [
                1056.998784,
                1654.9993599999998,
                88.0,
                88.0
            ],
            "area": 7744.0
        },
        {
            "id": 590,
            "image_id": 328,
            "category_id": 5,
            "bbox": [
                1641.9997440000004,
                708.0000640000003,
                86.99852799999962,
                80.00051199999984
            ],
            "area": 6959.926783246292
        },
        {
            "id": 591,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                810.0003839999997,
                1219.0009599999994,
                76.00076800000011,
                80.99891200000047
            ],
            "area": 6155.979519164461
        },
        {
            "id": 592,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1196.0002559999998,
                977.999488,
                80.00051200000007,
                82.00038399999971
            ],
            "area": 6560.072704196591
        },
        {
            "id": 593,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1258.999296,
                952.0011519999997,
                76.99916799999983,
                80.99891200000025
            ],
            "area": 6236.848832905221
        },
        {
            "id": 594,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1378.999296,
                1146.001024,
                74.99929599999996,
                72.99942400000009
            ],
            "area": 5474.905408405508
        },
        {
            "id": 595,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1307.0008320000002,
                1047.0012159999999,
                72.00102399999969,
                74.99929599999973
            ],
            "area": 5400.026111279061
        },
        {
            "id": 596,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1934.99904,
                776.0001279999999,
                78.00063999999975,
                86.00012800000013
            ],
            "area": 6708.065024081909
        },
        {
            "id": 597,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1273.0014720000001,
                1713.0016000000005,
                80.99891200000002,
                78.9990399999997
            ],
            "area": 6398.836289044457
        },
        {
            "id": 598,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                1614.9995520000002,
                1596.001408,
                80.00051199999962,
                82.99878400000034
            ],
            "area": 6639.945215377404
        },
        {
            "id": 599,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                741.998592,
                1833.0000639999998,
                72.00102400000014,
                78.9990399999997
            ],
            "area": 5688.011775016949
        },
        {
            "id": 600,
            "image_id": 329,
            "category_id": 5,
            "bbox": [
                975.9989759999999,
                763.0009599999998,
                74.99929599999996,
                84.00025600000026
            ],
            "area": 6299.960063819793
        },
        {
            "id": 601,
            "image_id": 330,
            "category_id": 5,
            "bbox": [
                559.001664,
                638.9996800000001,
                82.99878400000011,
                86.00012800000013
            ],
            "area": 7137.906047844373
        },
        {
            "id": 602,
            "image_id": 331,
            "category_id": 5,
            "bbox": [
                360.00032000000004,
                1550.0007679999999,
                82.00038400000005,
                84.00025600000026
            ],
            "area": 6888.05324809833
        },
        {
            "id": 603,
            "image_id": 331,
            "category_id": 5,
            "bbox": [
                742.998848,
                1504.0006400000002,
                86.00012800000013,
                88.0
            ],
            "area": 7568.011264000012
        },
        {
            "id": 604,
            "image_id": 331,
            "category_id": 5,
            "bbox": [
                1122.9991040000002,
                218.00153599999976,
                80.99891200000002,
                76.99916800000028
            ],
            "area": 6236.848832905241
        },
        {
            "id": 605,
            "image_id": 331,
            "category_id": 5,
            "bbox": [
                949.9994240000001,
                153.9994879999998,
                80.99891200000002,
                84.99865599999998
            ],
            "area": 6884.798657462272
        },
        {
            "id": 606,
            "image_id": 332,
            "category_id": 5,
            "bbox": [
                1515.0006400000002,
                592.9995520000001,
                80.00051199999984,
                86.00012800000013
            ],
            "area": 6880.054272065533
        },
        {
            "id": 607,
            "image_id": 332,
            "category_id": 5,
            "bbox": [
                1528.001344,
                951.001216,
                88.0,
                86.00012800000013
            ],
            "area": 7568.011264000012
        },
        {
            "id": 608,
            "image_id": 332,
            "category_id": 5,
            "bbox": [
                1706.9991039999998,
                1282.999936,
                78.0006400000002,
                82.99878399999989
            ],
            "area": 6473.958271221768
        },
        {
            "id": 609,
            "image_id": 332,
            "category_id": 5,
            "bbox": [
                1626.0012159999997,
                679.0001920000001,
                82.99878400000011,
                82.00038399999971
            ],
            "area": 6805.932159533041
        },
        {
            "id": 610,
            "image_id": 333,
            "category_id": 5,
            "bbox": [
                1254.000128,
                1023.9994880000002,
                86.00012800000013,
                88.0
            ],
            "area": 7568.011264000012
        },
        {
            "id": 611,
            "image_id": 333,
            "category_id": 5,
            "bbox": [
                1482.000896,
                1498.9982719999994,
                78.00063999999975,
                89.00147200000038
            ],
            "area": 6942.171776942087
        },
        {
            "id": 612,
            "image_id": 333,
            "category_id": 5,
            "bbox": [
                2047.9999999999998,
                1243.0008319999997,
                74.99929599999996,
                86.00012800000013
            ],
            "area": 6449.949055909894
        },
        {
            "id": 613,
            "image_id": 334,
            "category_id": 5,
            "bbox": [
                353.9989120000002,
                1118.999872,
                80.00051199999984,
                76.99916799999981
            ],
            "area": 6159.972863573989
        },
        {
            "id": 614,
            "image_id": 334,
            "category_id": 5,
            "bbox": [
                1164.0008320000002,
                609.000256,
                78.00063999999998,
                74.99929599999996
            ],
            "area": 5849.993087549435
        },
        {
            "id": 615,
            "image_id": 334,
            "category_id": 5,
            "bbox": [
                1009.001536,
                1117.0015360000004,
                78.99904000000015,
                78.9990399999997
            ],
            "area": 6240.848320921587
        },
        {
            "id": 616,
            "image_id": 335,
            "category_id": 5,
            "bbox": [
                1464.0002559999998,
                556.0007039999998,
                80.99891200000047,
                82.99878400000011
            ],
            "area": 6722.811201323057
        },
        {
            "id": 617,
            "image_id": 335,
            "category_id": 5,
            "bbox": [
                1107.0016,
                811.00128,
                78.99903999999992,
                74.99929599999997
            ],
            "area": 5924.872384675832
        },
        {
            "id": 618,
            "image_id": 335,
            "category_id": 5,
            "bbox": [
                716.9989120000001,
                1240.9998720000003,
                84.00025600000004,
                82.00038399999949
            ],
            "area": 6888.053248098264
        },
        {
            "id": 619,
            "image_id": 335,
            "category_id": 5,
            "bbox": [
                548.0005120000001,
                1396.9991040000002,
                89.99987199999987,
                86.00012800000013
            ],
            "area": 7740.000511983617
        },
        {
            "id": 620,
            "image_id": 335,
            "category_id": 5,
            "bbox": [
                421.00095999999996,
                1280.0019839999998,
                84.99865599999998,
                80.99891200000047
            ],
            "area": 6884.798657462311
        },
        {
            "id": 621,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                1460.001472,
                1150.998464,
                80.99891200000002,
                84.00025600000026
            ],
            "area": 6803.929343721495
        },
        {
            "id": 622,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                1442.0010880000002,
                959.9984000000001,
                80.00051200000007,
                82.00038399999994
            ],
            "area": 6560.072704196609
        },
        {
            "id": 623,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                1423.000768,
                989.999552,
                78.9990399999997,
                72.99942400000009
            ],
            "area": 5766.8844165529445
        },
        {
            "id": 624,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                338.99948799999993,
                1401.0008960000002,
                80.00051200000007,
                80.00051199999962
            ],
            "area": 6400.081920262119
        },
        {
            "id": 625,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                1438.001344,
                1448.99936,
                86.99852799999985,
                80.99891200000047
            ],
            "area": 7046.786113601565
        },
        {
            "id": 626,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                689.0016639999998,
                804.0007039999999,
                74.99929599999996,
                88.0
            ],
            "area": 6599.938047999996
        },
        {
            "id": 627,
            "image_id": 336,
            "category_id": 5,
            "bbox": [
                479.00127999999995,
                779.9991679999998,
                86.00012800000013,
                84.00025600000026
            ],
            "area": 7224.032768032802
        },
        {
            "id": 628,
            "image_id": 337,
            "category_id": 5,
            "bbox": [
                538.9999359999999,
                1068.0,
                82.00038400000005,
                86.99852799999985
            ],
            "area": 7133.912703434745
        },
        {
            "id": 629,
            "image_id": 337,
            "category_id": 5,
            "bbox": [
                1039.9985920000001,
                1600.99968,
                80.00051199999984,
                82.00038399999994
            ],
            "area": 6560.07270419659
        },
        {
            "id": 630,
            "image_id": 337,
            "category_id": 5,
            "bbox": [
                1458.999424,
                925.9998719999999,
                86.00012800000013,
                88.0
            ],
            "area": 7568.011264000012
        },
        {
            "id": 631,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                1385.9997440000002,
                855.002176,
                80.00051199999962,
                84.99865599999976
            ],
            "area": 6799.93599931182
        },
        {
            "id": 632,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                647.99936,
                1132.9997440000002,
                76.99916799999983,
                68.99967999999944
            ],
            "area": 5312.917952266185
        },
        {
            "id": 633,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                1312.0014080000003,
                1675.9987840000003,
                86.99852799999985,
                80.00051199999962
            ],
            "area": 6959.926783246291
        },
        {
            "id": 634,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                994.0002560000001,
                1497.0010240000001,
                74.99929599999996,
                82.00038399999949
            ],
            "area": 6149.971071729622
        },
        {
            "id": 635,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                323.00019199999997,
                1227.9998079999996,
                76.99916800000005,
                76.00076800000033
            ],
            "area": 5851.995903361054
        },
        {
            "id": 636,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                517.0015999999999,
                994.99936,
                74.99929599999996,
                78.00063999999998
            ],
            "area": 5849.993087549435
        },
        {
            "id": 637,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                1237.000064,
                35.0008959999999,
                91.00134400000002,
                82.99878400000011
            ],
            "area": 7553.000894365708
        },
        {
            "id": 638,
            "image_id": 338,
            "category_id": 5,
            "bbox": [
                912.000896,
                1333.0007679999997,
                86.00012800000013,
                76.00076800000033
            ],
            "area": 6536.075776098342
        },
        {
            "id": 639,
            "image_id": 339,
            "category_id": 5,
            "bbox": [
                1182.999424,
                938.9990399999999,
                76.99916799999983,
                72.99942400000009
            ],
            "area": 5620.894912479226
        },
        {
            "id": 640,
            "image_id": 339,
            "category_id": 5,
            "bbox": [
                1041.999232,
                755.000064,
                70.99955200000022,
                72.00102399999992
            ],
            "area": 5112.040447541258
        },
        {
            "id": 641,
            "image_id": 339,
            "category_id": 5,
            "bbox": [
                255.99884799999995,
                582.0003839999999,
                82.00038400000017,
                78.99904000000015
            ],
            "area": 6477.951615631386
        },
        {
            "id": 642,
            "image_id": 340,
            "category_id": 5,
            "bbox": [
                1363.9996800000001,
                729.9990400000002,
                86.00012800000013,
                78.00063999999975
            ],
            "area": 6708.065024081909
        },
        {
            "id": 643,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                671.0001279999999,
                939.99872,
                78.99904000000015,
                86.00012800000013
            ],
            "area": 6793.927551877144
        },
        {
            "id": 644,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                757.9991679999999,
                1427.0013439999998,
                82.99878400000011,
                82.99878399999989
            ],
            "area": 6888.798145478656
        },
        {
            "id": 645,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                1177.9983999999997,
                1353.9998719999996,
                82.00038399999994,
                80.99891200000047
            ],
            "area": 6641.941887582242
        },
        {
            "id": 646,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                911.0001279999998,
                1823.9989759999999,
                72.00102400000014,
                84.00025600000026
            ],
            "area": 6048.104448262175
        },
        {
            "id": 647,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                1582.0017280000002,
                765.999104,
                86.99852799999962,
                88.0
            ],
            "area": 7655.870463999967
        },
        {
            "id": 648,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                1000.0005760000004,
                384.00051199999996,
                84.99865599999998,
                84.99865599999998
            ],
            "area": 7224.771521806333
        },
        {
            "id": 649,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                1203.9982719999998,
                205.9996159999999,
                76.00076800000033,
                76.99916800000017
            ],
            "area": 5851.995903361062
        },
        {
            "id": 650,
            "image_id": 341,
            "category_id": 5,
            "bbox": [
                1785.9994240000005,
                627.001856,
                72.99942400000009,
                76.99916800000028
            ],
            "area": 5620.89491247926
        },
        {
            "id": 651,
            "image_id": 342,
            "category_id": 5,
            "bbox": [
                1124.998144,
                1289.9997440000004,
                89.00147200000038,
                84.99865599999976
            ],
            "area": 7565.005502021642
        },
        {
            "id": 652,
            "image_id": 342,
            "category_id": 5,
            "bbox": [
                598.9980159999999,
                729.0003200000001,
                89.00147200000015,
                84.99865599999976
            ],
            "area": 7565.005502021623
        },
        {
            "id": 653,
            "image_id": 342,
            "category_id": 5,
            "bbox": [
                888.0010240000001,
                838.9994240000001,
                84.99865599999976,
                82.00038399999994
            ],
            "area": 6969.922431483878
        },
        {
            "id": 654,
            "image_id": 342,
            "category_id": 5,
            "bbox": [
                860.9996799999999,
                242.0007680000001,
                82.99878400000034,
                80.00051199999984
            ],
            "area": 6639.945215377423
        },
        {
            "id": 655,
            "image_id": 343,
            "category_id": 5,
            "bbox": [
                877.0003839999998,
                1045.0005120000003,
                82.00038400000018,
                76.99916799999983
            ],
            "area": 6313.961343680512
        },
        {
            "id": 656,
            "image_id": 343,
            "category_id": 5,
            "bbox": [
                1110.9992320000001,
                1582.0014719999997,
                88.0,
                86.00012800000013
            ],
            "area": 7568.011264000012
        },
        {
            "id": 657,
            "image_id": 343,
            "category_id": 5,
            "bbox": [
                1449.99904,
                1718.0004479999998,
                86.00012800000013,
                84.00025600000026
            ],
            "area": 7224.032768032802
        },
        {
            "id": 658,
            "image_id": 344,
            "category_id": 5,
            "bbox": [
                812.0007679999998,
                1052.0005119999998,
                84.99865599999998,
                84.99865599999998
            ],
            "area": 7224.771521806333
        },
        {
            "id": 659,
            "image_id": 344,
            "category_id": 5,
            "bbox": [
                1381.9996160000003,
                801.9996160000001,
                80.0005119999996,
                84.00025600000026
            ],
            "area": 6720.06348813106
        },
        {
            "id": 660,
            "image_id": 344,
            "category_id": 5,
            "bbox": [
                1518.000128,
                906.0021760000002,
                88.0,
                86.99852799999985
            ],
            "area": 7655.870463999987
        },
        {
            "id": 661,
            "image_id": 344,
            "category_id": 5,
            "bbox": [
                373.99961600000006,
                914.0001279999999,
                84.00025600000004,
                86.00012800000013
            ],
            "area": 7224.032768032782
        },
        {
            "id": 662,
            "image_id": 344,
            "category_id": 5,
            "bbox": [
                1324.9986560000002,
                1743.0008319999995,
                80.00051199999984,
                86.00012800000013
            ],
            "area": 6880.054272065533
        },
        {
            "id": 663,
            "image_id": 345,
            "category_id": 5,
            "bbox": [
                872.9989120000001,
                807.0009599999997,
                74.00089600000001,
                76.00076800000033
            ],
            "area": 5624.124928688154
        },
        {
            "id": 664,
            "image_id": 345,
            "category_id": 5,
            "bbox": [
                1382.9985279999999,
                670.000512,
                80.00051200000007,
                84.99865599999998
            ],
            "area": 6799.935999311877
        },
        {
            "id": 665,
            "image_id": 345,
            "category_id": 5,
            "bbox": [
                1623.9984640000005,
                468.00115199999993,
                78.00063999999975,
                78.00063999999998
            ],
            "area": 6084.099840409578
        },
        {
            "id": 666,
            "image_id": 346,
            "category_id": 5,
            "bbox": [
                907.0016,
                815.999616,
                80.99891200000002,
                80.00051199999962
            ],
            "area": 6479.954431442914
        },
        {
            "id": 667,
            "image_id": 346,
            "category_id": 5,
            "bbox": [
                1007.0013440000001,
                1470.0007679999999,
                86.00012800000013,
                87.99999999999999
            ],
            "area": 7568.011264000011
        },
        {
            "id": 668,
            "image_id": 347,
            "category_id": 5,
            "bbox": [
                1081.9997440000002,
                740.9985920000003,
                91.00134399999979,
                80.00051199999984
            ],
            "area": 7280.154112688097
        },
        {
            "id": 669,
            "image_id": 347,
            "category_id": 5,
            "bbox": [
                1088.9992959999997,
                1453.0006400000002,
                80.00051199999984,
                86.00012799999968
            ],
            "area": 6880.054272065497
        },
        {
            "id": 670,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                576.0002560000001,
                874.0007039999999,
                74.00089600000001,
                74.99929599999996
            ],
            "area": 5550.015103369214
        },
        {
            "id": 671,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                856.9991680000003,
                943.0008960000001,
                76.99916799999983,
                76.0007679999999
            ],
            "area": 5851.995903361003
        },
        {
            "id": 672,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                805.0009599999997,
                1150.998336,
                74.99929599999996,
                78.00063999999975
            ],
            "area": 5849.993087549418
        },
        {
            "id": 673,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                1340.0005120000003,
                810.0001920000002,
                76.99916799999983,
                82.00038399999971
            ],
            "area": 6313.961343680476
        },
        {
            "id": 674,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                529.001728,
                553.9981439999999,
                72.99942400000009,
                74.00089600000001
            ],
            "area": 5402.022783483912
        },
        {
            "id": 675,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                500.998912,
                520.9987200000002,
                84.00025600000004,
                78.00063999999998
            ],
            "area": 6552.07372816384
        },
        {
            "id": 676,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                1429.0009599999998,
                197.99942400000015,
                80.00051200000007,
                80.9989119999999
            ],
            "area": 6479.954431442942
        },
        {
            "id": 677,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                608.00128,
                117.9984,
                76.99916800000027,
                74.0008959999999
            ],
            "area": 5698.00742325454
        },
        {
            "id": 678,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                918.9998079999999,
                1731.9995519999995,
                84.00025599999981,
                80.99891200000047
            ],
            "area": 6803.9293437214965
        },
        {
            "id": 679,
            "image_id": 348,
            "category_id": 5,
            "bbox": [
                1283.999488,
                1813.998912,
                70.99955200000021,
                72.00102400000014
            ],
            "area": 5112.040447541273
        },
        {
            "id": 680,
            "image_id": 349,
            "category_id": 5,
            "bbox": [
                942.000832,
                1263.9978239999998,
                82.00038400000017,
                89.00147200000015
            ],
            "area": 7298.154880565275
        },
        {
            "id": 681,
            "image_id": 349,
            "category_id": 5,
            "bbox": [
                1214.0003199999999,
                1015.0014719999999,
                68.00127999999995,
                80.99891200000002
            ],
            "area": 5508.029694607358
        },
        {
            "id": 682,
            "image_id": 349,
            "category_id": 5,
            "bbox": [
                842.001088,
                767.001984,
                82.00038399999994,
                80.99891200000002
            ],
            "area": 6641.941887582205
        },
        {
            "id": 683,
            "image_id": 349,
            "category_id": 5,
            "bbox": [
                1330.000576,
                1465.99872,
                86.00012800000013,
                82.00038399999949
            ],
            "area": 7052.043520049118
        },
        {
            "id": 684,
            "image_id": 350,
            "category_id": 5,
            "bbox": [
                760.999616,
                1141.000512,
                91.00134399999979,
                86.99852800000008
            ],
            "area": 7916.982974021621
        },
        {
            "id": 685,
            "image_id": 350,
            "category_id": 5,
            "bbox": [
                1042.0000639999998,
                1547.00064,
                82.99878400000011,
                82.00038399999949
            ],
            "area": 6805.932159533023
        },
        {
            "id": 686,
            "image_id": 350,
            "category_id": 5,
            "bbox": [
                319.000256,
                1233.000768,
                80.99891200000002,
                78.9990399999997
            ],
            "area": 6398.836289044457
        },
        {
            "id": 687,
            "image_id": 350,
            "category_id": 5,
            "bbox": [
                838.9992320000001,
                803.0006400000001,
                76.00076800000011,
                78.99903999999992
            ],
            "area": 6003.987711262723
        },
        {
            "id": 688,
            "image_id": 351,
            "category_id": 5,
            "bbox": [
                624.998464,
                1073.9989119999998,
                84.00025599999981,
                86.00012800000013
            ],
            "area": 7224.032768032763
        },
        {
            "id": 689,
            "image_id": 351,
            "category_id": 5,
            "bbox": [
                696.9984640000001,
                1078.998592,
                82.00038399999994,
                84.00025600000026
            ],
            "area": 6888.05324809832
        },
        {
            "id": 690,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                771.0000639999997,
                1164.000192,
                82.00038400000017,
                84.00025600000026
            ],
            "area": 6888.053248098339
        },
        {
            "id": 691,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                797.999872,
                909.9995520000003,
                82.00038399999994,
                82.00038399999971
            ],
            "area": 6724.062976147427
        },
        {
            "id": 692,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                1170.99904,
                391.9989120000002,
                72.99942400000009,
                76.99916800000005
            ],
            "area": 5620.8949124792425
        },
        {
            "id": 693,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                1284.0010240000001,
                847.998912,
                82.99878399999989,
                76.00076799999988
            ],
            "area": 6307.971327066093
        },
        {
            "id": 694,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                1284.999424,
                1671.0,
                82.99878400000011,
                84.00025600000026
            ],
            "area": 6971.919103688735
        },
        {
            "id": 695,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                1054.000384,
                1279.0005120000003,
                70.999552,
                72.00102399999969
            ],
            "area": 5112.040447541225
        },
        {
            "id": 696,
            "image_id": 352,
            "category_id": 5,
            "bbox": [
                1267.0005759999997,
                1166.0000639999998,
                80.00051199999984,
                72.00102400000014
            ],
            "area": 5760.1187845242885
        },
        {
            "id": 697,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                670.0008959999999,
                1367.9995519999998,
                80.00051199999984,
                84.00025600000026
            ],
            "area": 6720.06348813108
        },
        {
            "id": 698,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                460.0005119999999,
                1294.999616,
                76.99916800000017,
                78.9990399999997
            ],
            "area": 6082.86035279871
        },
        {
            "id": 699,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                789.0009599999998,
                1019.0003840000002,
                76.00076800000033,
                76.99916799999983
            ],
            "area": 5851.995903361037
        },
        {
            "id": 700,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                1013.998848,
                1535.999552,
                78.0006400000002,
                72.99942400000009
            ],
            "area": 5694.001791631382
        },
        {
            "id": 701,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                1042.9985279999999,
                1370.99936,
                78.00063999999998,
                80.99891200000047
            ],
            "area": 6317.966975303715
        },
        {
            "id": 702,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                1164.0,
                746.0009599999998,
                74.99929599999996,
                84.99865600000021
            ],
            "area": 6374.839360946188
        },
        {
            "id": 703,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                1636.9989120000002,
                623.9995519999999,
                80.00051200000007,
                78.00064000000022
            ],
            "area": 6240.091136327703
        },
        {
            "id": 704,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                469.999872,
                779.998784,
                84.99865599999998,
                78.00063999999998
            ],
            "area": 6629.949567139836
        },
        {
            "id": 705,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                584.0002559999997,
                697.0010240000001,
                78.99904000000015,
                80.00051199999962
            ],
            "area": 6319.963647508462
        },
        {
            "id": 706,
            "image_id": 353,
            "category_id": 5,
            "bbox": [
                364.99891199999985,
                772.9992319999999,
                76.99916800000017,
                74.99929599999996
            ],
            "area": 5774.883392585737
        },
        {
            "id": 707,
            "image_id": 354,
            "category_id": 5,
            "bbox": [
                1358.0012159999999,
                692.0004480000002,
                80.99891200000025,
                76.99916799999983
            ],
            "area": 6236.848832905221
        },
        {
            "id": 708,
            "image_id": 354,
            "category_id": 5,
            "bbox": [
                1297.000512,
                1255.0012800000004,
                82.00038399999994,
                78.9990399999997
            ],
            "area": 6477.95161563133
        },
        {
            "id": 709,
            "image_id": 354,
            "category_id": 5,
            "bbox": [
                1300.00032,
                1188.9993600000003,
                76.00076799999988,
                78.9990399999997
            ],
            "area": 6003.987711262687
        },
        {
            "id": 710,
            "image_id": 354,
            "category_id": 5,
            "bbox": [
                969.9984,
                1370.0000639999998,
                74.00089600000001,
                76.99916800000028
            ],
            "area": 5698.007423254549
        },
        {
            "id": 711,
            "image_id": 354,
            "category_id": 5,
            "bbox": [
                803.9998080000003,
                473.0006400000001,
                80.99891199999979,
                74.00089599999978
            ],
            "area": 5993.992063025119
        },
        {
            "id": 712,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                965.0012159999999,
                947.000704,
                84.99865599999998,
                84.99865599999998
            ],
            "area": 7224.771521806333
        },
        {
            "id": 713,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                922.000896,
                935.9983360000001,
                82.99878399999989,
                80.00051199999962
            ],
            "area": 6639.945215377367
        },
        {
            "id": 714,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                1259.9992320000006,
                969.9992320000001,
                76.99916799999983,
                80.00051200000007
            ],
            "area": 6159.9728635740075
        },
        {
            "id": 715,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                700.9996799999999,
                1584.999808,
                80.99891200000002,
                84.99865600000021
            ],
            "area": 6884.798657462291
        },
        {
            "id": 716,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                677.0012159999999,
                1537.999744,
                86.00012800000013,
                86.99852799999962
            ],
            "area": 7481.884543811563
        },
        {
            "id": 717,
            "image_id": 355,
            "category_id": 5,
            "bbox": [
                667.00032,
                682.000768,
                82.99878399999989,
                80.99891199999979
            ],
            "area": 6722.811201322981
        },
        {
            "id": 718,
            "image_id": 356,
            "category_id": 5,
            "bbox": [
                818.9995520000001,
                786.0003839999999,
                82.00038400000017,
                80.00051200000007
            ],
            "area": 6560.0727041966275
        },
        {
            "id": 719,
            "image_id": 356,
            "category_id": 5,
            "bbox": [
                722.0011519999999,
                503.00160000000005,
                80.99891199999979,
                74.99929599999996
            ],
            "area": 6074.861376765933
        },
        {
            "id": 720,
            "image_id": 357,
            "category_id": 5,
            "bbox": [
                984.0003839999998,
                786.000064,
                78.99904000000015,
                80.99891200000002
            ],
            "area": 6398.836289044493
        },
        {
            "id": 721,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                358.9984000000001,
                878.0001280000001,
                84.00025599999992,
                89.99987199999987
            ],
            "area": 7560.0122879672135
        },
        {
            "id": 722,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                997.9989759999999,
                1274.9992960000004,
                76.00076800000033,
                78.9990399999997
            ],
            "area": 6003.987711262724
        },
        {
            "id": 723,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                1382.9989120000005,
                1042.9987840000003,
                76.99916799999983,
                76.00076800000011
            ],
            "area": 5851.995903361019
        },
        {
            "id": 724,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                1611.0012159999997,
                1026.9998080000003,
                74.99929599999996,
                72.00102399999969
            ],
            "area": 5400.026111279078
        },
        {
            "id": 725,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                1279.99936,
                1792.9999360000002,
                84.00025600000026,
                78.9990399999997
            ],
            "area": 6635.939583754235
        },
        {
            "id": 726,
            "image_id": 358,
            "category_id": 5,
            "bbox": [
                1365.0000639999998,
                801.0004480000002,
                80.99891200000002,
                82.00038399999947
            ],
            "area": 6641.941887582167
        },
        {
            "id": 727,
            "image_id": 359,
            "category_id": 5,
            "bbox": [
                938.0002559999998,
                604.0014080000001,
                70.00115200000027,
                74.99929599999996
            ],
            "area": 5250.03711918901
        },
        {
            "id": 728,
            "image_id": 359,
            "category_id": 5,
            "bbox": [
                1180.001664,
                913.0016000000003,
                70.99955200000022,
                78.9990399999997
            ],
            "area": 5608.896448430076
        },
        {
            "id": 729,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                674.0001920000001,
                836.9984,
                78.00063999999998,
                78.0006400000002
            ],
            "area": 6084.0998404096135
        },
        {
            "id": 730,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                274.0012160000001,
                1177.0012160000003,
                80.99891199999979,
                76.99916799999983
            ],
            "area": 6236.848832905186
        },
        {
            "id": 731,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                1015.001408,
                1356.0005119999996,
                76.99916799999983,
                76.99916799999983
            ],
            "area": 5928.871872692197
        },
        {
            "id": 732,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                1445.0,
                1772.9999360000004,
                74.99929599999996,
                78.00063999999975
            ],
            "area": 5849.993087549418
        },
        {
            "id": 733,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                1455.9992960000004,
                1737.000704,
                82.00038399999949,
                78.9990399999997
            ],
            "area": 6477.951615631295
        },
        {
            "id": 734,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                677.0,
                1012.9994240000002,
                78.99904000000016,
                78.00063999999998
            ],
            "area": 6161.975679385611
        },
        {
            "id": 735,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                957.0005120000001,
                1315.000064,
                84.00025599999981,
                80.00051200000007
            ],
            "area": 6720.0634881310625
        },
        {
            "id": 736,
            "image_id": 360,
            "category_id": 5,
            "bbox": [
                788.0005760000001,
                441.0007039999999,
                70.99955199999977,
                80.00051199999984
            ],
            "area": 5680.000511770594
        },
        {
            "id": 737,
            "image_id": 361,
            "category_id": 5,
            "bbox": [
                1350.0019200000002,
                1660.0006400000002,
                84.99865599999998,
                93.00121599999966
            ],
            "area": 7904.978366365665
        },
        {
            "id": 738,
            "image_id": 361,
            "category_id": 5,
            "bbox": [
                1255.0003200000003,
                1729.9992320000001,
                74.00089600000001,
                76.00076799999988
            ],
            "area": 5624.12492868812
        },
        {
            "id": 739,
            "image_id": 362,
            "category_id": 5,
            "bbox": [
                1150.0004480000002,
                932.9989759999999,
                91.0013439999998,
                84.00025600000026
            ],
            "area": 7644.136192344072
        },
        {
            "id": 740,
            "image_id": 363,
            "category_id": 5,
            "bbox": [
                1002.998912,
                1575.0012799999995,
                82.00038399999994,
                80.99891200000047
            ],
            "area": 6641.941887582242
        },
        {
            "id": 741,
            "image_id": 363,
            "category_id": 5,
            "bbox": [
                1142.9991680000003,
                1114.9984640000002,
                82.00038399999949,
                80.00051199999962
            ],
            "area": 6560.072704196536
        },
        {
            "id": 742,
            "image_id": 364,
            "category_id": 5,
            "bbox": [
                1051.000896,
                1029.000064,
                70.99955200000022,
                76.00076800000011
            ],
            "area": 5396.02047965596
        },
        {
            "id": 743,
            "image_id": 364,
            "category_id": 5,
            "bbox": [
                844.00032,
                688.998784,
                76.00076799999988,
                78.00063999999998
            ],
            "area": 5928.108544491509
        },
        {
            "id": 744,
            "image_id": 364,
            "category_id": 5,
            "bbox": [
                1535.99904,
                1217.0018559999999,
                89.00147199999992,
                80.99891200000025
            ],
            "area": 7209.02239839848
        },
        {
            "id": 745,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                394.00064,
                748.0001920000001,
                82.99878400000011,
                93.99961600000006
            ],
            "area": 7801.85382446696
        },
        {
            "id": 746,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                446.9987840000001,
                659.0012800000001,
                84.00025599999992,
                86.00012800000013
            ],
            "area": 7224.032768032773
        },
        {
            "id": 747,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                1033.001216,
                579.000256,
                91.99974399999996,
                89.99987199999987
            ],
            "area": 8279.965184032753
        },
        {
            "id": 748,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                701.0009599999998,
                990.9999999999999,
                72.00102400000014,
                80.00051199999984
            ],
            "area": 5760.1187845242885
        },
        {
            "id": 749,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                1437.0014719999997,
                445.99955199999994,
                72.99942400000009,
                74.99929599999996
            ],
            "area": 5474.905408405508
        },
        {
            "id": 750,
            "image_id": 365,
            "category_id": 5,
            "bbox": [
                835.0000639999998,
                1435.9991679999994,
                72.99942400000009,
                80.99891200000047
            ],
            "area": 5912.87392062673
        },
        {
            "id": 751,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                391.9997439999998,
                735.0015360000002,
                82.99878400000011,
                89.99987199999987
            ],
            "area": 7469.879936155648
        },
        {
            "id": 752,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                1039.9997439999997,
                1140.0017279999995,
                80.99891200000025,
                80.99891200000025
            ],
            "area": 6560.823745183784
        },
        {
            "id": 753,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                1242.0006400000004,
                1125.999552,
                72.00102399999969,
                86.00012800000013
            ],
            "area": 6192.0972801310545
        },
        {
            "id": 754,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                691.0005759999998,
                978.9997440000002,
                76.00076800000011,
                78.9990399999997
            ],
            "area": 6003.9877112627055
        },
        {
            "id": 755,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                1204.0000000000002,
                940.999104,
                82.99878400000011,
                76.00076800000033
            ],
            "area": 6307.971327066149
        },
        {
            "id": 756,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                1431.9992320000003,
                444.0001920000001,
                76.99916799999983,
                76.99916800000005
            ],
            "area": 5928.871872692215
        },
        {
            "id": 757,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                828.9994240000001,
                1429.998528,
                76.99916799999983,
                86.00012799999968
            ],
            "area": 6621.938303893464
        },
        {
            "id": 758,
            "image_id": 366,
            "category_id": 5,
            "bbox": [
                1157.9998719999996,
                1775.9994239999996,
                89.00147200000015,
                84.00025600000026
            ],
            "area": 7476.146432376868
        },
        {
            "id": 759,
            "image_id": 367,
            "category_id": 5,
            "bbox": [
                711.001088,
                739.998976,
                84.00025600000004,
                78.0006400000002
            ],
            "area": 6552.073728163859
        },
        {
            "id": 760,
            "image_id": 367,
            "category_id": 5,
            "bbox": [
                873.9998720000001,
                680.0012800000001,
                82.00038399999994,
                82.99878400000011
            ],
            "area": 6805.93215953306
        },
        {
            "id": 761,
            "image_id": 367,
            "category_id": 5,
            "bbox": [
                713.9993599999999,
                882.00064,
                84.00025600000004,
                84.00025600000026
            ],
            "area": 7056.0430080655615
        },
        {
            "id": 762,
            "image_id": 367,
            "category_id": 5,
            "bbox": [
                849.9983360000001,
                817.0001920000001,
                78.00063999999975,
                76.00076799999988
            ],
            "area": 5928.108544491492
        },
        {
            "id": 763,
            "image_id": 367,
            "category_id": 5,
            "bbox": [
                717.0007039999998,
                1314.9990400000004,
                76.00076800000011,
                80.00051199999962
            ],
            "area": 6080.100352393196
        },
        {
            "id": 764,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                486.9978879999999,
                755.0014079999996,
                89.00147200000015,
                80.99891200000047
            ],
            "area": 7209.022398398518
        },
        {
            "id": 765,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                609.0008320000002,
                524.9992320000001,
                84.99865599999998,
                97.00095999999985
            ],
            "area": 8244.951230709745
        },
        {
            "id": 766,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                1301.001088,
                777.999936,
                86.99852800000008,
                97.0009600000003
            ],
            "area": 8438.940734586915
        },
        {
            "id": 767,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                880.9987839999997,
                1300.001856,
                95.00108800000021,
                80.99891200000002
            ],
            "area": 7694.984766816275
        },
        {
            "id": 768,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                950.0005120000002,
                1548.9997440000002,
                86.99852799999985,
                84.99865599999976
            ],
            "area": 7394.757953978334
        },
        {
            "id": 769,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                1090.9991680000003,
                1769.0010240000004,
                78.99903999999992,
                76.99916799999983
            ],
            "area": 6082.860352798701
        },
        {
            "id": 770,
            "image_id": 368,
            "category_id": 5,
            "bbox": [
                1042.0007679999997,
                1549.0012800000002,
                89.00147200000015,
                82.99878399999989
            ],
            "area": 7387.01395021005
        },
        {
            "id": 771,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                1092.999104,
                1018.9993599999999,
                89.00147200000015,
                95.99948800000016
            ],
            "area": 8544.095743246364
        },
        {
            "id": 772,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                673.9982719999998,
                948.9992319999999,
                91.00134400000024,
                91.001344
            ],
            "area": 8281.24460980636
        },
        {
            "id": 773,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                1413.0001280000001,
                1177.9999360000002,
                93.00121599999989,
                89.00147199999992
            ],
            "area": 8277.245121789934
        },
        {
            "id": 774,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                1597.00064,
                1746.0004480000002,
                84.00025600000025,
                88.0
            ],
            "area": 7392.022528000022
        },
        {
            "id": 775,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                1076.998592,
                1780.0013440000002,
                82.00038399999994,
                84.00025600000026
            ],
            "area": 6888.05324809832
        },
        {
            "id": 776,
            "image_id": 369,
            "category_id": 5,
            "bbox": [
                1231.9994240000003,
                793.9999360000002,
                91.00134400000002,
                78.9990399999997
            ],
            "area": 7189.018814709733
        },
        {
            "id": 777,
            "image_id": 370,
            "category_id": 5,
            "bbox": [
                1526.999936,
                1667.0001919999997,
                80.00051199999984,
                91.00134399999979
            ],
            "area": 7280.154112688097
        },
        {
            "id": 778,
            "image_id": 370,
            "category_id": 5,
            "bbox": [
                651.9991039999999,
                905.0013439999999,
                78.99903999999992,
                88.0
            ],
            "area": 6951.915519999993
        },
        {
            "id": 779,
            "image_id": 370,
            "category_id": 5,
            "bbox": [
                1453.998464,
                83.9985919999999,
                86.00012800000013,
                91.00134400000002
            ],
            "area": 7826.127232172045
        },
        {
            "id": 780,
            "image_id": 370,
            "category_id": 5,
            "bbox": [
                1518.998912,
                220.00217599999985,
                78.00063999999976,
                84.99865599999998
            ],
            "area": 6629.949567139818
        },
        {
            "id": 781,
            "image_id": 370,
            "category_id": 5,
            "bbox": [
                1028.999552,
                1695.9998719999996,
                84.99865599999998,
                91.00134399999979
            ],
            "area": 7734.991934193645
        },
        {
            "id": 782,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                1340.00128,
                1075.0007040000003,
                84.00025600000026,
                86.99852799999985
            ],
            "area": 7307.8986236231785
        },
        {
            "id": 783,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                706.0019200000002,
                1261.9979519999997,
                86.99852799999985,
                91.00134400000024
            ],
            "area": 7916.98297402164
        },
        {
            "id": 784,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                1504.9999360000004,
                837.000576,
                82.00038399999994,
                82.99878400000011
            ],
            "area": 6805.93215953306
        },
        {
            "id": 785,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                1225.0009599999998,
                580.0001280000001,
                78.99904000000015,
                80.00051199999983
            ],
            "area": 6319.963647508479
        },
        {
            "id": 786,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                1730.000896,
                528.000384,
                88.0,
                82.99878400000011
            ],
            "area": 7303.89299200001
        },
        {
            "id": 787,
            "image_id": 371,
            "category_id": 5,
            "bbox": [
                885.0012159999997,
                1758.9984,
                95.99948800000016,
                95.00108799999998
            ],
            "area": 9120.055807442957
        },
        {
            "id": 788,
            "image_id": 372,
            "category_id": 5,
            "bbox": [
                986.0005120000001,
                864.9988480000002,
                84.00025599999981,
                80.00051199999983
            ],
            "area": 6720.0634881310425
        },
        {
            "id": 789,
            "image_id": 372,
            "category_id": 5,
            "bbox": [
                1240.0011519999998,
                1364.0007040000003,
                93.99961600000029,
                82.00038399999994
            ],
            "area": 7708.004607852562
        },
        {
            "id": 790,
            "image_id": 372,
            "category_id": 5,
            "bbox": [
                1037.00032,
                1003.9991680000003,
                82.00038399999994,
                78.00063999999975
            ],
            "area": 6396.082432245735
        },
        {
            "id": 791,
            "image_id": 372,
            "category_id": 5,
            "bbox": [
                1336.999552,
                675.0002559999997,
                80.99891200000047,
                86.00012800000013
            ],
            "area": 6965.916799860787
        },
        {
            "id": 792,
            "image_id": 372,
            "category_id": 5,
            "bbox": [
                1807.9985920000001,
                1095.0010240000004,
                78.0006400000002,
                82.00038399999949
            ],
            "area": 6396.0824322457365
        },
        {
            "id": 793,
            "image_id": 373,
            "category_id": 5,
            "bbox": [
                615.0002559999999,
                1008.9991679999997,
                101.99910400000022,
                93.99961600000029
            ],
            "area": 9587.876608344113
        },
        {
            "id": 794,
            "image_id": 373,
            "category_id": 5,
            "bbox": [
                1114.998976,
                1012.000512,
                103.00057599999991,
                97.99936000000004
            ],
            "area": 10093.990527631355
        },
        {
            "id": 795,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1095.001792,
                979.9991679999997,
                72.99942400000009,
                76.00076800000011
            ],
            "area": 5548.012287557646
        },
        {
            "id": 796,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1124.9998720000003,
                979.9991679999999,
                74.00089599999978,
                82.99878400000011
            ],
            "area": 6141.984382910455
        },
        {
            "id": 797,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1070.00032,
                1058.0018559999999,
                97.00095999999985,
                84.99865599999998
            ],
            "area": 8244.951230709745
        },
        {
            "id": 798,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1394.001088,
                1047.0010240000001,
                78.9990399999997,
                78.00063999999975
            ],
            "area": 6161.975679385557
        },
        {
            "id": 799,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1504.000192,
                467.99967999999984,
                89.00147199999994,
                86.00012800000013
            ],
            "area": 7654.137984188422
        },
        {
            "id": 800,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                1206.9992320000001,
                519.0010240000001,
                74.99929599999996,
                78.00063999999975
            ],
            "area": 5849.993087549418
        },
        {
            "id": 801,
            "image_id": 374,
            "category_id": 5,
            "bbox": [
                770.001088,
                310.0005759999999,
                84.00025600000004,
                76.99916800000028
            ],
            "area": 6467.949823787035
        },
        {
            "id": 802,
            "image_id": 375,
            "category_id": 5,
            "bbox": [
                813.9997440000001,
                931.9995520000002,
                76.00076800000011,
                78.9990399999997
            ],
            "area": 6003.9877112627055
        },
        {
            "id": 803,
            "image_id": 375,
            "category_id": 5,
            "bbox": [
                853.0018560000003,
                980.999488,
                78.99903999999992,
                74.00089600000001
            ],
            "area": 5845.999743139835
        },
        {
            "id": 804,
            "image_id": 375,
            "category_id": 5,
            "bbox": [
                1180.999296,
                988.9989760000001,
                88.0,
                86.00012800000013
            ],
            "area": 7568.011264000012
        },
        {
            "id": 805,
            "image_id": 375,
            "category_id": 5,
            "bbox": [
                1586.9994240000003,
                1411.9995519999998,
                86.00012800000013,
                89.00147200000038
            ],
            "area": 7654.13798418846
        },
        {
            "id": 806,
            "image_id": 375,
            "category_id": 5,
            "bbox": [
                497.9984639999999,
                434.00070400000004,
                76.00076800000011,
                78.99904000000015
            ],
            "area": 6003.98771126274
        },
        {
            "id": 807,
            "image_id": 376,
            "category_id": 3,
            "bbox": [
                1041.001088,
                1244.9996159999998,
                122.00089600000001,
                132.99865599999976
            ],
            "area": 16225.955198795747
        },
        {
            "id": 808,
            "image_id": 377,
            "category_id": 3,
            "bbox": [
                1178.0018560000003,
                798.9992319999999,
                134.99852799999962,
                141.00121599999989
            ],
            "area": 19034.95660620998
        },
        {
            "id": 809,
            "image_id": 378,
            "category_id": 3,
            "bbox": [
                1046.001088,
                1308.0012799999997,
                147.99923200000012,
                128.00051200000007
            ],
            "area": 18943.97747160681
        },
        {
            "id": 810,
            "image_id": 378,
            "category_id": 3,
            "bbox": [
                1221.9990400000002,
                952.9994240000001,
                139.99974399999974,
                134.00012800000013
            ],
            "area": 18759.983615967216
        },
        {
            "id": 811,
            "image_id": 379,
            "category_id": 3,
            "bbox": [
                926.000128,
                1616.99968,
                122.99929599999996,
                114.00140800000008
            ],
            "area": 14022.092927008773
        },
        {
            "id": 812,
            "image_id": 379,
            "category_id": 3,
            "bbox": [
                1095.0000639999996,
                309.99884799999984,
                118.99955200000022,
                126.00063999999998
            ],
            "area": 14994.019711713305
        },
        {
            "id": 813,
            "image_id": 380,
            "category_id": 3,
            "bbox": [
                918.9992960000001,
                1000.0016639999999,
                143.99948800000016,
                122.99929599999996
            ],
            "area": 17711.835648360462
        },
        {
            "id": 814,
            "image_id": 380,
            "category_id": 3,
            "bbox": [
                811.000064,
                999.0001920000001,
                132.00025600000004,
                124.00076799999988
            ],
            "area": 16368.133120196597
        },
        {
            "id": 815,
            "image_id": 381,
            "category_id": 3,
            "bbox": [
                587.0018559999999,
                1418.999296,
                124.99916800000028,
                126.0006400000002
            ],
            "area": 15749.97516746758
        },
        {
            "id": 816,
            "image_id": 381,
            "category_id": 3,
            "bbox": [
                1455.9984639999998,
                1070.0001279999997,
                157.0001920000002,
                145.0009600000003
            ],
            "area": 22765.178560184395
        },
        {
            "id": 817,
            "image_id": 382,
            "category_id": 3,
            "bbox": [
                896.0003200000001,
                1173.0005759999997,
                143.00108799999998,
                134.99852799999962
            ],
            "area": 19304.93638239841
        },
        {
            "id": 818,
            "image_id": 383,
            "category_id": 3,
            "bbox": [
                886.9995519999999,
                1161.9992959999997,
                149.99910400000022,
                145.9993599999998
            ],
            "area": 21899.77318457344
        },
        {
            "id": 819,
            "image_id": 384,
            "category_id": 3,
            "bbox": [
                679.0001279999999,
                769.9997440000002,
                141.99961600000006,
                122.99929599999996
            ],
            "area": 17465.85280027034
        },
        {
            "id": 820,
            "image_id": 385,
            "category_id": 3,
            "bbox": [
                672.00064,
                581.9992960000001,
                149.99910400000022,
                126.00063999999998
            ],
            "area": 18899.983103426584
        },
        {
            "id": 821,
            "image_id": 385,
            "category_id": 3,
            "bbox": [
                1244.000896,
                1852.0009599999996,
                128.99891200000002,
                137.99987199999987
            ],
            "area": 17801.83334413925
        },
        {
            "id": 822,
            "image_id": 386,
            "category_id": 3,
            "bbox": [
                672.0014079999999,
                1125.999104,
                139.9997440000002,
                126.0006400000002
            ],
            "area": 17640.05734383621
        },
        {
            "id": 823,
            "image_id": 387,
            "category_id": 3,
            "bbox": [
                1153.0,
                581.0009599999998,
                137.00147200000015,
                132.9986560000002
            ],
            "area": 18221.01164602168
        },
        {
            "id": 824,
            "image_id": 388,
            "category_id": 3,
            "bbox": [
                908.9987199999998,
                693.000512,
                139.9997440000002,
                137.00147200000015
            ],
            "area": 19180.171007623216
        },
        {
            "id": 825,
            "image_id": 389,
            "category_id": 3,
            "bbox": [
                774.9992319999999,
                1157.0006399999997,
                124.00076800000011,
                122.00089600000024
            ],
            "area": 15128.20480068817
        },
        {
            "id": 826,
            "image_id": 390,
            "category_id": 3,
            "bbox": [
                855.997952,
                1016.0018560000002,
                137.00147200000015,
                134.99852799999962
            ],
            "area": 18494.997053833184
        },
        {
            "id": 827,
            "image_id": 391,
            "category_id": 3,
            "bbox": [
                1005.9988480000001,
                984.001088,
                137.00147200000015,
                122.99929599999996
            ],
            "area": 16851.084606963726
        },
        {
            "id": 828,
            "image_id": 392,
            "category_id": 3,
            "bbox": [
                895.0008320000001,
                705.9992319999999,
                128.00051199999984,
                126.00063999999998
            ],
            "area": 16128.146432327658
        },
        {
            "id": 829,
            "image_id": 392,
            "category_id": 3,
            "bbox": [
                776.999168,
                1432.000384,
                136.0,
                134.99852800000008
            ],
            "area": 18359.79980800001
        },
        {
            "id": 830,
            "image_id": 393,
            "category_id": 3,
            "bbox": [
                979.9996799999998,
                676.999616,
                120.99942400000009,
                118.00115200000005
            ],
            "area": 14278.071423336465
        },
        {
            "id": 831,
            "image_id": 394,
            "category_id": 3,
            "bbox": [
                1078.999872,
                800.0015360000002,
                137.99987199999987,
                126.9990399999997
            ],
            "area": 17525.851264122823
        },
        {
            "id": 832,
            "image_id": 395,
            "category_id": 4,
            "bbox": [
                1236.7439340392154,
                957.4595303135887,
                133.5099239215687,
                169.08173937282243
            ],
            "area": 22574.09016019203
        },
        {
            "id": 833,
            "image_id": 396,
            "category_id": 4,
            "bbox": [
                1098.744002039216,
                1047.459290313589,
                131.5101079215686,
                180.08141937282204
            ],
            "area": 23682.526896389078
        },
        {
            "id": 834,
            "image_id": 396,
            "category_id": 4,
            "bbox": [
                578.7459220392157,
                1029.460370313589,
                131.5101079215686,
                172.08053937282213
            ],
            "area": 22630.33030412157
        },
        {
            "id": 835,
            "image_id": 397,
            "category_id": 4,
            "bbox": [
                775.7450180392156,
                1008.4595303135889,
                135.5097399215687,
                175.0793393728221
            ],
            "area": 23724.95574405118
        },
        {
            "id": 836,
            "image_id": 397,
            "category_id": 4,
            "bbox": [
                866.7446820392156,
                929.4605303135891,
                136.51079592156862,
                178.07813937282202
            ],
            "area": 24309.58854201596
        },
        {
            "id": 837,
            "image_id": 398,
            "category_id": 4,
            "bbox": [
                1007.9989759999997,
                1039.000128,
                89.00147200000038,
                107.99872000000005
            ],
            "area": 9612.045054115884
        },
        {
            "id": 838,
            "image_id": 398,
            "category_id": 4,
            "bbox": [
                1051.9992320000001,
                1046.001216,
                89.00147200000015,
                91.99974399999996
            ],
            "area": 8188.112639623178
        },
        {
            "id": 839,
            "image_id": 399,
            "category_id": 7,
            "bbox": [
                1153.998848,
                1009.9987200000003,
                126.00063999999998,
                126.00063999999998
            ],
            "area": 15876.161280409593
        },
        {
            "id": 840,
            "image_id": 399,
            "category_id": 7,
            "bbox": [
                654.000128,
                1050.999168,
                82.998784,
                89.99987199999987
            ],
            "area": 7469.879936155638
        },
        {
            "id": 841,
            "image_id": 399,
            "category_id": 7,
            "bbox": [
                711.001088,
                1511.9988480000004,
                91.99974399999996,
                95.00108799999975
            ],
            "area": 8740.075775721445
        },
        {
            "id": 842,
            "image_id": 399,
            "category_id": 7,
            "bbox": [
                645.0007039999999,
                1480.0008959999998,
                99.00083200000006,
                99.00083200000017
            ],
            "area": 9801.164736692246
        },
        {
            "id": 843,
            "image_id": 400,
            "category_id": 7,
            "bbox": [
                1152.9998719999999,
                1045.0009599999998,
                112.00153600000021,
                109.99859199999992
            ],
            "area": 12320.011261837326
        },
        {
            "id": 844,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                465.00025600000004,
                995.0011520000003,
                95.99948799999993,
                105.99884799999973
            ],
            "area": 10175.83513658979
        },
        {
            "id": 845,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                581.0005120000001,
                1108.0000640000003,
                105.99884799999995,
                116.99968000000013
            ],
            "area": 12401.831296368648
        },
        {
            "id": 846,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1303.9987840000001,
                883.9990400000002,
                103.00057599999991,
                114.0014080000002
            ],
            "area": 11742.210688811017
        },
        {
            "id": 847,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1246.0009599999998,
                1161.9981440000001,
                103.99897600000008,
                116.00127999999995
            ],
            "area": 12064.014334689286
        },
        {
            "id": 848,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1778.000704,
                1152.99872,
                112.99993599999993,
                112.99993599999993
            ],
            "area": 12768.985536004082
        },
        {
            "id": 849,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1510.99936,
                1415.0019199999997,
                109.99859199999992,
                109.99859199999992
            ],
            "area": 12099.690241982446
        },
        {
            "id": 850,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1461.9994239999996,
                1447.999808,
                84.00025600000026,
                91.99974399999974
            ],
            "area": 7728.002047934466
        },
        {
            "id": 851,
            "image_id": 401,
            "category_id": 7,
            "bbox": [
                1251.9990400000002,
                655.0014080000002,
                95.00108799999998,
                89.99987199999987
            ],
            "area": 8550.085759860722
        },
        {
            "id": 852,
            "image_id": 402,
            "category_id": 4,
            "bbox": [
                948.9994879999999,
                870.000768,
                116.00127999999995,
                120.00102400000014
            ],
            "area": 13920.27238531073
        },
        {
            "id": 853,
            "image_id": 402,
            "category_id": 4,
            "bbox": [
                964.0016,
                1171.0014720000001,
                145.9993599999998,
                143.99948799999993
            ],
            "area": 21023.83308832764
        },
        {
            "id": 854,
            "image_id": 402,
            "category_id": 4,
            "bbox": [
                1504.000832,
                1272.9995519999998,
                128.99891200000047,
                126.0006400000002
            ],
            "area": 16253.945471303767
        },
        {
            "id": 855,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                946.001216,
                544.000128,
                84.99865599999998,
                89.99987199999987
            ],
            "area": 7649.868160172019
        },
        {
            "id": 856,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                1545.0012799999997,
                851.9988479999998,
                97.99936000000002,
                103.00057599999991
            ],
            "area": 10093.990527631353
        },
        {
            "id": 857,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                1029.998912,
                220.99929600000013,
                99.00083200000017,
                103.99897599999997
            ],
            "area": 10295.985151148046
        },
        {
            "id": 858,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                1142.9993600000003,
                225.99897600000017,
                111.00006400000007,
                114.99980799999992
            ],
            "area": 12764.98604798771
        },
        {
            "id": 859,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                761.0007679999999,
                991.0007039999997,
                105.00044800000023,
                114.99980800000026
            ],
            "area": 12075.031359914037
        },
        {
            "id": 860,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                1057.0002559999998,
                1556.9998080000003,
                88.0,
                93.00121600000011
            ],
            "area": 8184.10700800001
        },
        {
            "id": 861,
            "image_id": 402,
            "category_id": 7,
            "bbox": [
                1345.001792,
                1664.00064,
                105.99884800000018,
                103.99897599999986
            ],
            "area": 11023.771649179651
        },
        {
            "id": 862,
            "image_id": 403,
            "category_id": 7,
            "bbox": [
                1025.999104,
                958.9997440000002,
                101.00070400000004,
                93.00121599999966
            ],
            "area": 9393.188288856034
        },
        {
            "id": 863,
            "image_id": 403,
            "category_id": 7,
            "bbox": [
                690.0006400000001,
                1015.9991679999996,
                101.99910399999999,
                107.00032000000033
            ],
            "area": 10913.936767713312
        },
        {
            "id": 864,
            "image_id": 403,
            "category_id": 7,
            "bbox": [
                561.0012160000001,
                1585.0011520000003,
                101.99910399999987,
                109.99859199999992
            ],
            "area": 11219.757825261546
        },
        {
            "id": 865,
            "image_id": 403,
            "category_id": 7,
            "bbox": [
                1643.001088,
                1312.000192,
                101.00070400000004,
                95.99948799999993
            ],
            "area": 9696.015871639549
        },
        {
            "id": 866,
            "image_id": 404,
            "category_id": 7,
            "bbox": [
                943.9423284705881,
                1075.43778,
                86.11713505882362,
                107.12380000000013
            ],
            "area": 9225.194752614421
        },
        {
            "id": 867,
            "image_id": 404,
            "category_id": 7,
            "bbox": [
                1004.9399604705882,
                1019.4357000000003,
                83.11886305882345,
                110.12667999999981
            ],
            "area": 9153.604434042856
        },
        {
            "id": 868,
            "image_id": 404,
            "category_id": 7,
            "bbox": [
                1334.941880470588,
                954.4351800000001,
                75.11630305882359,
                102.12580000000001
            ],
            "area": 7671.3125429248075
        },
        {
            "id": 869,
            "image_id": 404,
            "category_id": 7,
            "bbox": [
                1473.9422004705884,
                855.4380599999996,
                82.11739105882315,
                108.12340000000005
            ],
            "area": 8878.811520409563
        },
        {
            "id": 870,
            "image_id": 404,
            "category_id": 7,
            "bbox": [
                720.9412404705885,
                1575.4356599999999,
                84.11726305882348,
                104.12499999999952
            ],
            "area": 8758.710015999954
        },
        {
            "id": 871,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                718.999616,
                686.0004480000001,
                112.00153599999999,
                114.99980800000003
            ],
            "area": 12880.15513570509
        },
        {
            "id": 872,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                545.9984000000002,
                667.000128,
                97.00095999999996,
                103.00057599999991
            ],
            "area": 9991.154752552948
        },
        {
            "id": 873,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                500.00134399999996,
                804.0005760000003,
                103.99897599999997,
                109.00019199999974
            ],
            "area": 11335.908351803362
        },
        {
            "id": 874,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                1395.999296,
                767.0014080000001,
                109.0001920000002,
                112.99993599999993
            ],
            "area": 12317.014719987726
        },
        {
            "id": 875,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                1524.00032,
                704.999232,
                105.00044799999978,
                109.00019199999974
            ],
            "area": 11445.068992085964
        },
        {
            "id": 876,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                1604.9997440000002,
                801.999168,
                105.00044799999978,
                105.99884799999973
            ],
            "area": 11129.92652748385
        },
        {
            "id": 877,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                1723.999808,
                834.998592,
                93.00121600000011,
                91.00134400000002
            ],
            "area": 8463.235649634316
        },
        {
            "id": 878,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                1782.9991039999998,
                857.998656,
                89.99987199999987,
                103.00057599999991
            ],
            "area": 9270.03865592625
        },
        {
            "id": 879,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                995.0003839999999,
                1144.00032,
                93.99961600000006,
                95.99948799999993
            ],
            "area": 9023.915008196607
        },
        {
            "id": 880,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                901.0002559999999,
                1239.0003840000002,
                105.99884799999995,
                116.00127999999995
            ],
            "area": 12296.00204652543
        },
        {
            "id": 881,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                667.999808,
                1832.000832,
                95.99948800000016,
                101.99910399999999
            ],
            "area": 9791.861760458767
        },
        {
            "id": 882,
            "image_id": 405,
            "category_id": 7,
            "bbox": [
                228.00032000000004,
                727.9992960000001,
                82.998784,
                82.99878400000011
            ],
            "area": 6888.798145478666
        },
        {
            "id": 883,
            "image_id": 406,
            "category_id": 7,
            "bbox": [
                514.9985280000001,
                572.998912,
                91.00134400000002,
                91.99974399999996
            ],
            "area": 8372.100351655934
        },
        {
            "id": 884,
            "image_id": 406,
            "category_id": 7,
            "bbox": [
                1215.9997440000002,
                979.998976,
                84.00025599999981,
                88.0
            ],
            "area": 7392.022527999983
        },
        {
            "id": 885,
            "image_id": 406,
            "category_id": 7,
            "bbox": [
                1167.9997440000002,
                963.9984639999998,
                80.00051199999962,
                86.00012800000013
            ],
            "area": 6880.054272065514
        },
        {
            "id": 886,
            "image_id": 406,
            "category_id": 7,
            "bbox": [
                387.000576,
                1296.9986559999995,
                86.0001279999999,
                89.00147200000038
            ],
            "area": 7654.13798418844
        },
        {
            "id": 887,
            "image_id": 406,
            "category_id": 7,
            "bbox": [
                1006.0008959999999,
                1907.0010880000002,
                91.99974399999996,
                89.99987199999987
            ],
            "area": 8279.965184032753
        },
        {
            "id": 888,
            "image_id": 407,
            "category_id": 7,
            "bbox": [
                1117.0013439999998,
                1261.001664,
                107.00031999999987,
                109.99859199999992
            ],
            "area": 11769.884543549417
        },
        {
            "id": 889,
            "image_id": 407,
            "category_id": 7,
            "bbox": [
                1684.998784,
                1261.001664,
                103.00057599999991,
                105.99884800000018
            ],
            "area": 10917.942399336456
        },
        {
            "id": 890,
            "image_id": 407,
            "category_id": 7,
            "bbox": [
                1018.0,
                897.9987840000001,
                116.00127999999995,
                116.00127999999995
            ],
            "area": 13456.296961638389
        },
        {
            "id": 891,
            "image_id": 407,
            "category_id": 7,
            "bbox": [
                1032.9990400000002,
                263.99942399999975,
                112.9999359999997,
                101.99910400000022
            ],
            "area": 11525.89222405734
        },
        {
            "id": 892,
            "image_id": 408,
            "category_id": 4,
            "bbox": [
                972.0005120000002,
                966.0011520000003,
                112.99993599999993,
                112.9999359999997
            ],
            "area": 12768.985536004055
        },
        {
            "id": 893,
            "image_id": 408,
            "category_id": 7,
            "bbox": [
                1210.0006400000002,
                956.0002559999998,
                89.00147200000015,
                84.99865600000021
            ],
            "area": 7565.005502021663
        },
        {
            "id": 894,
            "image_id": 408,
            "category_id": 7,
            "bbox": [
                370.9990399999999,
                303.99897599999986,
                89.99987200000011,
                103.00057599999991
            ],
            "area": 9270.038655926275
        },
        {
            "id": 895,
            "image_id": 409,
            "category_id": 7,
            "bbox": [
                921.9987839999998,
                1056.0019839999998,
                143.0010880000002,
                128.99891200000025
            ],
            "area": 18446.984766816317
        },
        {
            "id": 896,
            "image_id": 409,
            "category_id": 7,
            "bbox": [
                1342.999488,
                1257.001408,
                132.00025600000004,
                114.99980799999958
            ],
            "area": 15180.004095950797
        },
        {
            "id": 897,
            "image_id": 409,
            "category_id": 7,
            "bbox": [
                523.00128,
                1370.99872,
                130.00038400000005,
                118.00115199999982
            ],
            "area": 15340.195072442351
        },
        {
            "id": 898,
            "image_id": 409,
            "category_id": 7,
            "bbox": [
                1000.999872,
                232.9993599999999,
                107.00031999999987,
                112.00153599999999
            ],
            "area": 11984.200192491504
        },
        {
            "id": 899,
            "image_id": 409,
            "category_id": 7,
            "bbox": [
                1851.0007680000003,
                423.9994240000001,
                114.9998079999998,
                109.00019199999997
            ],
            "area": 12535.001151963112
        },
        {
            "id": 900,
            "image_id": 410,
            "category_id": 7,
            "bbox": [
                943.998208,
                1585.9998079999996,
                112.00153599999999,
                107.00032000000056
            ],
            "area": 11984.20019249158
        },
        {
            "id": 901,
            "image_id": 410,
            "category_id": 7,
            "bbox": [
                1098.9990400000004,
                994.9992319999999,
                103.00057599999991,
                105.99884800000017
            ],
            "area": 10917.942399336456
        },
        {
            "id": 902,
            "image_id": 411,
            "category_id": 7,
            "bbox": [
                960.99936,
                907.0003839999997,
                103.00057599999991,
                103.99897600000031
            ],
            "area": 10711.954431410199
        },
        {
            "id": 903,
            "image_id": 411,
            "category_id": 7,
            "bbox": [
                1360.9998719999999,
                943.9995519999997,
                101.00070400000004,
                109.00019200000042
            ],
            "area": 11009.096128135216
        },
        {
            "id": 904,
            "image_id": 411,
            "category_id": 7,
            "bbox": [
                1224.0009599999998,
                2004.9992320000003,
                107.99872000000005,
                101.99910399999999
            ],
            "area": 11015.772673146883
        },
        {
            "id": 905,
            "image_id": 412,
            "category_id": 4,
            "bbox": [
                673.9985919999999,
                767.000704,
                114.00140800000008,
                120.00102399999969
            ],
            "area": 13680.285697441766
        },
        {
            "id": 906,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                623.0018560000001,
                834.001024,
                101.99910399999999,
                97.9993599999998
            ],
            "area": 9995.846912573417
        },
        {
            "id": 907,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                1082.998528,
                800.9985279999999,
                93.00121599999989,
                91.00134400000002
            ],
            "area": 8463.235649634295
        },
        {
            "id": 908,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                1327.0013439999998,
                155.9998720000001,
                99.99923199999989,
                101.00070400000004
            ],
            "area": 10099.992831459322
        },
        {
            "id": 909,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                340.99993600000005,
                255.99961600000006,
                88.0,
                97.00095999999985
            ],
            "area": 8536.084479999987
        },
        {
            "id": 910,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                374.9977599999999,
                754.9999359999999,
                89.00147200000004,
                95.99948800000016
            ],
            "area": 8544.095743246353
        },
        {
            "id": 911,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                351.00083199999995,
                1349.9987200000003,
                93.99961600000006,
                95.00108799999953
            ],
            "area": 8930.065791582168
        },
        {
            "id": 912,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                878.0008959999999,
                1426.9999360000002,
                95.99948799999993,
                97.0009600000003
            ],
            "area": 9312.042495508502
        },
        {
            "id": 913,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                864.0002559999999,
                1366.000768,
                78.00063999999998,
                78.0006400000002
            ],
            "area": 6084.0998404096135
        },
        {
            "id": 914,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                888.001792,
                1514.0005120000003,
                76.99916799999983,
                70.00115199999982
            ],
            "area": 5390.03046304151
        },
        {
            "id": 915,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                1585.000192,
                1504.999552,
                95.99948799999993,
                99.00083200000017
            ],
            "area": 9504.029183574026
        },
        {
            "id": 916,
            "image_id": 412,
            "category_id": 7,
            "bbox": [
                1297.0017280000002,
                1084.0003840000002,
                93.99961599999983,
                86.00012800000013
            ],
            "area": 8083.979007950846
        },
        {
            "id": 917,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                1161.9993599999998,
                832.0008320000001,
                101.00070400000004,
                107.00032000000033
            ],
            "area": 10807.107648225317
        },
        {
            "id": 918,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                853.999104,
                776.0013439999999,
                89.99987199999987,
                93.99961599999983
            ],
            "area": 8459.953408049125
        },
        {
            "id": 919,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                763.0018560000001,
                285.00051199999996,
                103.99897599999986,
                97.99936000000002
            ],
            "area": 10191.833088655349
        },
        {
            "id": 920,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                432.9984000000001,
                582.001472,
                97.00095999999996,
                101.99910400000022
            ],
            "area": 9894.011007139858
        },
        {
            "id": 921,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                573.9985919999999,
                812.000576,
                86.00012800000013,
                82.99878400000011
            ],
            "area": 7137.906047844373
        },
        {
            "id": 922,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                1770.998784,
                669.002048,
                97.0009600000003,
                82.99878400000011
            ],
            "area": 8050.9617268326765
        },
        {
            "id": 923,
            "image_id": 413,
            "category_id": 7,
            "bbox": [
                1110.001152,
                1719.9992960000002,
                89.99987199999987,
                89.99987199999987
            ],
            "area": 8099.97696001636
        },
        {
            "id": 924,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                1104.9982719999998,
                1053.998912,
                97.00096000000008,
                93.00121599999966
            ],
            "area": 9021.207233167333
        },
        {
            "id": 925,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                1013.999488,
                1233.99968,
                97.00096000000008,
                91.99974399999974
            ],
            "area": 8924.063487754222
        },
        {
            "id": 926,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                991.9993600000001,
                959.0003839999998,
                97.99936000000002,
                101.00070400000004
            ],
            "area": 9898.004351549447
        },
        {
            "id": 927,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                1267.000192,
                859.00064,
                107.99872000000005,
                105.00044799999978
            ],
            "area": 11339.91398342654
        },
        {
            "id": 928,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                246.00102400000003,
                987.000128,
                103.00057599999997,
                103.00057599999991
            ],
            "area": 10609.118656331764
        },
        {
            "id": 929,
            "image_id": 414,
            "category_id": 7,
            "bbox": [
                1057.001344,
                653.001536,
                88.00000000000001,
                91.99974400000019
            ],
            "area": 8095.977472000018
        },
        {
            "id": 930,
            "image_id": 415,
            "category_id": 4,
            "bbox": [
                1032.0000639999998,
                963.999296,
                134.00012800000013,
                122.99929599999996
            ],
            "area": 16481.9214079099
        },
        {
            "id": 931,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                989.00128,
                713.0,
                91.99974400000019,
                99.99923199999989
            ],
            "area": 9199.903744196617
        },
        {
            "id": 932,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                1408.000576,
                796.9992320000001,
                89.00147200000015,
                97.9993599999998
            ],
            "area": 8722.087295057916
        },
        {
            "id": 933,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                529.0,
                679.0006400000002,
                105.00044800000012,
                105.99884799999973
            ],
            "area": 11129.926527483887
        },
        {
            "id": 934,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                257.9989120000001,
                1424.9989759999999,
                93.99961599999995,
                91.00134400000024
            ],
            "area": 8554.091391483922
        },
        {
            "id": 935,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                615.0006400000001,
                1723.999808,
                91.99974399999996,
                91.00134400000024
            ],
            "area": 8372.100351655956
        },
        {
            "id": 936,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                883.9987839999997,
                1791.0001280000004,
                95.00108800000021,
                95.00108799999953
            ],
            "area": 9025.206721183718
        },
        {
            "id": 937,
            "image_id": 415,
            "category_id": 7,
            "bbox": [
                437.9981439999999,
                1386.9998720000006,
                97.00096000000008,
                86.99852799999962
            ],
            "area": 8438.94073458685
        },
        {
            "id": 938,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                773.0017280000003,
                1182.0,
                99.99923199999967,
                97.0009600000003
            ],
            "area": 9700.021503262718
        },
        {
            "id": 939,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                668.0007680000001,
                1344.00192,
                95.99948800000016,
                99.99923200000013
            ],
            "area": 9599.875072393244
        },
        {
            "id": 940,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                1338.999296,
                633.0013439999999,
                97.0009600000003,
                93.99961599999983
            ],
            "area": 9118.052991631372
        },
        {
            "id": 941,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                675.00032,
                225.00134399999993,
                99.00083200000017,
                103.99897599999997
            ],
            "area": 10295.985151148046
        },
        {
            "id": 942,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                761.00096,
                952.0008959999999,
                78.00064000000009,
                80.99891200000002
            ],
            "area": 6317.966975303689
        },
        {
            "id": 943,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                557.9985920000001,
                728.0014079999999,
                84.00025599999981,
                78.99904000000015
            ],
            "area": 6635.939583754238
        },
        {
            "id": 944,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                206.999552,
                1149.9989759999999,
                99.00083199999995,
                93.00121600000011
            ],
            "area": 9207.197761011717
        },
        {
            "id": 945,
            "image_id": 416,
            "category_id": 7,
            "bbox": [
                404.9991680000001,
                487.99987199999987,
                95.00108799999987,
                99.00083200000017
            ],
            "area": 9405.18675290522
        },
        {
            "id": 946,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1004.0001920000001,
                1120.9999360000004,
                89.99987199999987,
                91.99974399999974
            ],
            "area": 8279.965184032731
        },
        {
            "id": 947,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                888.998336,
                977.0014720000003,
                101.00070400000004,
                114.9998079999998
            ],
            "area": 11615.061567864817
        },
        {
            "id": 948,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                968.9993599999998,
                951.9999999999999,
                89.00147200000015,
                93.00121599999989
            ],
            "area": 8277.245121789956
        },
        {
            "id": 949,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1043.0007679999997,
                980.9996799999999,
                89.00147200000015,
                95.99948800000038
            ],
            "area": 8544.095743246384
        },
        {
            "id": 950,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1370.0013439999998,
                1291.9997439999995,
                107.0003200000001,
                109.00019200000042
            ],
            "area": 11663.055424061497
        },
        {
            "id": 951,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1336.0004479999998,
                1026.9998079999998,
                99.00083200000017,
                103.9989760000003
            ],
            "area": 10295.98515114808
        },
        {
            "id": 952,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1547.9991679999998,
                722.999296,
                91.00134400000002,
                93.99961600000006
            ],
            "area": 8554.091391483911
        },
        {
            "id": 953,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1451.0007679999997,
                587.0003200000002,
                99.00083200000017,
                101.00070400000004
            ],
            "area": 9999.15372858575
        },
        {
            "id": 954,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1835.0007679999997,
                1563.0008319999997,
                97.99936000000025,
                99.00083200000017
            ],
            "area": 9702.018175467561
        },
        {
            "id": 955,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                886.998464,
                1697.0014719999995,
                84.00025599999981,
                84.99865600000021
            ],
            "area": 7139.908863655937
        },
        {
            "id": 956,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                880.9988479999998,
                380.9981439999998,
                97.00096000000009,
                97.00096000000008
            ],
            "area": 9409.186240921616
        },
        {
            "id": 957,
            "image_id": 417,
            "category_id": 7,
            "bbox": [
                1460.0001920000002,
                418.00038400000005,
                101.00070400000004,
                95.99948800000016
            ],
            "area": 9696.01587163957
        },
        {
            "id": 958,
            "image_id": 418,
            "category_id": 7,
            "bbox": [
                1227.99904,
                835.998016,
                118.00115200000005,
                114.00140800000008
            ],
            "area": 13452.297473622031
        },
        {
            "id": 959,
            "image_id": 418,
            "category_id": 7,
            "bbox": [
                869.0005120000001,
                1042.000192,
                112.00153599999976,
                101.00070400000004
            ],
            "area": 11312.233985081324
        },
        {
            "id": 960,
            "image_id": 418,
            "category_id": 7,
            "bbox": [
                129.00025599999998,
                836.9994879999999,
                103.99897599999997,
                97.0009600000003
            ],
            "area": 10088.00051101699
        },
        {
            "id": 961,
            "image_id": 418,
            "category_id": 7,
            "bbox": [
                1978.998592,
                663.0014079999999,
                93.00121599999966,
                91.99974400000019
            ],
            "area": 8556.08806368869
        },
        {
            "id": 962,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                1132.00192,
                1229.99872,
                84.99865599999998,
                86.00012800000013
            ],
            "area": 7309.895295827978
        },
        {
            "id": 963,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                1060.0019200000002,
                1268.0008960000002,
                86.99852799999985,
                88.0
            ],
            "area": 7655.870463999987
        },
        {
            "id": 964,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                1295.9991039999998,
                1210.9999360000002,
                89.00147200000015,
                93.00121599999989
            ],
            "area": 8277.245121789956
        },
        {
            "id": 965,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                949.9997440000002,
                826.0015360000002,
                93.00121599999966,
                78.9990399999997
            ],
            "area": 7347.006782832585
        },
        {
            "id": 966,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                937.9989759999999,
                984.00064,
                86.00012800000013,
                101.00070400000004
            ],
            "area": 8686.07347209013
        },
        {
            "id": 967,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                1684.9987840000001,
                1350.0002559999998,
                82.00038399999949,
                86.00012800000013
            ],
            "area": 7052.043520049118
        },
        {
            "id": 968,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                698.9989120000001,
                811.0009599999998,
                126.00063999999998,
                99.99923200000012
            ],
            "area": 12599.967231508494
        },
        {
            "id": 969,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                474.99942400000003,
                502.99916799999994,
                99.00083199999983,
                99.99923199999989
            ],
            "area": 9900.007167360996
        },
        {
            "id": 970,
            "image_id": 419,
            "category_id": 7,
            "bbox": [
                309.9992319999999,
                427.0009599999999,
                99.00083200000006,
                97.00096000000008
            ],
            "area": 9603.175744798733
        },
        {
            "id": 971,
            "image_id": 420,
            "category_id": 7,
            "bbox": [
                1202.001216,
                1190.9985919999997,
                105.99884799999973,
                111.00006400000007
            ],
            "area": 11765.87891192625
        },
        {
            "id": 972,
            "image_id": 420,
            "category_id": 7,
            "bbox": [
                1022.0019840000001,
                1433.9983999999997,
                107.99872000000005,
                97.00096000000009
            ],
            "area": 10475.979518771215
        },
        {
            "id": 973,
            "image_id": 420,
            "category_id": 7,
            "bbox": [
                1384.9987200000003,
                924.0003200000002,
                116.99967999999967,
                112.9999359999997
            ],
            "area": 13220.956352020408
        },
        {
            "id": 974,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                951.0002559999998,
                940.9992319999999,
                86.00012800000013,
                86.00012800000013
            ],
            "area": 7396.022016016406
        },
        {
            "id": 975,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                984.0012160000001,
                876.00032,
                88.0,
                88.0
            ],
            "area": 7744.0
        },
        {
            "id": 976,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                1099.999936,
                541.0002559999997,
                84.00025599999981,
                82.00038400000017
            ],
            "area": 6888.053248098302
        },
        {
            "id": 977,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                1328.000704,
                831.000128,
                89.00147200000015,
                84.99865599999998
            ],
            "area": 7565.005502021643
        },
        {
            "id": 978,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                1071.001792,
                1461.9981440000001,
                97.99936000000002,
                95.00108799999998
            ],
            "area": 9310.04582330368
        },
        {
            "id": 979,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                1067.9989119999998,
                679.0021760000001,
                91.99974399999996,
                86.99852799999985
            ],
            "area": 8003.842304376815
        },
        {
            "id": 980,
            "image_id": 421,
            "category_id": 7,
            "bbox": [
                552.999616,
                923.0003839999999,
                107.99872000000005,
                105.99884800000018
            ],
            "area": 11447.739905474584
        },
        {
            "id": 981,
            "image_id": 422,
            "category_id": 7,
            "bbox": [
                1011.0001919999999,
                883.9987840000001,
                93.99961600000006,
                91.99974399999974
            ],
            "area": 8647.940608098284
        },
        {
            "id": 982,
            "image_id": 422,
            "category_id": 7,
            "bbox": [
                770.0002560000001,
                480.00006399999995,
                99.99923199999989,
                95.99948800000016
            ],
            "area": 9599.87507239322
        },
        {
            "id": 983,
            "image_id": 423,
            "category_id": 4,
            "bbox": [
                994.9987199999999,
                925.999872,
                137.00147200000015,
                126.00063999999998
            ],
            "area": 17262.273152942096
        },
        {
            "id": 984,
            "image_id": 423,
            "category_id": 7,
            "bbox": [
                1031.001024,
                149.00044800000023,
                109.00019199999974,
                112.00153599999976
            ],
            "area": 12208.188928294858
        },
        {
            "id": 985,
            "image_id": 423,
            "category_id": 7,
            "bbox": [
                969.0003839999999,
                1235.9984640000002,
                107.0003200000001,
                105.00044799999978
            ],
            "area": 11235.081536143347
        },
        {
            "id": 986,
            "image_id": 423,
            "category_id": 7,
            "bbox": [
                1501.9985279999999,
                1021.999872,
                99.00083200000017,
                103.99897600000031
            ],
            "area": 10295.985151148081
        },
        {
            "id": 987,
            "image_id": 423,
            "category_id": 7,
            "bbox": [
                1675.998144,
                1392.0007679999997,
                97.0009600000003,
                95.99948799999993
            ],
            "area": 9312.042495508502
        },
        {
            "id": 988,
            "image_id": 424,
            "category_id": 4,
            "bbox": [
                1068.999808,
                889.9987840000002,
                124.99916799999983,
                116.00127999999995
            ],
            "area": 14500.063486935014
        },
        {
            "id": 989,
            "image_id": 424,
            "category_id": 7,
            "bbox": [
                828.0014079999999,
                1558.998976,
                95.99948800000016,
                91.99974399999974
            ],
            "area": 8831.92832013106
        },
        {
            "id": 990,
            "image_id": 425,
            "category_id": 4,
            "bbox": [
                1005.000704,
                915.999488,
                136.0,
                134.99852799999985
            ],
            "area": 18359.79980799998
        },
        {
            "id": 991,
            "image_id": 425,
            "category_id": 7,
            "bbox": [
                570.0008960000001,
                522.0016639999998,
                99.99923199999989,
                91.99974400000019
            ],
            "area": 9199.903744196617
        },
        {
            "id": 992,
            "image_id": 426,
            "category_id": 4,
            "bbox": [
                886.9998720000001,
                830.0007680000001,
                136.0,
                124.99916799999983
            ],
            "area": 16999.886847999976
        },
        {
            "id": 993,
            "image_id": 426,
            "category_id": 7,
            "bbox": [
                925.000512,
                52.99980800000003,
                111.00006400000007,
                101.00070400000004
            ],
            "area": 11211.084608045066
        },
        {
            "id": 994,
            "image_id": 426,
            "category_id": 7,
            "bbox": [
                774.00096,
                337.00006399999984,
                103.99897599999997,
                105.00044800000023
            ],
            "area": 10919.939071541268
        },
        {
            "id": 995,
            "image_id": 426,
            "category_id": 7,
            "bbox": [
                1188.998976,
                1309.9992320000001,
                112.00153599999999,
                118.99955200000022
            ],
            "area": 13328.132607311896
        },
        {
            "id": 996,
            "image_id": 427,
            "category_id": 7,
            "bbox": [
                1742.9995519999995,
                653.9999999999999,
                109.99859199999992,
                109.99859199999992
            ],
            "area": 12099.690241982446
        },
        {
            "id": 997,
            "image_id": 427,
            "category_id": 7,
            "bbox": [
                1623.0010879999998,
                435.000192,
                124.00076800000033,
                103.00057599999991
            ],
            "area": 12772.150528442391
        },
        {
            "id": 998,
            "image_id": 427,
            "category_id": 7,
            "bbox": [
                1374.9985280000003,
                1288.0008960000002,
                89.99987199999987,
                95.99948799999993
            ],
            "area": 8639.941632065516
        },
        {
            "id": 999,
            "image_id": 427,
            "category_id": 4,
            "bbox": [
                795.0003200000001,
                903.0009599999997,
                101.00070400000004,
                128.00051200000007
            ],
            "area": 12928.14182436046
        },
        {
            "id": 1000,
            "image_id": 427,
            "category_id": 7,
            "bbox": [
                576.0005120000001,
                1561.0018560000003,
                97.00095999999985,
                101.99910399999953
            ],
            "area": 9894.01100713978
        },
        {
            "id": 1001,
            "image_id": 428,
            "category_id": 7,
            "bbox": [
                921.998848,
                968.0002560000001,
                103.00057599999991,
                103.99897600000008
            ],
            "area": 10711.954431410175
        },
        {
            "id": 1002,
            "image_id": 429,
            "category_id": 7,
            "bbox": [
                876.0007039999999,
                1173.0009599999998,
                128.00051199999984,
                141.99961600000051
            ],
            "area": 18176.023551803435
        },
        {
            "id": 1003,
            "image_id": 429,
            "category_id": 4,
            "bbox": [
                1076.0001920000002,
                919.0003199999999,
                120.00102400000014,
                120.00102399999969
            ],
            "area": 14400.245761048556
        },
        {
            "id": 1004,
            "image_id": 430,
            "category_id": 7,
            "bbox": [
                915.0005120000001,
                693.0014080000001,
                107.99872000000005,
                112.99993599999993
            ],
            "area": 12203.848448081919
        },
        {
            "id": 1005,
            "image_id": 430,
            "category_id": 7,
            "bbox": [
                1376.0017280000002,
                762.0000640000002,
                97.9993599999998,
                101.99910399999976
            ],
            "area": 9995.846912573395
        },
        {
            "id": 1006,
            "image_id": 430,
            "category_id": 7,
            "bbox": [
                504.000704,
                1240.001728,
                99.99923199999989,
                95.99948799999993
            ],
            "area": 9599.875072393199
        },
        {
            "id": 1007,
            "image_id": 431,
            "category_id": 4,
            "bbox": [
                961.9989760000002,
                782.999744,
                112.00153599999999,
                101.00070400000004
            ],
            "area": 11312.233985081348
        },
        {
            "id": 1008,
            "image_id": 431,
            "category_id": 7,
            "bbox": [
                946.9999360000003,
                886.0008320000002,
                112.99993599999993,
                105.000448
            ],
            "area": 11865.043903971322
        },
        {
            "id": 1009,
            "image_id": 431,
            "category_id": 4,
            "bbox": [
                1552.999552,
                1610.0005760000004,
                101.99910399999976,
                105.00044799999978
            ],
            "area": 10709.951615598544
        },
        {
            "id": 1010,
            "image_id": 431,
            "category_id": 7,
            "bbox": [
                1029.9992320000001,
                1139.9984,
                91.99974399999996,
                91.00134400000024
            ],
            "area": 8372.100351655956
        },
        {
            "id": 1011,
            "image_id": 431,
            "category_id": 7,
            "bbox": [
                1114.9999360000004,
                1864.9996159999998,
                80.99891199999979,
                86.00012800000013
            ],
            "area": 6965.916799860729
        },
        {
            "id": 1012,
            "image_id": 431,
            "category_id": 7,
            "bbox": [
                555.998848,
                1732.000448,
                91.99974400000019,
                91.00134399999978
            ],
            "area": 8372.100351655932
        },
        {
            "id": 1013,
            "image_id": 432,
            "category_id": 4,
            "bbox": [
                975.9987839999999,
                969.998464,
                111.00006400000007,
                103.00057599999991
            ],
            "area": 11433.07052803686
        },
        {
            "id": 1014,
            "image_id": 432,
            "category_id": 4,
            "bbox": [
                1107.9980160000002,
                1028.000896,
                114.00140800000008,
                109.99859199999992
            ],
            "area": 12539.994366017536
        },
        {
            "id": 1015,
            "image_id": 432,
            "category_id": 7,
            "bbox": [
                806.000448,
                1349.0003199999999,
                95.00108799999998,
                99.00083200000017
            ],
            "area": 9405.18675290523
        },
        {
            "id": 1016,
            "image_id": 432,
            "category_id": 7,
            "bbox": [
                507.99955199999994,
                335.0007039999997,
                99.99923199999989,
                101.99910400000022
            ],
            "area": 10199.832064688138
        },
        {
            "id": 1017,
            "image_id": 432,
            "category_id": 7,
            "bbox": [
                1846.001472,
                1271.0007039999991,
                105.99884800000018,
                103.99897600000031
            ],
            "area": 11023.7716491797
        },
        {
            "id": 1018,
            "image_id": 432,
            "category_id": 7,
            "bbox": [
                1125.0015359999998,
                1876.9987840000003,
                91.99974400000019,
                101.00070400000004
            ],
            "area": 9292.0389118198
        },
        {
            "id": 1019,
            "image_id": 432,
            "category_id": 7,
            "bbox": [
                1818.0017280000002,
                673.0005759999999,
                95.99948799999993,
                99.00083200000017
            ],
            "area": 9504.029183574026
        },
        {
            "id": 1020,
            "image_id": 433,
            "category_id": 4,
            "bbox": [
                1070.000384,
                893.998912,
                128.99891200000002,
                118.99955200000022
            ],
            "area": 15350.812736487454
        },
        {
            "id": 1021,
            "image_id": 433,
            "category_id": 7,
            "bbox": [
                944.9991679999999,
                902.9983360000001,
                120.00102399999992,
                114.00140800000008
            ],
            "area": 13680.285697441792
        },
        {
            "id": 1022,
            "image_id": 433,
            "category_id": 7,
            "bbox": [
                1097.0017280000004,
                1710.0004480000002,
                105.99884799999973,
                103.99897600000031
            ],
            "area": 11023.771649179653
        },
        {
            "id": 1023,
            "image_id": 433,
            "category_id": 7,
            "bbox": [
                1088.0007679999999,
                1965.001024,
                97.99936000000002,
                95.99948799999993
            ],
            "area": 9407.888384327674
        },
        {
            "id": 1024,
            "image_id": 433,
            "category_id": 7,
            "bbox": [
                183.99872000000005,
                1049.00128,
                95.99948799999993,
                107.99872000000005
            ],
            "area": 10367.821824655357
        },
        {
            "id": 1025,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                1604.0001280000001,
                440.99929599999996,
                99.99923199999989,
                93.99961600000006
            ],
            "area": 9399.889408294908
        },
        {
            "id": 1026,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                1632.9998079999996,
                277.000576,
                82.99878400000011,
                78.00063999999998
            ],
            "area": 6473.958271221767
        },
        {
            "id": 1027,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                1316.0016640000001,
                320.0008959999999,
                101.99910399999999,
                93.00121599999989
            ],
            "area": 9486.040702910452
        },
        {
            "id": 1028,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                1248.9998079999996,
                431.0014720000001,
                82.99878400000011,
                82.99878400000011
            ],
            "area": 6888.798145478675
        },
        {
            "id": 1029,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                820.9980160000001,
                405.0000639999997,
                91.00134400000002,
                89.00147200000015
            ],
            "area": 8099.253569978383
        },
        {
            "id": 1030,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                1280.9992960000002,
                434.9996799999999,
                91.00134400000002,
                76.99916799999983
            ],
            "area": 7007.027774881778
        },
        {
            "id": 1031,
            "image_id": 434,
            "category_id": 4,
            "bbox": [
                883.0001920000002,
                1030.999936,
                105.99884799999995,
                103.99897600000031
            ],
            "area": 11023.771649179676
        },
        {
            "id": 1032,
            "image_id": 434,
            "category_id": 4,
            "bbox": [
                1018.9991679999999,
                1093.0005760000004,
                95.99948800000016,
                101.99910399999953
            ],
            "area": 9791.861760458723
        },
        {
            "id": 1033,
            "image_id": 434,
            "category_id": 4,
            "bbox": [
                1034.9996800000001,
                1644.9990399999997,
                101.99910400000022,
                116.00127999999995
            ],
            "area": 11832.02662285314
        },
        {
            "id": 1034,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                735.000448,
                1733.9994880000002,
                86.00012800000013,
                89.00147199999992
            ],
            "area": 7654.137984188421
        },
        {
            "id": 1035,
            "image_id": 434,
            "category_id": 7,
            "bbox": [
                288.99980800000003,
                670.0000000000001,
                101.00070400000004,
                82.99878400000011
            ],
            "area": 8382.935615143952
        },
        {
            "id": 1036,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                951.9998080000001,
                359.99840000000006,
                95.99948800000016,
                97.00096000000008
            ],
            "area": 9312.042495508502
        },
        {
            "id": 1037,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                1038.000448,
                486.999488,
                109.00019199999974,
                103.00057599999991
            ],
            "area": 11227.082560110555
        },
        {
            "id": 1038,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                1062.000448,
                743.0015360000001,
                93.99961599999983,
                93.99961600000029
            ],
            "area": 8835.927808147468
        },
        {
            "id": 1039,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                1423.0019199999997,
                657.9992960000002,
                82.99878400000011,
                91.00134400000002
            ],
            "area": 7553.000894365708
        },
        {
            "id": 1040,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                534.000448,
                1061.9995520000002,
                95.00108799999998,
                91.99974399999974
            ],
            "area": 8740.075775721445
        },
        {
            "id": 1041,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                1584.9992320000001,
                1318.998464,
                99.00083200000017,
                112.00153600000021
            ],
            "area": 11088.245249277992
        },
        {
            "id": 1042,
            "image_id": 435,
            "category_id": 7,
            "bbox": [
                1771.0011520000003,
                861.000128,
                74.99929599999996,
                86.00012800000013
            ],
            "area": 6449.949055909894
        },
        {
            "id": 1043,
            "image_id": 436,
            "category_id": 4,
            "bbox": [
                1046.9987840000001,
                934.9997440000002,
                114.99980800000026,
                126.9990399999997
            ],
            "area": 14604.865216184318
        },
        {
            "id": 1044,
            "image_id": 436,
            "category_id": 7,
            "bbox": [
                640.0002560000001,
                1085.999296,
                109.00019199999997,
                105.00044799999978
            ],
            "area": 11445.06899208599
        },
        {
            "id": 1045,
            "image_id": 437,
            "category_id": 4,
            "bbox": [
                1045.000384,
                232.99948800000004,
                105.99884800000018,
                111.00006400000007
            ],
            "area": 11765.878911926298
        },
        {
            "id": 1046,
            "image_id": 437,
            "category_id": 4,
            "bbox": [
                1711.000768,
                1047.9995520000002,
                126.9990399999997,
                130.0003839999997
            ],
            "area": 16509.923967631283
        },
        {
            "id": 1047,
            "image_id": 437,
            "category_id": 7,
            "bbox": [
                425.00166399999995,
                668.9992320000002,
                91.99974400000008,
                93.99961599999983
            ],
            "area": 8647.940608098295
        },
        {
            "id": 1048,
            "image_id": 437,
            "category_id": 7,
            "bbox": [
                744.9980800000002,
                1540.9987199999998,
                99.00083199999995,
                93.9996160000005
            ],
            "area": 9306.040191680557
        },
        {
            "id": 1049,
            "image_id": 437,
            "category_id": 7,
            "bbox": [
                1029.998272,
                1651.0008959999998,
                97.0009600000003,
                89.99987199999987
            ],
            "area": 8730.073983877135
        },
        {
            "id": 1050,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                1014.9997440000001,
                1029.997952,
                105.99884799999973,
                112.00153600000021
            ],
            "area": 11872.03379023052
        },
        {
            "id": 1051,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                421.99929599999996,
                350.0000000000001,
                95.00108799999998,
                86.99852799999985
            ],
            "area": 8264.954814398448
        },
        {
            "id": 1052,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                306.0021119999999,
                1312.998272,
                86.99852800000008,
                93.00121600000011
            ],
            "area": 8090.968894210065
        },
        {
            "id": 1053,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                1765.999296,
                1453.0016000000003,
                107.0003200000001,
                95.99948799999993
            ],
            "area": 10271.975935836163
        },
        {
            "id": 1054,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                863.000256,
                120.00089600000001,
                89.99987199999987,
                93.99961600000006
            ],
            "area": 8459.953408049145
        },
        {
            "id": 1055,
            "image_id": 438,
            "category_id": 7,
            "bbox": [
                320.99807999999996,
                812.0011519999998,
                91.00134400000002,
                84.00025600000026
            ],
            "area": 7644.136192344089
        },
        {
            "id": 1056,
            "image_id": 439,
            "category_id": 4,
            "bbox": [
                1036.999232,
                955.0001920000001,
                65.998848,
                63.000575999999995
            ],
            "area": 4157.965439336447
        },
        {
            "id": 1057,
            "image_id": 439,
            "category_id": 4,
            "bbox": [
                674.0009600000001,
                485.00108800000004,
                86.00064,
                61.000704
            ],
            "area": 5246.0995844505605
        },
        {
            "id": 1058,
            "image_id": 440,
            "category_id": 4,
            "bbox": [
                1003.001856,
                1028.998976,
                94.998528,
                74.001408
            ],
            "area": 7030.0248299274235
        },
        {
            "id": 1059,
            "image_id": 441,
            "category_id": 7,
            "bbox": [
                1077.0002559999998,
                1023.9993599999999,
                57.99936,
                49.001472
            ],
            "area": 2842.05401505792
        },
        {
            "id": 1060,
            "image_id": 442,
            "category_id": 4,
            "bbox": [
                1031.9994880000002,
                1044.000128,
                92.99865600000001,
                78.999552
            ],
            "area": 7346.852160602112
        },
        {
            "id": 1061,
            "image_id": 443,
            "category_id": 4,
            "bbox": [
                806.998656,
                573.000768,
                101.001216,
                99.00134399999999
            ],
            "area": 9999.256129634303
        },
        {
            "id": 1062,
            "image_id": 443,
            "category_id": 4,
            "bbox": [
                1468.000896,
                1161.0015360000002,
                109.000704,
                99.99974399999999
            ],
            "area": 10900.042495819775
        },
        {
            "id": 1063,
            "image_id": 444,
            "category_id": 4,
            "bbox": [
                1208.001216,
                652.001088,
                101.999616,
                109.99910399999999
            ],
            "area": 11219.866368344063
        },
        {
            "id": 1064,
            "image_id": 444,
            "category_id": 4,
            "bbox": [
                975.0007679999999,
                1492.001088,
                115.99872,
                96.0
            ],
            "area": 11135.877120000001
        },
        {
            "id": 1065,
            "image_id": 445,
            "category_id": 4,
            "bbox": [
                1047.000576,
                1044.999168,
                107.000832,
                97.999872
            ],
            "area": 10486.067839893503
        },
        {
            "id": 1066,
            "image_id": 446,
            "category_id": 4,
            "bbox": [
                1035.999936,
                1019.9996159999998,
                96.0,
                92.99865600000001
            ],
            "area": 8927.870976000002
        },
        {
            "id": 1067,
            "image_id": 447,
            "category_id": 4,
            "bbox": [
                1103.001984,
                951.9992960000002,
                94.998528,
                86.99904000000001
            ],
            "area": 8264.78073741312
        },
        {
            "id": 1068,
            "image_id": 448,
            "category_id": 4,
            "bbox": [
                966.001792,
                1529.9989759999999,
                88.998912,
                80.999424
            ],
            "area": 7208.860608626689
        },
        {
            "id": 1069,
            "image_id": 448,
            "category_id": 4,
            "bbox": [
                1080.0006400000002,
                725.999744,
                94.000128,
                88.000512
            ],
            "area": 8272.059392065536
        },
        {
            "id": 1070,
            "image_id": 449,
            "category_id": 4,
            "bbox": [
                970.9990399999999,
                1498.9992320000003,
                94.000128,
                84.999168
            ],
            "area": 7989.932671893504
        },
        {
            "id": 1071,
            "image_id": 449,
            "category_id": 4,
            "bbox": [
                1118.000384,
                1111.999424,
                101.999616,
                96.0
            ],
            "area": 9791.963136
        },
        {
            "id": 1072,
            "image_id": 449,
            "category_id": 4,
            "bbox": [
                901.998848,
                302.99897599999997,
                107.000832,
                105.99936
            ],
            "area": 11342.01971146752
        },
        {
            "id": 1073,
            "image_id": 450,
            "category_id": 4,
            "bbox": [
                1059.001536,
                1001.000896,
                101.99961600000002,
                78.001152
            ],
            "area": 7956.087551557634
        },
        {
            "id": 1074,
            "image_id": 450,
            "category_id": 7,
            "bbox": [
                982.9987199999999,
                1527.997888,
                84.000768,
                72.001536
            ],
            "area": 6048.184321179648
        },
        {
            "id": 1075,
            "image_id": 451,
            "category_id": 4,
            "bbox": [
                1047.0,
                968.0002559999999,
                109.000704,
                97.999872
            ],
            "area": 10682.055039909888
        },
        {
            "id": 1076,
            "image_id": 452,
            "category_id": 7,
            "bbox": [
                1068.0000639999998,
                1000.9983359999999,
                78.001152,
                76.00128000000001
            ],
            "area": 5928.187393474561
        },
        {
            "id": 1077,
            "image_id": 453,
            "category_id": 7,
            "bbox": [
                938.9985280000002,
                1062.9998079999998,
                96.0,
                86.00064
            ],
            "area": 8256.061440000001
        },
        {
            "id": 1078,
            "image_id": 453,
            "category_id": 4,
            "bbox": [
                1497.9980800000005,
                769.001728,
                97.001472,
                86.99904000000001
            ],
            "area": 8439.03494258688
        },
        {
            "id": 1079,
            "image_id": 454,
            "category_id": 4,
            "bbox": [
                1017.9991040000001,
                1012.9993599999998,
                72.99993599999999,
                65.998848
            ],
            "area": 4817.911680073727
        },
        {
            "id": 1080,
            "image_id": 455,
            "category_id": 4,
            "bbox": [
                1030.999552,
                982.0005119999997,
                94.998528,
                90.998784
            ],
            "area": 8644.750529789952
        },
        {
            "id": 1081,
            "image_id": 456,
            "category_id": 4,
            "bbox": [
                1043.9993599999998,
                1013.0012800000002,
                113.99884800000001,
                97.999872
            ],
            "area": 11171.872512147456
        },
        {
            "id": 1082,
            "image_id": 457,
            "category_id": 4,
            "bbox": [
                1016.000192,
                1033.0001920000002,
                94.998528,
                94.998528
            ],
            "area": 9024.720322166782
        },
        {
            "id": 1083,
            "image_id": 458,
            "category_id": 4,
            "bbox": [
                879.9992319999999,
                802.0002560000001,
                103.00108800000001,
                88.998912
            ],
            "area": 9166.984766816257
        },
        {
            "id": 1084,
            "image_id": 459,
            "category_id": 4,
            "bbox": [
                945.997824,
                1039.999808,
                122.001408,
                109.000704
            ],
            "area": 13298.239360991232
        },
        {
            "id": 1085,
            "image_id": 460,
            "category_id": 4,
            "bbox": [
                1040.998976,
                970.001152,
                138.000384,
                126.99955200000001
            ],
            "area": 17525.986943827967
        },
        {
            "id": 1086,
            "image_id": 461,
            "category_id": 4,
            "bbox": [
                1034.999552,
                956.9992319999999,
                136.998912,
                122.999808
            ],
            "area": 16850.839872208893
        },
        {
            "id": 1087,
            "image_id": 462,
            "category_id": 4,
            "bbox": [
                1040.999424,
                905.001664,
                130.000896,
                124.99967999999998
            ],
            "area": 16250.070399713279
        },
        {
            "id": 1088,
            "image_id": 463,
            "category_id": 7,
            "bbox": [
                995.999424,
                994.000512,
                99.99974399999999,
                90.998784
            ],
            "area": 9099.855104311295
        },
        {
            "id": 1089,
            "image_id": 463,
            "category_id": 7,
            "bbox": [
                850.999488,
                997.00032,
                105.99936,
                101.999616
            ],
            "area": 10811.89401624576
        },
        {
            "id": 1090,
            "image_id": 464,
            "category_id": 4,
            "bbox": [
                967.9994879999999,
                980.9998079999998,
                190.998528,
                178.000896
            ],
            "area": 33997.90911868109
        },
        {
            "id": 1091,
            "image_id": 465,
            "category_id": 4,
            "bbox": [
                958.0016640000001,
                989.0004480000001,
                147.999744,
                136.000512
            ],
            "area": 20128.040959868926
        },
        {
            "id": 1092,
            "image_id": 466,
            "category_id": 4,
            "bbox": [
                1008.0003839999999,
                957.998976,
                197.001216,
                180.999168
            ],
            "area": 35657.05619098829
        },
        {
            "id": 1093,
            "image_id": 467,
            "category_id": 4,
            "bbox": [
                932.001792,
                915.0001279999999,
                199.99948799999999,
                170.999808
            ],
            "area": 34199.8740480983
        },
        {
            "id": 1094,
            "image_id": 468,
            "category_id": 7,
            "bbox": [
                1000.998976,
                1021.0007680000001,
                113.00044799999999,
                109.99910399999999
            ],
            "area": 12429.94803159859
        },
        {
            "id": 1095,
            "image_id": 469,
            "category_id": 4,
            "bbox": [
                963.9988480000001,
                984.0005760000003,
                168.999936,
                153.00096000000002
            ],
            "area": 25857.152447938563
        },
        {
            "id": 1096,
            "image_id": 470,
            "category_id": 7,
            "bbox": [
                1010.000768,
                942.999936,
                147.999744,
                144.0
            ],
            "area": 21311.963136
        },
        {
            "id": 1097,
            "image_id": 471,
            "category_id": 4,
            "bbox": [
                1040.99808,
                958.9994880000002,
                176.001024,
                170.999808
            ],
            "area": 30096.141311803392
        },
        {
            "id": 1098,
            "image_id": 472,
            "category_id": 4,
            "bbox": [
                977.001344,
                931.9996159999998,
                193.99987199999998,
                180.999168
            ],
            "area": 35113.81542410649
        },
        {
            "id": 1099,
            "image_id": 473,
            "category_id": 4,
            "bbox": [
                1006.0000000000001,
                957.9996160000001,
                184.998912,
                165.000192
            ],
            "area": 30524.855999791103
        },
        {
            "id": 1100,
            "image_id": 474,
            "category_id": 7,
            "bbox": [
                1055.0002559999998,
                1022.0008959999998,
                105.99936,
                113.00044799999999
            ],
            "area": 11977.975167713279
        },
        {
            "id": 1101,
            "image_id": 475,
            "category_id": 7,
            "bbox": [
                974.998336,
                942.9987840000001,
                184.000512,
                188.000256
            ],
            "area": 34592.14336013107
        },
        {
            "id": 1102,
            "image_id": 476,
            "category_id": 4,
            "bbox": [
                990.000704,
                1018.00224,
                168.999936,
                142.998528
            ],
            "area": 24166.742080094205
        },
        {
            "id": 1103,
            "image_id": 477,
            "category_id": 4,
            "bbox": [
                1010.0005119999998,
                904.0001280000001,
                182.00064,
                165.000192
            ],
            "area": 30030.14054412288
        },
        {
            "id": 1104,
            "image_id": 478,
            "category_id": 4,
            "bbox": [
                1003.0006399999999,
                917.9994879999999,
                190.00012800000002,
                178.99929600000002
            ],
            "area": 34009.88915190989
        },
        {
            "id": 1105,
            "image_id": 479,
            "category_id": 4,
            "bbox": [
                962.998144,
                934.0008320000001,
                170.001408,
                176.001024
            ],
            "area": 29920.421889441794
        },
        {
            "id": 1106,
            "image_id": 480,
            "category_id": 4,
            "bbox": [
                1019.9999999999999,
                939.9997439999999,
                180.000768,
                178.000896
            ],
            "area": 32040.297984688128
        },
        {
            "id": 1107,
            "image_id": 481,
            "category_id": 4,
            "bbox": [
                977.0001920000001,
                945.0017919999999,
                163.00032,
                153.99936
            ],
            "area": 25101.944959795197
        },
        {
            "id": 1108,
            "image_id": 482,
            "category_id": 4,
            "bbox": [
                1075.9997439999997,
                1328.99936,
                151.999488,
                157.00070399999998
            ],
            "area": 23864.02662363955
        },
        {
            "id": 1109,
            "image_id": 482,
            "category_id": 4,
            "bbox": [
                1000.9984,
                962.999744,
                142.00012800000002,
                142.00012800000002
            ],
            "area": 20164.03635201639
        },
        {
            "id": 1110,
            "image_id": 483,
            "category_id": 4,
            "bbox": [
                968.0011519999998,
                987.9978879999999,
                140.998656,
                145.001472
            ],
            "area": 20445.012670021635
        },
        {
            "id": 1111,
            "image_id": 484,
            "category_id": 4,
            "bbox": [
                973.0013439999999,
                1001.0012160000001,
                151.99948800000004,
                134.00064
            ],
            "area": 20368.028671672328
        },
        {
            "id": 1112,
            "image_id": 485,
            "category_id": 4,
            "bbox": [
                992.999552,
                964.0007040000002,
                176.999424,
                168.999936
            ],
            "area": 29912.89132803686
        },
        {
            "id": 1113,
            "image_id": 486,
            "category_id": 4,
            "bbox": [
                994.9977600000001,
                982.999232,
                170.001408,
                155.000832
            ],
            "area": 26350.359681171456
        },
        {
            "id": 1114,
            "image_id": 487,
            "category_id": 4,
            "bbox": [
                976.998912,
                920.0,
                157.00070399999998,
                157.999104
            ],
            "area": 24805.970559369212
        },
        {
            "id": 1115,
            "image_id": 488,
            "category_id": 4,
            "bbox": [
                869.0012160000001,
                927.0019840000001,
                215.998464,
                211.99872
            ],
            "area": 45791.39788996608
        },
        {
            "id": 1116,
            "image_id": 489,
            "category_id": 4,
            "bbox": [
                967.9987840000001,
                985.99968,
                201.00096000000002,
                184.000512
            ],
            "area": 36984.27955249152
        },
        {
            "id": 1117,
            "image_id": 490,
            "category_id": 4,
            "bbox": [
                1034.9996800000001,
                949.9991679999998,
                188.000256,
                184.000512
            ],
            "area": 34592.14336013107
        },
        {
            "id": 1118,
            "image_id": 491,
            "category_id": 4,
            "bbox": [
                1021.999104,
                993.0005760000001,
                147.001344,
                124.00128
            ],
            "area": 18228.35481772032
        },
        {
            "id": 1119,
            "image_id": 491,
            "category_id": 4,
            "bbox": [
                1053.998592,
                1089.0005760000001,
                170.001408,
                161.000448
            ],
            "area": 27370.302848630785
        },
        {
            "id": 1120,
            "image_id": 492,
            "category_id": 7,
            "bbox": [
                1012.9994240000001,
                986.998976,
                124.99967999999998,
                122.001408
            ],
            "area": 15250.136959549438
        },
        {
            "id": 1121,
            "image_id": 493,
            "category_id": 4,
            "bbox": [
                1018.9998720000001,
                948.000512,
                199.99948799999999,
                188.000256
            ],
            "area": 37599.95494386893
        },
        {
            "id": 1122,
            "image_id": 494,
            "category_id": 4,
            "bbox": [
                999.00128,
                961.000064,
                192.0,
                190.998528
            ],
            "area": 36671.717376
        },
        {
            "id": 1123,
            "image_id": 495,
            "category_id": 7,
            "bbox": [
                1016.0014719999999,
                982.0012800000001,
                159.998976,
                144.0
            ],
            "area": 23039.852544
        },
        {
            "id": 1124,
            "image_id": 496,
            "category_id": 4,
            "bbox": [
                992.99968,
                945.001024,
                180.000768,
                182.00064
            ],
            "area": 32760.25497649152
        },
        {
            "id": 1125,
            "image_id": 497,
            "category_id": 4,
            "bbox": [
                837.9980159999998,
                966.0008320000001,
                174.001152,
                151.999488
            ],
            "area": 26448.086015410176
        },
        {
            "id": 1126,
            "image_id": 498,
            "category_id": 7,
            "bbox": [
                1051.0003199999999,
                1033.99904,
                111.000576,
                107.999232
            ],
            "area": 11987.976959557633
        },
        {
            "id": 1127,
            "image_id": 499,
            "category_id": 7,
            "bbox": [
                1006.99968,
                967.9990399999999,
                94.998528,
                101.999616
            ],
            "area": 9689.813376565247
        },
        {
            "id": 1128,
            "image_id": 500,
            "category_id": 4,
            "bbox": [
                1078.000512,
                1006.99904,
                119.998464,
                113.00044799999999
            ],
            "area": 13559.880191311871
        },
        {
            "id": 1129,
            "image_id": 501,
            "category_id": 4,
            "bbox": [
                1044.9989120000002,
                991.0001279999998,
                120.99993599999999,
                117.998592
            ],
            "area": 14277.82208009011
        },
        {
            "id": 1130,
            "image_id": 502,
            "category_id": 4,
            "bbox": [
                1038.000384,
                974.0001280000001,
                159.00057600000002,
                147.001344
            ],
            "area": 23373.298368774147
        },
        {
            "id": 1131,
            "image_id": 503,
            "category_id": 4,
            "bbox": [
                998.9998080000003,
                941.0016640000001,
                132.999168,
                138.998784
            ],
            "area": 18486.722625011713
        },
        {
            "id": 1132,
            "image_id": 504,
            "category_id": 4,
            "bbox": [
                992.9994240000001,
                968.00064,
                130.99929600000002,
                128.999424
            ],
            "area": 16898.833728405505
        },
        {
            "id": 1133,
            "image_id": 505,
            "category_id": 4,
            "bbox": [
                998.0007039999999,
                967.9987840000001,
                159.998976,
                136.000512
            ],
            "area": 21759.94265547571
        },
        {
            "id": 1134,
            "image_id": 506,
            "category_id": 4,
            "bbox": [
                966.0003200000002,
                983.9988480000002,
                170.999808,
                153.99936
            ],
            "area": 26333.860992122878
        },
        {
            "id": 1135,
            "image_id": 507,
            "category_id": 4,
            "bbox": [
                1037.000192,
                1042.998912,
                132.999168,
                124.00128
            ],
            "area": 16492.067070935038
        },
        {
            "id": 1136,
            "image_id": 508,
            "category_id": 7,
            "bbox": [
                1024.998976,
                948.9987839999999,
                138.000384,
                124.99967999999998
            ],
            "area": 17250.003839877118
        },
        {
            "id": 1137,
            "image_id": 509,
            "category_id": 4,
            "bbox": [
                993.001984,
                971.9986559999999,
                134.99903999999995,
                147.001344
            ],
            "area": 19845.04031870975
        },
        {
            "id": 1138,
            "image_id": 510,
            "category_id": 7,
            "bbox": [
                1117.9981440000001,
                935.00032,
                130.000896,
                145.001472
            ],
            "area": 18850.321281318913
        },
        {
            "id": 1139,
            "image_id": 511,
            "category_id": 9,
            "bbox": [
                1037.9989119999998,
                990.0018560000001,
                109.99910399999999,
                109.99910399999999
            ],
            "area": 12099.802880802814
        },
        {
            "id": 1140,
            "image_id": 512,
            "category_id": 9,
            "bbox": [
                982.998848,
                986.00192,
                174.001152,
                165.998592
            ],
            "area": 28883.946238377983
        },
        {
            "id": 1141,
            "image_id": 513,
            "category_id": 9,
            "bbox": [
                996.0008959999999,
                910.0015360000002,
                161.000448,
                142.998528
            ],
            "area": 23022.827071340544
        },
        {
            "id": 1142,
            "image_id": 514,
            "category_id": 7,
            "bbox": [
                1019.0005759999999,
                965.9997440000002,
                101.001216,
                99.00134399999999
            ],
            "area": 9999.256129634303
        },
        {
            "id": 1143,
            "image_id": 515,
            "category_id": 9,
            "bbox": [
                997.9995519999999,
                1415.9982720000003,
                155.99923200000003,
                138.000384
            ],
            "area": 21527.95391970509
        },
        {
            "id": 1144,
            "image_id": 515,
            "category_id": 9,
            "bbox": [
                1017.998272,
                999.998784,
                149.001216,
                151.999488
            ],
            "area": 22648.10854337741
        },
        {
            "id": 1145,
            "image_id": 515,
            "category_id": 9,
            "bbox": [
                560.001472,
                148.00108799999998,
                140.99865599999998,
                144.0
            ],
            "area": 20303.806463999998
        },
        {
            "id": 1146,
            "image_id": 516,
            "category_id": 9,
            "bbox": [
                1077.0009599999998,
                967.000896,
                134.00064,
                132.000768
            ],
            "area": 17688.18739249152
        },
        {
            "id": 1147,
            "image_id": 517,
            "category_id": 3,
            "bbox": [
                871.9987840000001,
                887.999104,
                228.000768,
                203.999232
            ],
            "area": 46511.98156741018
        },
        {
            "id": 1148,
            "image_id": 518,
            "category_id": 9,
            "bbox": [
                1105.998784,
                529.000704,
                124.99967999999998,
                122.001408
            ],
            "area": 15250.136959549438
        },
        {
            "id": 1149,
            "image_id": 518,
            "category_id": 7,
            "bbox": [
                956.999104,
                936.9991679999999,
                138.998784,
                124.99967999999998
            ],
            "area": 17374.80352038912
        },
        {
            "id": 1150,
            "image_id": 519,
            "category_id": 9,
            "bbox": [
                1006.9994880000002,
                1063.999296,
                197.001216,
                168.001536
            ],
            "area": 33096.506881867776
        },
        {
            "id": 1151,
            "image_id": 520,
            "category_id": 7,
            "bbox": [
                962.999808,
                989.0009599999998,
                124.00128,
                117.998592
            ],
            "area": 14631.97644619776
        },
        {
            "id": 1152,
            "image_id": 521,
            "category_id": 9,
            "bbox": [
                1065.99936,
                949.0002559999999,
                122.001408,
                128.001024
            ],
            "area": 15616.305153441792
        },
        {
            "id": 1153,
            "image_id": 522,
            "category_id": 9,
            "bbox": [
                902.0009600000001,
                1093.0006400000002,
                145.99987199999998,
                145.001472
            ],
            "area": 21170.19635181158
        },
        {
            "id": 1154,
            "image_id": 522,
            "category_id": 9,
            "bbox": [
                854.00096,
                915.00128,
                161.998848,
                161.998848
            ],
            "area": 26243.626753327106
        },
        {
            "id": 1155,
            "image_id": 522,
            "category_id": 9,
            "bbox": [
                1338.0007039999998,
                821.9995519999999,
                180.000768,
                178.99929600000002
            ],
            "area": 32220.01075145933
        },
        {
            "id": 1156,
            "image_id": 523,
            "category_id": 9,
            "bbox": [
                845.001792,
                925.0008320000002,
                134.99903999999998,
                124.00128
            ],
            "area": 16740.053758771195
        },
        {
            "id": 1157,
            "image_id": 523,
            "category_id": 9,
            "bbox": [
                732.9982080000001,
                950.000768,
                151.001088,
                134.99903999999998
            ],
            "area": 20385.001918955517
        },
        {
            "id": 1158,
            "image_id": 524,
            "category_id": 3,
            "bbox": [
                949.9992319999999,
                546.0007680000001,
                230.00064000000003,
                218.99980800000003
            ],
            "area": 50370.095999877136
        },
        {
            "id": 1159,
            "image_id": 525,
            "category_id": 9,
            "bbox": [
                683.9997440000001,
                1459.9991680000003,
                140.000256,
                144.0
            ],
            "area": 20160.036864
        },
        {
            "id": 1160,
            "image_id": 526,
            "category_id": 9,
            "bbox": [
                559.998528,
                1185.0001920000002,
                165.000192,
                149.001216
            ],
            "area": 24585.22924823347
        },
        {
            "id": 1161,
            "image_id": 526,
            "category_id": 9,
            "bbox": [
                1368.0005760000001,
                1195.001088,
                157.999104,
                136.998912
            ],
            "area": 21645.705344974846
        },
        {
            "id": 1162,
            "image_id": 526,
            "category_id": 9,
            "bbox": [
                1377.9984000000002,
                395.0000640000001,
                165.000192,
                153.99936
            ],
            "area": 25409.92396787712
        },
        {
            "id": 1163,
            "image_id": 527,
            "category_id": 9,
            "bbox": [
                783.0008319999998,
                415.99968000000007,
                180.999168,
                159.998976
            ],
            "area": 28959.681536851967
        },
        {
            "id": 1164,
            "image_id": 527,
            "category_id": 9,
            "bbox": [
                1080.0002560000003,
                1352.9996160000003,
                149.999616,
                145.001472
            ],
            "area": 21750.165119434754
        },
        {
            "id": 1165,
            "image_id": 528,
            "category_id": 9,
            "bbox": [
                892.00128,
                948.000384,
                167.000064,
                155.999232
            ],
            "area": 26051.88172795085
        },
        {
            "id": 1166,
            "image_id": 528,
            "category_id": 9,
            "bbox": [
                792.0,
                979.999872,
                184.998912,
                153.99936
            ],
            "area": 28489.714048696318
        },
        {
            "id": 1167,
            "image_id": 528,
            "category_id": 9,
            "bbox": [
                1222.998528,
                1392.001152,
                157.00070399999998,
                145.99987199999998
            ],
            "area": 22922.082687909882
        },
        {
            "id": 1168,
            "image_id": 529,
            "category_id": 9,
            "bbox": [
                578.9999359999999,
                305.9984,
                165.000192,
                159.000576
            ],
            "area": 26235.12556811059
        },
        {
            "id": 1169,
            "image_id": 529,
            "category_id": 9,
            "bbox": [
                781.9992319999999,
                627.0008960000001,
                170.999808,
                157.999104
            ],
            "area": 27017.81644817203
        },
        {
            "id": 1170,
            "image_id": 529,
            "category_id": 9,
            "bbox": [
                1168.9990400000004,
                764.9997440000001,
                170.001408,
                161.000448
            ],
            "area": 27370.302848630785
        },
        {
            "id": 1171,
            "image_id": 529,
            "category_id": 3,
            "bbox": [
                634.0010239999999,
                820.0008320000001,
                178.000896,
                176.999424
            ],
            "area": 31506.056063483906
        },
        {
            "id": 1172,
            "image_id": 529,
            "category_id": 3,
            "bbox": [
                1443.0014720000001,
                892.999232,
                165.998592,
                174.999552
            ],
            "area": 29049.679232630784
        },
        {
            "id": 1173,
            "image_id": 530,
            "category_id": 9,
            "bbox": [
                1020.000768,
                917.9994879999999,
                176.999424,
                163.00032000000002
            ],
            "area": 28850.962751815685
        },
        {
            "id": 1174,
            "image_id": 531,
            "category_id": 9,
            "bbox": [
                753.00096,
                1106.9994880000002,
                130.99929600000002,
                126.99955200000001
            ],
            "area": 16636.851904315394
        },
        {
            "id": 1175,
            "image_id": 531,
            "category_id": 7,
            "bbox": [
                1028.001792,
                1081.0011520000005,
                132.999168,
                117.998592
            ],
            "area": 15693.714561171457
        },
        {
            "id": 1176,
            "image_id": 532,
            "category_id": 9,
            "bbox": [
                881.99872,
                1000.001024,
                124.99967999999998,
                136.000512
            ],
            "area": 17000.020479836156
        },
        {
            "id": 1177,
            "image_id": 532,
            "category_id": 9,
            "bbox": [
                1152.0014079999999,
                930.9992959999998,
                147.999744,
                138.00038400000003
            ],
            "area": 20424.0215039017
        },
        {
            "id": 1178,
            "image_id": 533,
            "category_id": 9,
            "bbox": [
                950.99904,
                1195.0011519999998,
                134.00064,
                128.999424
            ],
            "area": 17286.00537563136
        },
        {
            "id": 1179,
            "image_id": 533,
            "category_id": 9,
            "bbox": [
                1062.9980159999998,
                1208.00032,
                126.00115199999999,
                134.99903999999998
            ],
            "area": 17010.034558894076
        },
        {
            "id": 1180,
            "image_id": 534,
            "category_id": 9,
            "bbox": [
                991.9979519999999,
                956.9998079999998,
                124.00128,
                149.001216
            ],
            "area": 18476.34150555648
        },
        {
            "id": 1181,
            "image_id": 534,
            "category_id": 9,
            "bbox": [
                1095.000576,
                1012.999296,
                132.999168,
                134.99903999999998
            ],
            "area": 17954.760000798717
        },
        {
            "id": 1182,
            "image_id": 534,
            "category_id": 7,
            "bbox": [
                631.9994880000002,
                661.001856,
                138.998784,
                136.998912
            ],
            "area": 19042.682177323008
        },
        {
            "id": 1183,
            "image_id": 535,
            "category_id": 9,
            "bbox": [
                884.9991680000002,
                1442.9994239999999,
                172.00128,
                147.999744
            ],
            "area": 25456.14540767232
        },
        {
            "id": 1184,
            "image_id": 535,
            "category_id": 9,
            "bbox": [
                867.001856,
                1014.9991679999999,
                159.998976,
                153.00096000000002
            ],
            "area": 24479.996927016964
        },
        {
            "id": 1185,
            "image_id": 535,
            "category_id": 9,
            "bbox": [
                1256.999936,
                685.00032,
                157.999104,
                126.00115199999999
            ],
            "area": 19908.069118967804
        },
        {
            "id": 1186,
            "image_id": 536,
            "category_id": 3,
            "bbox": [
                1223.999872,
                1072.9988480000002,
                180.999168,
                168.999936
            ],
            "area": 30588.847808053248
        },
        {
            "id": 1187,
            "image_id": 537,
            "category_id": 9,
            "bbox": [
                895.998656,
                957.000704,
                138.000384,
                136.998912
            ],
            "area": 18905.902463582206
        },
        {
            "id": 1188,
            "image_id": 537,
            "category_id": 9,
            "bbox": [
                886.9992319999999,
                373.99961599999983,
                163.99872,
                149.999616
            ],
            "area": 24599.74502449152
        },
        {
            "id": 1189,
            "image_id": 537,
            "category_id": 7,
            "bbox": [
                761.999552,
                1281.999872,
                94.000128,
                99.99974399999999
            ],
            "area": 9399.988735967232
        },
        {
            "id": 1190,
            "image_id": 538,
            "category_id": 3,
            "bbox": [
                922.999488,
                798.9994239999999,
                195.999744,
                170.999808
            ],
            "area": 33515.91859204915
        },
        {
            "id": 1191,
            "image_id": 539,
            "category_id": 3,
            "bbox": [
                862.000128,
                1083.0007679999997,
                215.998464,
                207.99897600000003
            ],
            "area": 44927.45932957287
        },
        {
            "id": 1192,
            "image_id": 540,
            "category_id": 7,
            "bbox": [
                849.000128,
                822.99776,
                113.00044799999999,
                97.001472
            ],
            "area": 10961.209792659456
        },
        {
            "id": 1193,
            "image_id": 540,
            "category_id": 7,
            "bbox": [
                903.9996800000001,
                743.001344,
                94.000128,
                92.99865600000001
            ],
            "area": 8741.885567827969
        },
        {
            "id": 1194,
            "image_id": 540,
            "category_id": 7,
            "bbox": [
                869.9987840000001,
                908.001536,
                97.999872,
                88.998912
            ],
            "area": 8721.881984139263
        },
        {
            "id": 1195,
            "image_id": 541,
            "category_id": 7,
            "bbox": [
                975.002112,
                1172.9995519999998,
                117.998592,
                119.00006400000001
            ],
            "area": 14041.83999990989
        },
        {
            "id": 1196,
            "image_id": 542,
            "category_id": 4,
            "bbox": [
                966.9989119999999,
                1007.000384,
                145.001472,
                136.998912
            ],
            "area": 19865.04390239846
        },
        {
            "id": 1197,
            "image_id": 543,
            "category_id": 9,
            "bbox": [
                895.998592,
                554.0012800000001,
                142.00012800000002,
                126.99955200000001
            ],
            "area": 18033.952639942658
        },
        {
            "id": 1198,
            "image_id": 543,
            "category_id": 3,
            "bbox": [
                1072.001152,
                1164.9990400000002,
                168.999936,
                151.001088
            ],
            "area": 25519.17420793037
        },
        {
            "id": 1199,
            "image_id": 544,
            "category_id": 7,
            "bbox": [
                894.0010240000001,
                1039.9998720000003,
                109.99910399999999,
                88.000512
            ],
            "area": 9679.977471541248
        },
        {
            "id": 1200,
            "image_id": 544,
            "category_id": 7,
            "bbox": [
                1055.998336,
                971.999616,
                126.00115199999999,
                111.000576
            ],
            "area": 13986.20044866355
        },
        {
            "id": 1201,
            "image_id": 545,
            "category_id": 4,
            "bbox": [
                1005.0014080000001,
                939.00032,
                165.000192,
                142.998528
            ],
            "area": 23594.784575717375
        },
        {
            "id": 1202,
            "image_id": 545,
            "category_id": 7,
            "bbox": [
                1188.998848,
                1112.0,
                119.00006400000001,
                115.00032000000002
            ],
            "area": 13685.045440020484
        },
        {
            "id": 1203,
            "image_id": 545,
            "category_id": 7,
            "bbox": [
                782.99872,
                1019.0013440000002,
                130.000896,
                119.00006400000001
            ],
            "area": 15470.114944057346
        },
        {
            "id": 1204,
            "image_id": 546,
            "category_id": 9,
            "bbox": [
                1090.999296,
                963.001472,
                147.001344,
                119.998464
            ],
            "area": 17639.935485935614
        },
        {
            "id": 1205,
            "image_id": 547,
            "category_id": 9,
            "bbox": [
                1088.0007679999999,
                1001.0010240000001,
                130.99929600000002,
                136.998912
            ],
            "area": 17946.761024765954
        },
        {
            "id": 1206,
            "image_id": 548,
            "category_id": 7,
            "bbox": [
                1005.0001279999999,
                933.9985279999997,
                140.00025599999998,
                134.00064
            ],
            "area": 18760.123904163836
        },
        {
            "id": 1207,
            "image_id": 549,
            "category_id": 7,
            "bbox": [
                1232.00128,
                693.0002559999998,
                94.998528,
                96.0
            ],
            "area": 9119.858688
        },
        {
            "id": 1208,
            "image_id": 549,
            "category_id": 7,
            "bbox": [
                817.9985920000001,
                1242.9988480000002,
                111.000576,
                107.999232
            ],
            "area": 11987.976959557633
        },
        {
            "id": 1209,
            "image_id": 549,
            "category_id": 7,
            "bbox": [
                1251.0015999999998,
                1361.000512,
                90.998784,
                94.998528
            ],
            "area": 8644.750529789952
        },
        {
            "id": 1210,
            "image_id": 549,
            "category_id": 7,
            "bbox": [
                1275.0016,
                520.9989760000001,
                130.99929600000002,
                117.000192
            ],
            "area": 15326.942783864833
        },
        {
            "id": 1211,
            "image_id": 549,
            "category_id": 7,
            "bbox": [
                970.001152,
                325.0007680000001,
                117.998592,
                101.999616
            ],
            "area": 12035.811072540673
        },
        {
            "id": 1212,
            "image_id": 550,
            "category_id": 7,
            "bbox": [
                966.0005119999997,
                980.9999359999999,
                151.999488,
                140.998656
            ],
            "area": 21431.72352068813
        },
        {
            "id": 1213,
            "image_id": 551,
            "category_id": 7,
            "bbox": [
                1007.999872,
                947.9984639999998,
                136.000512,
                128.001024
            ],
            "area": 17408.204800524287
        },
        {
            "id": 1214,
            "image_id": 552,
            "category_id": 7,
            "bbox": [
                1011.0,
                919.001024,
                167.000064,
                147.999744
            ],
            "area": 24715.966719983615
        },
        {
            "id": 1215,
            "image_id": 553,
            "category_id": 7,
            "bbox": [
                1018.000768,
                1012.9980160000001,
                161.000448,
                172.00128
            ],
            "area": 27692.283136573442
        },
        {
            "id": 1216,
            "image_id": 554,
            "category_id": 7,
            "bbox": [
                1000.9996800000001,
                876.9982719999999,
                167.000064,
                147.001344
            ],
            "area": 24549.233856086015
        },
        {
            "id": 1217,
            "image_id": 555,
            "category_id": 7,
            "bbox": [
                1011.999616,
                984.000192,
                155.999232,
                151.999488
            ],
            "area": 23711.80339239322
        },
        {
            "id": 1218,
            "image_id": 556,
            "category_id": 7,
            "bbox": [
                1051.000384,
                1020.9991679999998,
                188.998656,
                172.99967999999998
            ],
            "area": 32696.70700843008
        },
        {
            "id": 1219,
            "image_id": 557,
            "category_id": 7,
            "bbox": [
                1046.9999359999997,
                923.0003840000002,
                153.00096000000002,
                140.000256
            ],
            "area": 21420.173568245766
        },
        {
            "id": 1220,
            "image_id": 558,
            "category_id": 7,
            "bbox": [
                964.0,
                955.9991039999999,
                159.000576,
                145.001472
            ],
            "area": 23055.317568847873
        },
        {
            "id": 1221,
            "image_id": 559,
            "category_id": 7,
            "bbox": [
                1046.000256,
                998.0001919999999,
                136.99891199999996,
                119.998464
            ],
            "area": 16439.659009671162
        },
        {
            "id": 1222,
            "image_id": 560,
            "category_id": 7,
            "bbox": [
                975.0011519999999,
                1032.998528,
                159.998976,
                145.001472
            ],
            "area": 23200.08703849267
        },
        {
            "id": 1223,
            "image_id": 561,
            "category_id": 7,
            "bbox": [
                1025.000448,
                983.999872,
                149.999616,
                140.998656
            ],
            "area": 21149.744256516096
        },
        {
            "id": 1224,
            "image_id": 562,
            "category_id": 3,
            "bbox": [
                915.9991040000001,
                929.999232,
                186.000384,
                182.99903999999998
            ],
            "area": 34037.89171163135
        },
        {
            "id": 1225,
            "image_id": 563,
            "category_id": 10,
            "bbox": [
                853.0001920000002,
                830.001152,
                483.99974399999996,
                464.999424
            ],
            "area": 225059.60217614743
        },
        {
            "id": 1226,
            "image_id": 564,
            "category_id": 10,
            "bbox": [
                825.9999359999999,
                948.0010879999999,
                447.99897599999997,
                432.0
            ],
            "area": 193535.55763199998
        },
        {
            "id": 1227,
            "image_id": 565,
            "category_id": 10,
            "bbox": [
                1377.000256,
                516.0001920000001,
                416.00102400000003,
                380.998656
            ],
            "area": 158495.83103862376
        },
        {
            "id": 1228,
            "image_id": 565,
            "category_id": 10,
            "bbox": [
                586.001728,
                1349.00064,
                474.998784,
                405.998592
            ],
            "area": 192848.83750571212
        },
        {
            "id": 1229,
            "image_id": 566,
            "category_id": 10,
            "bbox": [
                828.9995520000001,
                704.9996799999999,
                499.99871999999993,
                408.99993600000005
            ],
            "area": 204499.4444800819
        },
        {
            "id": 1230,
            "image_id": 567,
            "category_id": 10,
            "bbox": [
                949.999936,
                585.000832,
                468.000768,
                458.00140799999997
            ],
            "area": 214345.01068908133
        },
        {
            "id": 1231,
            "image_id": 568,
            "category_id": 10,
            "bbox": [
                852.9996160000001,
                845.00128,
                449.000448,
                460.99968
            ],
            "area": 206989.06284785664
        },
        {
            "id": 1232,
            "image_id": 569,
            "category_id": 10,
            "bbox": [
                887.9984640000002,
                1122.0011519999996,
                552.001536,
                441.99936
            ],
            "area": 243984.32563101698
        },
        {
            "id": 1233,
            "image_id": 570,
            "category_id": 10,
            "bbox": [
                989.9998079999998,
                1418.0007679999999,
                518.99904,
                399.99897599999997
            ],
            "area": 207599.08454498305
        },
        {
            "id": 1234,
            "image_id": 571,
            "category_id": 10,
            "bbox": [
                921.0002559999999,
                971.0001920000001,
                483.99974399999996,
                455.00006399999995
            ],
            "area": 220219.91449598357
        },
        {
            "id": 1235,
            "image_id": 572,
            "category_id": 7,
            "bbox": [
                1035.9982719999998,
                1035.999872,
                109.000704,
                109.000704
            ],
            "area": 11881.153472495616
        },
        {
            "id": 1236,
            "image_id": 573,
            "category_id": 7,
            "bbox": [
                991.9998079999999,
                1021.0003839999999,
                147.001344,
                130.000896
            ],
            "area": 19110.306433204223
        },
        {
            "id": 1237,
            "image_id": 574,
            "category_id": 7,
            "bbox": [
                1036.001088,
                1066.999104,
                178.99929600000002,
                151.001088
            ],
            "area": 27029.08844723405
        },
        {
            "id": 1238,
            "image_id": 575,
            "category_id": 7,
            "bbox": [
                920.0006400000001,
                974.9981440000003,
                113.00044799999999,
                103.00108800000001
            ],
            "area": 11639.169088487424
        },
        {
            "id": 1239,
            "image_id": 575,
            "category_id": 7,
            "bbox": [
                1015.0007040000002,
                1109.9987200000003,
                134.99903999999998,
                122.001408
            ],
            "area": 16470.072958648318
        },
        {
            "id": 1240,
            "image_id": 576,
            "category_id": 3,
            "bbox": [
                884.0016,
                883.00096,
                266.99980800000003,
                278.00064000000003
            ],
            "area": 74226.11750387713
        },
        {
            "id": 1241,
            "image_id": 577,
            "category_id": 3,
            "bbox": [
                971.0008319999998,
                986.9993599999998,
                213.00019199999997,
                190.998528
            ],
            "area": 40682.723135717366
        },
        {
            "id": 1242,
            "image_id": 578,
            "category_id": 7,
            "bbox": [
                1029.9997439999997,
                1005.999296,
                157.999104,
                136.998912
            ],
            "area": 21645.705344974846
        },
        {
            "id": 1243,
            "image_id": 579,
            "category_id": 7,
            "bbox": [
                1175.9989759999999,
                1031.0018559999999,
                97.999872,
                94.998528
            ],
            "area": 9309.843584188415
        },
        {
            "id": 1244,
            "image_id": 579,
            "category_id": 7,
            "bbox": [
                789.0007039999999,
                1392.000256,
                94.000128,
                88.998912
            ],
            "area": 8365.909119860737
        },
        {
            "id": 1245,
            "image_id": 579,
            "category_id": 7,
            "bbox": [
                819.0003200000001,
                1019.9994880000002,
                109.000704,
                109.99910399999999
            ],
            "area": 11989.979775369215
        },
        {
            "id": 1246,
            "image_id": 580,
            "category_id": 7,
            "bbox": [
                1042.999296,
                1017.9994879999999,
                107.999232,
                103.00108800000002
            ],
            "area": 11124.03839916442
        },
        {
            "id": 1247,
            "image_id": 581,
            "category_id": 3,
            "bbox": [
                1093.9999360000002,
                886.999424,
                168.001536,
                161.000448
            ],
            "area": 27048.322560688128
        },
        {
            "id": 1248,
            "image_id": 581,
            "category_id": 3,
            "bbox": [
                878.0014719999999,
                1242.9981439999997,
                161.998848,
                149.001216
            ],
            "area": 24138.02534259917
        },
        {
            "id": 1249,
            "image_id": 582,
            "category_id": 3,
            "bbox": [
                940.001536,
                960.0015999999999,
                151.999488,
                145.99987199999998
            ],
            "area": 22191.905792065536
        },
        {
            "id": 1250,
            "image_id": 583,
            "category_id": 3,
            "bbox": [
                932.001024,
                990.999488,
                155.000832,
                151.001088
            ],
            "area": 23405.29427290522
        },
        {
            "id": 1251,
            "image_id": 584,
            "category_id": 7,
            "bbox": [
                1045.9991679999998,
                968.0005120000001,
                128.001024,
                130.99929600000002
            ],
            "area": 16768.044031279107
        },
        {
            "id": 1252,
            "image_id": 585,
            "category_id": 3,
            "bbox": [
                932.0007680000001,
                900.0003839999999,
                180.999168,
                145.001472
            ],
            "area": 26245.145790775296
        },
        {
            "id": 1253,
            "image_id": 586,
            "category_id": 7,
            "bbox": [
                982.0014719999999,
                950.0015359999998,
                130.99929600000002,
                117.998592
            ],
            "area": 15457.732480991233
        },
        {
            "id": 1254,
            "image_id": 587,
            "category_id": 3,
            "bbox": [
                949.9983359999999,
                923.9989120000001,
                153.00096000000002,
                147.999744
            ],
            "area": 22644.102911754242
        },
        {
            "id": 1255,
            "image_id": 588,
            "category_id": 7,
            "bbox": [
                1044.0007679999999,
                1077.9990400000002,
                94.998528,
                99.00134399999999
            ],
            "area": 9404.98195002163
        },
        {
            "id": 1256,
            "image_id": 588,
            "category_id": 7,
            "bbox": [
                1216.000512,
                1158.0016,
                101.999616,
                94.998528
            ],
            "area": 9689.813376565247
        },
        {
            "id": 1257,
            "image_id": 589,
            "category_id": 7,
            "bbox": [
                593.0014719999999,
                586.9994880000002,
                111.998976,
                84.999168
            ],
            "area": 9519.819776851968
        },
        {
            "id": 1258,
            "image_id": 589,
            "category_id": 5,
            "bbox": [
                575.0010880000001,
                654.998208,
                157.00070399999998,
                124.00128
            ],
            "area": 19468.288256901116
        },
        {
            "id": 1259,
            "image_id": 589,
            "category_id": 9,
            "bbox": [
                1101.9996159999998,
                897.0011519999998,
                115.00032000000002,
                115.00032000000002
            ],
            "area": 13225.073600102403
        },
        {
            "id": 1260,
            "image_id": 590,
            "category_id": 5,
            "bbox": [
                999.998976,
                889.0006399999999,
                145.001472,
                126.99955200000001
            ],
            "area": 18415.121983340545
        },
        {
            "id": 1261,
            "image_id": 591,
            "category_id": 5,
            "bbox": [
                739.9987199999999,
                941.0009599999998,
                151.001088,
                144.0
            ],
            "area": 21744.156672
        },
        {
            "id": 1262,
            "image_id": 592,
            "category_id": 5,
            "bbox": [
                982.0016,
                1128.0008320000002,
                157.999104,
                136.000512
            ],
            "area": 21487.959039541245
        },
        {
            "id": 1263,
            "image_id": 593,
            "category_id": 5,
            "bbox": [
                930.0014719999999,
                988.0003840000002,
                165.998592,
                159.000576
            ],
            "area": 26393.871743188993
        },
        {
            "id": 1264,
            "image_id": 594,
            "category_id": 5,
            "bbox": [
                951.9989760000001,
                912.00064,
                165.000192,
                142.00012800000002
            ],
            "area": 23430.04838402458
        },
        {
            "id": 1265,
            "image_id": 595,
            "category_id": 5,
            "bbox": [
                961.998336,
                924.0020480000002,
                149.001216,
                140.998656
            ],
            "area": 21008.971198365696
        },
        {
            "id": 1266,
            "image_id": 596,
            "category_id": 5,
            "bbox": [
                998.9993599999999,
                1034.00064,
                182.00064,
                165.998592
            ],
            "area": 30211.84998309888
        },
        {
            "id": 1267,
            "image_id": 597,
            "category_id": 5,
            "bbox": [
                1107.000704,
                1072.998656,
                149.999616,
                142.00012800000002
            ],
            "area": 21299.964671950853
        },
        {
            "id": 1268,
            "image_id": 597,
            "category_id": 7,
            "bbox": [
                1091.000192,
                1358.998784,
                130.99929600000002,
                117.000192
            ],
            "area": 15326.942783864833
        },
        {
            "id": 1269,
            "image_id": 598,
            "category_id": 5,
            "bbox": [
                920.9994239999999,
                1284.0011519999998,
                144.0,
                136.998912
            ],
            "area": 19727.843328
        },
        {
            "id": 1270,
            "image_id": 598,
            "category_id": 5,
            "bbox": [
                1351.999488,
                1446.0015359999998,
                138.000384,
                130.99929600000002
            ],
            "area": 18077.953151729667
        },
        {
            "id": 1271,
            "image_id": 599,
            "category_id": 5,
            "bbox": [
                1024.998912,
                1293.9996800000001,
                161.000448,
                151.999488
            ],
            "area": 24471.98566377063
        },
        {
            "id": 1272,
            "image_id": 599,
            "category_id": 5,
            "bbox": [
                1484.0017919999998,
                1466.0009599999998,
                113.99884800000001,
                109.99910399999999
            ],
            "area": 12539.771137032192
        },
        {
            "id": 1273,
            "image_id": 600,
            "category_id": 5,
            "bbox": [
                986.001408,
                928.9985919999999,
                149.999616,
                142.00012800000002
            ],
            "area": 21299.964671950853
        },
        {
            "id": 1274,
            "image_id": 601,
            "category_id": 5,
            "bbox": [
                1021.999296,
                994.999488,
                153.00096,
                142.998528
            ],
            "area": 21878.912062586878
        },
        {
            "id": 1275,
            "image_id": 602,
            "category_id": 5,
            "bbox": [
                1041.001984,
                964.0003839999999,
                165.998592,
                151.001088
            ],
            "area": 25065.9679984681
        },
        {
            "id": 1276,
            "image_id": 603,
            "category_id": 5,
            "bbox": [
                990.9999999999998,
                956.9999999999999,
                161.998848,
                132.000768
            ],
            "area": 21383.972351115262
        },
        {
            "id": 1277,
            "image_id": 604,
            "category_id": 5,
            "bbox": [
                1071.9986559999998,
                974.0003199999998,
                153.00096000000002,
                145.99987199999998
            ],
            "area": 22338.12057587712
        },
        {
            "id": 1278,
            "image_id": 605,
            "category_id": 5,
            "bbox": [
                1151.000064,
                925.9986559999999,
                117.998592,
                120.99993599999999
            ],
            "area": 14277.82208009011
        },
        {
            "id": 1279,
            "image_id": 606,
            "category_id": 5,
            "bbox": [
                804.0003839999999,
                843.0008959999997,
                151.999488,
                145.99987199999998
            ],
            "area": 22191.905792065536
        },
        {
            "id": 1280,
            "image_id": 607,
            "category_id": 5,
            "bbox": [
                1299.00064,
                942.0010880000001,
                145.001472,
                134.00064
            ],
            "area": 19430.290048942083
        },
        {
            "id": 1281,
            "image_id": 608,
            "category_id": 5,
            "bbox": [
                777.9998079999999,
                872.0002559999997,
                99.99974399999999,
                109.000704
            ],
            "area": 10900.042495819775
        },
        {
            "id": 1282,
            "image_id": 609,
            "category_id": 5,
            "bbox": [
                1474.9989759999996,
                1215.9992320000001,
                122.001408,
                117.998592
            ],
            "area": 14395.994366017536
        },
        {
            "id": 1283,
            "image_id": 610,
            "category_id": 5,
            "bbox": [
                851.0007680000001,
                1223.0012799999995,
                117.998592,
                122.999808
            ],
            "area": 14513.804160270336
        },
        {
            "id": 1284,
            "image_id": 611,
            "category_id": 5,
            "bbox": [
                962.999744,
                918.9996159999998,
                103.001088,
                119.998464
            ],
            "area": 12359.972350328831
        },
        {
            "id": 1285,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                1131.0013439999998,
                747.9988479999998,
                99.99974399999999,
                97.999872
            ],
            "area": 9799.962112032767
        },
        {
            "id": 1286,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                1102.998528,
                892.998784,
                178.000896,
                149.999616
            ],
            "area": 26700.06604765594
        },
        {
            "id": 1287,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                916.0012800000001,
                1410.9994240000003,
                161.998848,
                142.00012800000002
            ],
            "area": 23003.85715185255
        },
        {
            "id": 1288,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                859.99872,
                1298.000512,
                126.00115199999999,
                124.00128
            ],
            "area": 15624.304129474558
        },
        {
            "id": 1289,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                466.9992959999999,
                1528.9980160000002,
                124.00128,
                105.00096
            ],
            "area": 13020.2534412288
        },
        {
            "id": 1290,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                446.0021759999999,
                1054.999168,
                117.998592,
                117.998592
            ],
            "area": 13923.667713982464
        },
        {
            "id": 1291,
            "image_id": 612,
            "category_id": 5,
            "bbox": [
                930.0019200000002,
                1002.999424,
                117.998592,
                119.00006400000001
            ],
            "area": 14041.83999990989
        },
        {
            "id": 1292,
            "image_id": 612,
            "category_id": 2,
            "bbox": [
                646.9985280000001,
                910.000768,
                151.001088,
                140.000256
            ],
            "area": 21140.19097627853
        },
        {
            "id": 1293,
            "image_id": 612,
            "category_id": 7,
            "bbox": [
                392.0010239999999,
                604.0003839999999,
                107.999232,
                96.0
            ],
            "area": 10367.926272
        },
        {
            "id": 1294,
            "image_id": 613,
            "category_id": 3,
            "bbox": [
                858.0012799999998,
                991.000128,
                172.99967999999998,
                161.000448
            ],
            "area": 27853.025983856638
        },
        {
            "id": 1295,
            "image_id": 613,
            "category_id": 5,
            "bbox": [
                950.9984000000002,
                481.00051200000007,
                105.00096,
                96.0
            ],
            "area": 10080.09216
        },
        {
            "id": 1296,
            "image_id": 613,
            "category_id": 7,
            "bbox": [
                1441.000832,
                503.99903999999987,
                105.00096,
                88.998912
            ],
            "area": 9344.971198955522
        },
        {
            "id": 1297,
            "image_id": 613,
            "category_id": 7,
            "bbox": [
                1404.000128,
                610.999872,
                107.000832,
                105.99936
            ],
            "area": 11342.01971146752
        },
        {
            "id": 1298,
            "image_id": 614,
            "category_id": 4,
            "bbox": [
                951.001088,
                1034.000128,
                136.000512,
                122.999808
            ],
            "area": 16728.036863901696
        },
        {
            "id": 1299,
            "image_id": 615,
            "category_id": 2,
            "bbox": [
                1010.0002560000001,
                972.999104,
                111.998976,
                109.99910399999999
            ],
            "area": 12319.787008917503
        },
        {
            "id": 1300,
            "image_id": 616,
            "category_id": 2,
            "bbox": [
                539.9991040000001,
                970.0002559999999,
                140.000256,
                132.99916799999997
            ],
            "area": 18619.917567787004
        },
        {
            "id": 1301,
            "image_id": 616,
            "category_id": 5,
            "bbox": [
                1510.001536,
                935.9993599999999,
                134.99903999999998,
                126.00115199999999
            ],
            "area": 17010.034558894076
        },
        {
            "id": 1302,
            "image_id": 617,
            "category_id": 7,
            "bbox": [
                1198.0007039999998,
                1451.99904,
                136.000512,
                138.000384
            ],
            "area": 18768.122880196606
        },
        {
            "id": 1303,
            "image_id": 617,
            "category_id": 7,
            "bbox": [
                1346.0004480000002,
                1346.0012159999999,
                136.000512,
                130.99929600000002
            ],
            "area": 17815.971327639552
        },
        {
            "id": 1304,
            "image_id": 617,
            "category_id": 2,
            "bbox": [
                990.9985920000003,
                856.99872,
                159.000576,
                138.000384
            ],
            "area": 21942.140544221184
        },
        {
            "id": 1305,
            "image_id": 618,
            "category_id": 7,
            "bbox": [
                1008.9998079999998,
                960.9998079999999,
                130.000896,
                126.00115199999999
            ],
            "area": 16380.262657032192
        },
        {
            "id": 1306,
            "image_id": 618,
            "category_id": 7,
            "bbox": [
                804.0006399999999,
                1001.0003199999999,
                144.0,
                149.999616
            ],
            "area": 21599.944704
        },
        {
            "id": 1307,
            "image_id": 619,
            "category_id": 5,
            "bbox": [
                1302.00128,
                1117.998016,
                101.999616,
                103.00108800000001
            ],
            "area": 10506.071423582209
        },
        {
            "id": 1308,
            "image_id": 619,
            "category_id": 5,
            "bbox": [
                1395.999872,
                274.9982079999999,
                117.00019200000001,
                111.000576
            ],
            "area": 12987.088704110593
        },
        {
            "id": 1309,
            "image_id": 619,
            "category_id": 2,
            "bbox": [
                1390.000256,
                400.00096,
                140.998656,
                132.000768
            ],
            "area": 18611.930878967807
        },
        {
            "id": 1310,
            "image_id": 619,
            "category_id": 7,
            "bbox": [
                747.999872,
                98.00032,
                126.99955200000001,
                115.99872
            ],
            "area": 14731.785472573441
        },
        {
            "id": 1311,
            "image_id": 619,
            "category_id": 7,
            "bbox": [
                647.9985919999999,
                76.00019199999997,
                120.99993599999999,
                109.99910399999999
            ],
            "area": 13309.884544057342
        },
        {
            "id": 1312,
            "image_id": 620,
            "category_id": 3,
            "bbox": [
                1012.001344,
                872.999872,
                163.99872,
                155.000832
            ],
            "area": 25419.93804693504
        },
        {
            "id": 1313,
            "image_id": 621,
            "category_id": 4,
            "bbox": [
                738.999808,
                990.0007679999999,
                132.000768,
                134.99903999999998
            ],
            "area": 17819.976959262716
        },
        {
            "id": 1314,
            "image_id": 621,
            "category_id": 7,
            "bbox": [
                928.999936,
                980.998272,
                126.99955200000001,
                130.000896
            ],
            "area": 16510.055551598594
        },
        {
            "id": 1315,
            "image_id": 621,
            "category_id": 2,
            "bbox": [
                1089.9988479999997,
                1139.000448,
                105.00096,
                111.998976
            ],
            "area": 11759.99999901696
        },
        {
            "id": 1316,
            "image_id": 622,
            "category_id": 2,
            "bbox": [
                991.000064,
                1014.0002559999999,
                113.00044799999999,
                113.00044799999999
            ],
            "area": 12769.101248200703
        },
        {
            "id": 1317,
            "image_id": 622,
            "category_id": 7,
            "bbox": [
                559.0000640000001,
                637.999744,
                107.999232,
                113.00044799999999
            ],
            "area": 12203.961599655935
        },
        {
            "id": 1318,
            "image_id": 622,
            "category_id": 7,
            "bbox": [
                1262.0011519999998,
                466.0,
                105.99936,
                119.00006400000001
            ],
            "area": 12613.93062395904
        },
        {
            "id": 1319,
            "image_id": 623,
            "category_id": 2,
            "bbox": [
                340.00064,
                981.999936,
                140.998656,
                142.998528
            ],
            "area": 20162.600257978367
        },
        {
            "id": 1320,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1273.000832,
                843.0011519999999,
                119.998464,
                119.00006400000001
            ],
            "area": 14279.824895901696
        },
        {
            "id": 1321,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1255.000448,
                690.0001919999999,
                142.998528,
                130.99929600000002
            ],
            "area": 18732.706497036288
        },
        {
            "id": 1322,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1520.000384,
                799.000896,
                142.998528,
                140.000256
            ],
            "area": 20019.83052762317
        },
        {
            "id": 1323,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1204.9990400000002,
                1272.001344,
                111.998976,
                99.99974399999999
            ],
            "area": 11199.868928262144
        },
        {
            "id": 1324,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1351.0004480000002,
                1335.000384,
                86.00064,
                92.99865600000001
            ],
            "area": 7997.943935139841
        },
        {
            "id": 1325,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1413.9979520000002,
                1406.0019840000002,
                103.00108800000001,
                90.998784
            ],
            "area": 9372.973758676993
        },
        {
            "id": 1326,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                1242.99968,
                1948.9994880000002,
                109.00070400000001,
                92.000256
            ],
            "area": 10028.092672180224
        },
        {
            "id": 1327,
            "image_id": 623,
            "category_id": 7,
            "bbox": [
                977.0013439999998,
                1765.0005120000005,
                107.99923199999999,
                97.999872
            ],
            "area": 10583.910912098303
        },
        {
            "id": 1328,
            "image_id": 624,
            "category_id": 5,
            "bbox": [
                1377.99904,
                1649.9998720000006,
                97.001472,
                107.999232
            ],
            "area": 10476.084478869505
        },
        {
            "id": 1329,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                1258.000576,
                1408.0015360000002,
                99.99974399999999,
                97.999872
            ],
            "area": 9799.962112032767
        },
        {
            "id": 1330,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                1316.999872,
                1277.000704,
                117.998592,
                109.000704
            ],
            "area": 12861.929599008768
        },
        {
            "id": 1331,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                880.000192,
                1212.998656,
                132.999168,
                138.000384
            ],
            "area": 18353.93625568051
        },
        {
            "id": 1332,
            "image_id": 624,
            "category_id": 2,
            "bbox": [
                1125.999808,
                1048.9999360000002,
                128.999424,
                132.99916800000003
            ],
            "area": 17156.816064479237
        },
        {
            "id": 1333,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                1168.0001920000002,
                629.0007039999999,
                109.000704,
                107.000832
            ],
            "area": 11663.166016585728
        },
        {
            "id": 1334,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                1164.000448,
                352.0000000000001,
                109.000704,
                113.00044799999999
            ],
            "area": 12317.12838431539
        },
        {
            "id": 1335,
            "image_id": 624,
            "category_id": 7,
            "bbox": [
                1359.000256,
                451.99974399999996,
                117.998592,
                117.000192
            ],
            "area": 13805.857919729664
        },
        {
            "id": 1336,
            "image_id": 625,
            "category_id": 7,
            "bbox": [
                882.9987199999999,
                1379.9989120000002,
                117.000192,
                109.99910399999999
            ],
            "area": 12869.916287827966
        },
        {
            "id": 1337,
            "image_id": 625,
            "category_id": 7,
            "bbox": [
                796.9980800000002,
                1215.000256,
                130.000896,
                130.000896
            ],
            "area": 16900.23296080282
        },
        {
            "id": 1338,
            "image_id": 625,
            "category_id": 7,
            "bbox": [
                597.000128,
                1310.0003199999999,
                147.999744,
                124.00128
            ],
            "area": 18352.15769567232
        },
        {
            "id": 1339,
            "image_id": 625,
            "category_id": 7,
            "bbox": [
                1138.000832,
                1145.000128,
                107.00083199999999,
                99.00134399999999
            ],
            "area": 10593.226177118206
        },
        {
            "id": 1340,
            "image_id": 625,
            "category_id": 2,
            "bbox": [
                1075.001792,
                938.0010880000002,
                136.998912,
                119.998464
            ],
            "area": 16439.659009671166
        },
        {
            "id": 1341,
            "image_id": 626,
            "category_id": 2,
            "bbox": [
                993.0000639999998,
                975.0007040000002,
                128.999424,
                107.999232
            ],
            "area": 13931.838720442369
        },
        {
            "id": 1342,
            "image_id": 627,
            "category_id": 5,
            "bbox": [
                966.000896,
                969.9991679999999,
                138.000384,
                128.001024
            ],
            "area": 17664.190464393218
        },
        {
            "id": 1343,
            "image_id": 628,
            "category_id": 5,
            "bbox": [
                1048.998912,
                1069.9984,
                128.001024,
                130.000896
            ],
            "area": 16640.247808917506
        },
        {
            "id": 1344,
            "image_id": 629,
            "category_id": 5,
            "bbox": [
                912.0010880000001,
                959.9986559999999,
                140.000256,
                120.99993599999999
            ],
            "area": 16940.022015983617
        },
        {
            "id": 1345,
            "image_id": 630,
            "category_id": 5,
            "bbox": [
                1101.999296,
                1092.998912,
                151.001088,
                142.00012800000002
            ],
            "area": 21442.173824139267
        },
        {
            "id": 1346,
            "image_id": 631,
            "category_id": 5,
            "bbox": [
                946.9997439999999,
                1002.9980160000001,
                122.999808,
                124.00128
            ],
            "area": 15252.13363175424
        },
        {
            "id": 1347,
            "image_id": 631,
            "category_id": 7,
            "bbox": [
                999.9994240000001,
                689.9996160000001,
                107.999232,
                109.000704
            ],
            "area": 11771.992319459328
        },
        {
            "id": 1348,
            "image_id": 632,
            "category_id": 5,
            "bbox": [
                1045.0007679999999,
                994.9980800000001,
                134.00064,
                124.00128
            ],
            "area": 16616.2508808192
        },
        {
            "id": 1349,
            "image_id": 632,
            "category_id": 7,
            "bbox": [
                1099.000384,
                1599.999296,
                94.998528,
                97.00147199999999
            ],
            "area": 9214.997053833215
        },
        {
            "id": 1350,
            "image_id": 632,
            "category_id": 7,
            "bbox": [
                984.000064,
                1566.9998719999999,
                119.998464,
                124.99967999999998
            ],
            "area": 14999.769600491518
        },
        {
            "id": 1351,
            "image_id": 633,
            "category_id": 5,
            "bbox": [
                1033.999488,
                1065.9994880000002,
                130.99929600000002,
                132.999168
            ],
            "area": 17422.79737658573
        },
        {
            "id": 1352,
            "image_id": 633,
            "category_id": 7,
            "bbox": [
                914.999424,
                1780.9998080000003,
                113.99884800000001,
                99.00134399999999
            ],
            "area": 11286.039166451712
        },
        {
            "id": 1353,
            "image_id": 634,
            "category_id": 5,
            "bbox": [
                982.9993599999999,
                1135.000704,
                105.00096,
                113.00044799999999
            ],
            "area": 11865.15552043008
        },
        {
            "id": 1354,
            "image_id": 635,
            "category_id": 5,
            "bbox": [
                1007.0015999999999,
                970.0007039999999,
                147.999744,
                145.99987199999998
            ],
            "area": 21607.943680032764
        },
        {
            "id": 1355,
            "image_id": 635,
            "category_id": 7,
            "bbox": [
                1016.0010239999999,
                1522.000704,
                90.998784,
                94.000128
            ],
            "area": 8553.897343844352
        },
        {
            "id": 1356,
            "image_id": 636,
            "category_id": 3,
            "bbox": [
                930.0005119999997,
                1072.001152,
                199.99948799999999,
                195.999744
            ],
            "area": 39199.848448131066
        },
        {
            "id": 1357,
            "image_id": 636,
            "category_id": 3,
            "bbox": [
                1266.0020479999998,
                317.99872,
                138.998784,
                144.0
            ],
            "area": 20015.824896
        },
        {
            "id": 1358,
            "image_id": 637,
            "category_id": 3,
            "bbox": [
                894.000128,
                1123.998912,
                147.001344,
                147.001344
            ],
            "area": 21609.395137806332
        },
        {
            "id": 1359,
            "image_id": 638,
            "category_id": 3,
            "bbox": [
                979.0001279999999,
                976.0017280000001,
                182.99903999999998,
                163.99872
            ],
            "area": 30011.608321228796
        },
        {
            "id": 1360,
            "image_id": 638,
            "category_id": 3,
            "bbox": [
                1303.000896,
                260.999872,
                203.999232,
                197.999616
            ],
            "area": 40391.769600294916
        },
        {
            "id": 1361,
            "image_id": 639,
            "category_id": 5,
            "bbox": [
                923.99904,
                997.0008320000001,
                138.000384,
                138.998784
            ],
            "area": 19181.885567533056
        },
        {
            "id": 1362,
            "image_id": 639,
            "category_id": 5,
            "bbox": [
                1166.000448,
                1006.998656,
                155.999232,
                142.00012800000002
            ],
            "area": 22151.9109119017
        },
        {
            "id": 1363,
            "image_id": 640,
            "category_id": 5,
            "bbox": [
                924.0014720000001,
                984.000512,
                122.999808,
                126.99955200000001
            ],
            "area": 15620.920512086017
        },
        {
            "id": 1364,
            "image_id": 641,
            "category_id": 3,
            "bbox": [
                1009.001088,
                900.0007040000002,
                192.0,
                168.999936
            ],
            "area": 32447.987712
        },
        {
            "id": 1365,
            "image_id": 642,
            "category_id": 3,
            "bbox": [
                1158.999552,
                928.0018560000001,
                174.999552,
                163.99872
            ],
            "area": 28699.702528573438
        },
        {
            "id": 1366,
            "image_id": 643,
            "category_id": 4,
            "bbox": [
                913.9991040000002,
                994.999872,
                145.99987199999998,
                138.00038399999997
            ],
            "area": 20148.03839995084
        },
        {
            "id": 1367,
            "image_id": 644,
            "category_id": 2,
            "bbox": [
                992.0005120000002,
                971.99936,
                145.99987199999998,
                136.998912
            ],
            "area": 20001.82361613926
        },
        {
            "id": 1368,
            "image_id": 645,
            "category_id": 3,
            "bbox": [
                1040.0002559999998,
                999.0003839999998,
                161.998848,
                151.999488
            ],
            "area": 24623.74195258983
        },
        {
            "id": 1369,
            "image_id": 646,
            "category_id": 3,
            "bbox": [
                996.0001920000001,
                918.998656,
                147.001344,
                138.000384
            ],
            "area": 20286.241920516095
        },
        {
            "id": 1370,
            "image_id": 647,
            "category_id": 3,
            "bbox": [
                956.9985279999999,
                1002.0004480000001,
                178.000896,
                165.998592
            ],
            "area": 29547.898110738435
        },
        {
            "id": 1371,
            "image_id": 648,
            "category_id": 3,
            "bbox": [
                1128.999808,
                1155.999424,
                113.00044799999999,
                124.99967999999998
            ],
            "area": 14125.019839856637
        },
        {
            "id": 1372,
            "image_id": 648,
            "category_id": 3,
            "bbox": [
                887.999872,
                1366.9997439999997,
                113.99884800000001,
                111.998976
            ],
            "area": 12767.75424117965
        },
        {
            "id": 1373,
            "image_id": 648,
            "category_id": 3,
            "bbox": [
                805.000576,
                1357.9987840000001,
                107.000832,
                113.00044799999999
            ],
            "area": 12091.141952372735
        },
        {
            "id": 1374,
            "image_id": 648,
            "category_id": 3,
            "bbox": [
                1029.0000639999998,
                835.9984000000002,
                122.001408,
                105.00096
            ],
            "area": 12810.26496135168
        },
        {
            "id": 1375,
            "image_id": 649,
            "category_id": 3,
            "bbox": [
                719.000256,
                547.9989760000001,
                136.998912,
                149.001216
            ],
            "area": 20413.00447867699
        },
        {
            "id": 1376,
            "image_id": 650,
            "category_id": 6,
            "bbox": [
                1057.99904,
                1049.9998719999999,
                132.999168,
                128.001024
            ],
            "area": 17024.02969514803
        },
        {
            "id": 1377,
            "image_id": 651,
            "category_id": 6,
            "bbox": [
                1089.001152,
                1084.9992320000003,
                130.99929600000002,
                128.001024
            ],
            "area": 16768.044031279107
        },
        {
            "id": 1378,
            "image_id": 652,
            "category_id": 6,
            "bbox": [
                1056.000832,
                1245.99968,
                151.001088,
                157.00070399999998
            ],
            "area": 23707.27712076595
        },
        {
            "id": 1379,
            "image_id": 652,
            "category_id": 6,
            "bbox": [
                1108.0005760000001,
                1486.9996159999996,
                117.000192,
                119.998464
            ],
            "area": 14039.843327705088
        },
        {
            "id": 1380,
            "image_id": 652,
            "category_id": 6,
            "bbox": [
                856.999744,
                1938.9998720000003,
                151.001088,
                109.99910399999999
            ],
            "area": 16609.984383025152
        },
        {
            "id": 1381,
            "image_id": 652,
            "category_id": 6,
            "bbox": [
                1455.998272,
                730.998848,
                111.000576,
                130.000896
            ],
            "area": 14430.174336516096
        },
        {
            "id": 1382,
            "image_id": 652,
            "category_id": 3,
            "bbox": [
                545.9981439999999,
                1464.001088,
                153.00096,
                157.00070399999998
            ],
            "area": 24021.258432675837
        },
        {
            "id": 1383,
            "image_id": 652,
            "category_id": 8,
            "bbox": [
                499.99955200000016,
                1289.0,
                167.00006400000004,
                134.00064
            ],
            "area": 22378.115456040967
        },
        {
            "id": 1384,
            "image_id": 652,
            "category_id": 7,
            "bbox": [
                760.9982080000001,
                812.9997440000002,
                128.001024,
                126.00115199999999
            ],
            "area": 16128.276481179648
        },
        {
            "id": 1385,
            "image_id": 653,
            "category_id": 6,
            "bbox": [
                1076.9992320000001,
                588.0008320000001,
                138.000384,
                124.99967999999998
            ],
            "area": 17250.003839877118
        },
        {
            "id": 1386,
            "image_id": 653,
            "category_id": 6,
            "bbox": [
                800.0000640000003,
                1409.0020480000003,
                153.99936,
                140.998656
            ],
            "area": 21713.70278486016
        },
        {
            "id": 1387,
            "image_id": 654,
            "category_id": 6,
            "bbox": [
                1161.0010239999997,
                1391.999872,
                159.000576,
                138.000384
            ],
            "area": 21942.140544221184
        },
        {
            "id": 1388,
            "image_id": 654,
            "category_id": 6,
            "bbox": [
                907.000384,
                265.999744,
                105.99936,
                107.000832
            ],
            "area": 11342.01971146752
        },
        {
            "id": 1389,
            "image_id": 655,
            "category_id": 6,
            "bbox": [
                947.00032,
                951.9998079999999,
                174.999552,
                165.000192
            ],
            "area": 28874.959679913984
        },
        {
            "id": 1390,
            "image_id": 656,
            "category_id": 8,
            "bbox": [
                1006.0016640000001,
                982.0010240000001,
                138.998784,
                134.99903999999998
            ],
            "area": 18764.702401167357
        },
        {
            "id": 1391,
            "image_id": 656,
            "category_id": 8,
            "bbox": [
                356.00179199999997,
                1370.9991680000003,
                182.99903999999998,
                155.999232
            ],
            "area": 28547.709696737278
        },
        {
            "id": 1392,
            "image_id": 657,
            "category_id": 8,
            "bbox": [
                841.0008960000001,
                937.00032,
                140.998656,
                153.99936
            ],
            "area": 21713.70278486016
        },
        {
            "id": 1393,
            "image_id": 657,
            "category_id": 6,
            "bbox": [
                1136.000448,
                974.999424,
                136.000512,
                147.999744
            ],
            "area": 20128.040959868926
        },
        {
            "id": 1394,
            "image_id": 658,
            "category_id": 8,
            "bbox": [
                1091.99936,
                1480.0008320000002,
                128.999424,
                117.998592
            ],
            "area": 15221.750400811008
        },
        {
            "id": 1395,
            "image_id": 658,
            "category_id": 8,
            "bbox": [
                1484.000384,
                898.9996160000002,
                101.999616,
                113.99884800000001
            ],
            "area": 11627.838720442369
        },
        {
            "id": 1396,
            "image_id": 658,
            "category_id": 8,
            "bbox": [
                468.99929599999996,
                522.0007039999999,
                144.0,
                122.999808
            ],
            "area": 17711.972352
        },
        {
            "id": 1397,
            "image_id": 659,
            "category_id": 8,
            "bbox": [
                1084.9999359999997,
                997.0008320000002,
                163.00032000000002,
                126.00115199999999
            ],
            "area": 20538.22809636864
        },
        {
            "id": 1398,
            "image_id": 660,
            "category_id": 8,
            "bbox": [
                733.000448,
                916.9986560000002,
                178.000896,
                145.001472
            ],
            "area": 25810.391937318916
        },
        {
            "id": 1399,
            "image_id": 660,
            "category_id": 6,
            "bbox": [
                1041.999104,
                948.99968,
                168.001536,
                153.00096000000002
            ],
            "area": 25704.39628947456
        },
        {
            "id": 1400,
            "image_id": 661,
            "category_id": 6,
            "bbox": [
                541.001344,
                945.0021760000001,
                149.999616,
                140.998656
            ],
            "area": 21149.744256516096
        },
        {
            "id": 1401,
            "image_id": 661,
            "category_id": 6,
            "bbox": [
                1047.999616,
                1246.0013439999998,
                147.999744,
                130.99929600000002
            ],
            "area": 19387.862272180224
        },
        {
            "id": 1402,
            "image_id": 661,
            "category_id": 6,
            "bbox": [
                1305.0016000000003,
                691.0,
                149.999616,
                138.000384
            ],
            "area": 20700.004607852545
        },
        {
            "id": 1403,
            "image_id": 662,
            "category_id": 6,
            "bbox": [
                966.00032,
                995.999168,
                128.999424,
                130.99929600000002
            ],
            "area": 16898.833728405505
        },
        {
            "id": 1404,
            "image_id": 663,
            "category_id": 6,
            "bbox": [
                1043.9996800000001,
                1075.001152,
                145.99987199999998,
                136.000512
            ],
            "area": 19856.05734393446
        },
        {
            "id": 1405,
            "image_id": 663,
            "category_id": 6,
            "bbox": [
                535.9984000000001,
                1442.9991039999998,
                155.000832,
                130.99929600000002
            ],
            "area": 20304.999871414275
        },
        {
            "id": 1406,
            "image_id": 663,
            "category_id": 6,
            "bbox": [
                1728.0004480000002,
                1170.0012159999999,
                130.99929600000002,
                120.99993599999999
            ],
            "area": 15850.906432045056
        },
        {
            "id": 1407,
            "image_id": 664,
            "category_id": 6,
            "bbox": [
                614.000704,
                1462.998976,
                130.000896,
                120.99993599999999
            ],
            "area": 15730.100095942656
        },
        {
            "id": 1408,
            "image_id": 664,
            "category_id": 6,
            "bbox": [
                602.999872,
                1104.000448,
                130.000896,
                115.00032000000002
            ],
            "area": 14950.144640286724
        },
        {
            "id": 1409,
            "image_id": 664,
            "category_id": 6,
            "bbox": [
                1261.999168,
                804.9996160000002,
                142.00012800000002,
                126.99955200000001
            ],
            "area": 18033.952639942658
        },
        {
            "id": 1410,
            "image_id": 664,
            "category_id": 6,
            "bbox": [
                1879.9980160000002,
                1261.9995520000002,
                82.00089600000001,
                90.000384
            ],
            "area": 7380.112128344064
        },
        {
            "id": 1411,
            "image_id": 665,
            "category_id": 6,
            "bbox": [
                1128.999936,
                908.0018560000001,
                117.000192,
                117.998592
            ],
            "area": 13805.857919729664
        },
        {
            "id": 1412,
            "image_id": 665,
            "category_id": 6,
            "bbox": [
                1286.9990400000002,
                954.000448,
                136.998912,
                130.000896
            ],
            "area": 17809.981311025153
        },
        {
            "id": 1413,
            "image_id": 666,
            "category_id": 6,
            "bbox": [
                1150.000064,
                1040.0019200000002,
                111.000576,
                115.99872
            ],
            "area": 12875.92473526272
        },
        {
            "id": 1414,
            "image_id": 667,
            "category_id": 6,
            "bbox": [
                1588.000384,
                943.0003839999999,
                142.998528,
                149.001216
            ],
            "area": 21306.954558210047
        },
        {
            "id": 1415,
            "image_id": 667,
            "category_id": 6,
            "bbox": [
                485.99872000000005,
                935.0008959999999,
                149.999616,
                130.99929600000002
            ],
            "area": 19649.84409627034
        },
        {
            "id": 1416,
            "image_id": 668,
            "category_id": 6,
            "bbox": [
                1173.000064,
                980.001536,
                124.00128,
                115.99872
            ],
            "area": 14383.9897583616
        },
        {
            "id": 1417,
            "image_id": 668,
            "category_id": 6,
            "bbox": [
                646.9999359999999,
                632.9991679999999,
                170.001408,
                149.001216
            ],
            "area": 25330.416513712127
        },
        {
            "id": 1418,
            "image_id": 669,
            "category_id": 6,
            "bbox": [
                839.0005760000001,
                1185.9999360000002,
                151.999488,
                136.000512
            ],
            "area": 20672.008191737856
        },
        {
            "id": 1419,
            "image_id": 669,
            "category_id": 6,
            "bbox": [
                1280.999936,
                935.0006399999999,
                144.0,
                147.001344
            ],
            "area": 21168.193536
        },
        {
            "id": 1420,
            "image_id": 670,
            "category_id": 7,
            "bbox": [
                1065.9993599999998,
                999.9998079999999,
                96.0,
                78.001152
            ],
            "area": 7488.110592000001
        },
        {
            "id": 1421,
            "image_id": 670,
            "category_id": 7,
            "bbox": [
                1033.0014720000001,
                926.9998720000001,
                97.999872,
                86.00064
            ],
            "area": 8428.05171191808
        },
        {
            "id": 1422,
            "image_id": 671,
            "category_id": 7,
            "bbox": [
                944.9989119999999,
                953.0010879999999,
                99.99974399999999,
                96.0
            ],
            "area": 9599.975424
        },
        {
            "id": 1423,
            "image_id": 671,
            "category_id": 7,
            "bbox": [
                943.998976,
                1120.9995519999998,
                103.00108800000001,
                96.0
            ],
            "area": 9888.104448000002
        },
        {
            "id": 1424,
            "image_id": 671,
            "category_id": 7,
            "bbox": [
                864.0010239999998,
                1055.0007039999998,
                97.999872,
                109.000704
            ],
            "area": 10682.055039909888
        },
        {
            "id": 1425,
            "image_id": 672,
            "category_id": 7,
            "bbox": [
                910.99872,
                1096.9998719999999,
                145.99987199999998,
                130.99929600000002
            ],
            "area": 19125.880448090113
        },
        {
            "id": 1426,
            "image_id": 672,
            "category_id": 7,
            "bbox": [
                924.99936,
                928.9998719999999,
                136.000512,
                136.998912
            ],
            "area": 18631.92217544294
        },
        {
            "id": 1427,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                1034.0021120000004,
                942.9996160000001,
                94.998528,
                101.001216
            ],
            "area": 9594.966846210047
        },
        {
            "id": 1428,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                774.001856,
                982.9985920000001,
                92.99865600000001,
                82.00089600000001
            ],
            "area": 7625.973118795778
        },
        {
            "id": 1429,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                810.999488,
                614.0007039999999,
                99.99974399999999,
                88.000512
            ],
            "area": 8800.028671868928
        },
        {
            "id": 1430,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                1750.999232,
                456.99846399999996,
                86.00064,
                90.000384
            ],
            "area": 7740.09062424576
        },
        {
            "id": 1431,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                1217.999552,
                991.001152,
                101.001216,
                90.000384
            ],
            "area": 9090.148224466944
        },
        {
            "id": 1432,
            "image_id": 673,
            "category_id": 7,
            "bbox": [
                524.9993599999999,
                957.0002559999999,
                103.99948800000001,
                99.00134399999999
            ],
            "area": 10296.089087311871
        },
        {
            "id": 1433,
            "image_id": 674,
            "category_id": 4,
            "bbox": [
                1059.9998719999996,
                1070.999552,
                151.001088,
                132.000768
            ],
            "area": 19932.259584835585
        },
        {
            "id": 1434,
            "image_id": 675,
            "category_id": 4,
            "bbox": [
                974.000448,
                989.0013439999999,
                124.99967999999998,
                113.99884800000001
            ],
            "area": 14249.81952036864
        },
        {
            "id": 1435,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                1102.000128,
                1398.0010240000001,
                74.001408,
                65.998848
            ],
            "area": 4884.007678377983
        },
        {
            "id": 1436,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                495.9989759999999,
                308.99852799999996,
                111.000576,
                105.00096
            ],
            "area": 11655.16704055296
        },
        {
            "id": 1437,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                681.9993599999999,
                124.99955199999997,
                113.99884800000001,
                107.000832
            ],
            "area": 12197.971583041537
        },
        {
            "id": 1438,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                818.999808,
                327.998848,
                119.998464,
                101.001216
            ],
            "area": 12119.990782132223
        },
        {
            "id": 1439,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                606.001152,
                576.0014080000001,
                115.00032000000002,
                103.99948800000001
            ],
            "area": 11959.974399836163
        },
        {
            "id": 1440,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                893.9980799999998,
                411.999616,
                103.00108800000001,
                97.001472
            ],
            "area": 9991.257153601538
        },
        {
            "id": 1441,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                846.0011520000002,
                645.0000640000001,
                113.99884800000001,
                92.99865600000001
            ],
            "area": 10601.73964954829
        },
        {
            "id": 1442,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                863.9999999999998,
                899.9991039999998,
                107.000832,
                99.99974399999999
            ],
            "area": 10700.055807787008
        },
        {
            "id": 1443,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                543.998976,
                793.0013439999999,
                101.999616,
                90.998784
            ],
            "area": 9281.841024466945
        },
        {
            "id": 1444,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                902.9990399999999,
                1205.999488,
                101.999616,
                90.00038400000001
            ],
            "area": 9180.004607852545
        },
        {
            "id": 1445,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                738.0003839999998,
                1278.9994239999999,
                113.00044799999998,
                111.00057599999998
            ],
            "area": 12543.114816258043
        },
        {
            "id": 1446,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                1010.0014080000001,
                1370.0012800000002,
                96.0,
                90.00038400000001
            ],
            "area": 8640.036864000002
        },
        {
            "id": 1447,
            "image_id": 676,
            "category_id": 7,
            "bbox": [
                1198.000128,
                1264.000384,
                103.00108800000001,
                92.000256
            ],
            "area": 9476.126464278528
        },
        {
            "id": 1448,
            "image_id": 677,
            "category_id": 5,
            "bbox": [
                1005.0010239999999,
                991.0,
                163.00032000000002,
                168.001536
            ],
            "area": 27384.30412849152
        },
        {
            "id": 1449,
            "image_id": 678,
            "category_id": 5,
            "bbox": [
                915.0013439999999,
                1029.0007679999999,
                145.99987199999998,
                140.998656
            ],
            "area": 20585.78572817203
        },
        {
            "id": 1450,
            "image_id": 679,
            "category_id": 4,
            "bbox": [
                1010.001792,
                991.9997440000001,
                142.998528,
                128.999424
            ],
            "area": 18446.72774484787
        },
        {
            "id": 1451,
            "image_id": 680,
            "category_id": 4,
            "bbox": [
                855.999872,
                1153.9994880000002,
                130.99929600000002,
                119.998464
            ],
            "area": 15719.714305081347
        },
        {
            "id": 1452,
            "image_id": 681,
            "category_id": 5,
            "bbox": [
                928.999872,
                1003.9980159999999,
                107.999232,
                103.00108800000001
            ],
            "area": 11124.038399164418
        },
        {
            "id": 1453,
            "image_id": 681,
            "category_id": 5,
            "bbox": [
                1181.9990400000002,
                506.99910400000005,
                105.99936,
                107.999232
            ],
            "area": 11447.84947249152
        },
        {
            "id": 1454,
            "image_id": 681,
            "category_id": 5,
            "bbox": [
                1167.001536,
                261.0010239999999,
                117.998592,
                119.00006400000001
            ],
            "area": 14041.83999990989
        },
        {
            "id": 1455,
            "image_id": 682,
            "category_id": 4,
            "bbox": [
                925.0009600000001,
                947.000448,
                132.000768,
                128.999424
            ],
            "area": 17028.023039557633
        },
        {
            "id": 1456,
            "image_id": 683,
            "category_id": 7,
            "bbox": [
                851.998336,
                533.998528,
                136.000512,
                119.00006400000001
            ],
            "area": 16184.069632032768
        },
        {
            "id": 1457,
            "image_id": 683,
            "category_id": 7,
            "bbox": [
                1155.000448,
                623.000512,
                138.00038400000003,
                136.000512
            ],
            "area": 18768.12288019661
        },
        {
            "id": 1458,
            "image_id": 683,
            "category_id": 8,
            "bbox": [
                953.001088,
                1011.000256,
                142.00012800000002,
                115.00032
            ],
            "area": 16330.060160040963
        },
        {
            "id": 1459,
            "image_id": 684,
            "category_id": 6,
            "bbox": [
                680.001216,
                1346.0006400000002,
                155.999232,
                144.0
            ],
            "area": 22463.889408000003
        },
        {
            "id": 1460,
            "image_id": 684,
            "category_id": 6,
            "bbox": [
                1604.0019839999998,
                827.9999999999999,
                165.998592,
                153.00096000000002
            ],
            "area": 25397.943934648323
        },
        {
            "id": 1461,
            "image_id": 685,
            "category_id": 4,
            "bbox": [
                1577.9998079999998,
                894.001728,
                117.998592,
                109.99910399999999
            ],
            "area": 12979.739393261567
        },
        {
            "id": 1462,
            "image_id": 685,
            "category_id": 6,
            "bbox": [
                1264.001472,
                1122.00096,
                142.998528,
                128.999424
            ],
            "area": 18446.72774484787
        },
        {
            "id": 1463,
            "image_id": 685,
            "category_id": 6,
            "bbox": [
                471.99993600000005,
                825.001536,
                207.000576,
                184.998912
            ],
            "area": 38294.88134337331
        },
        {
            "id": 1464,
            "image_id": 686,
            "category_id": 6,
            "bbox": [
                792.001344,
                885.9994880000002,
                147.999744,
                134.00064
            ],
            "area": 19832.06041583616
        },
        {
            "id": 1465,
            "image_id": 686,
            "category_id": 6,
            "bbox": [
                1040.9992320000001,
                882.9996800000001,
                149.001216,
                124.00128
            ],
            "area": 18476.34150555648
        },
        {
            "id": 1466,
            "image_id": 686,
            "category_id": 7,
            "bbox": [
                1210.999104,
                832.999808,
                126.00115199999999,
                111.000576
            ],
            "area": 13986.20044866355
        },
        {
            "id": 1467,
            "image_id": 687,
            "category_id": 3,
            "bbox": [
                1034.0000639999998,
                750.0001280000001,
                218.99980800000003,
                199.001088
            ],
            "area": 43581.20006379111
        },
        {
            "id": 1468,
            "image_id": 688,
            "category_id": 1,
            "bbox": [
                1042.0002560000003,
                996.999872,
                107.000832,
                92.000256
            ],
            "area": 9844.103936212992
        },
        {
            "id": 1469,
            "image_id": 688,
            "category_id": 1,
            "bbox": [
                1254.000512,
                1547.9984,
                97.001472,
                90.000384
            ],
            "area": 8730.169728565248
        },
        {
            "id": 1470,
            "image_id": 689,
            "category_id": 1,
            "bbox": [
                1013.9991039999998,
                982.9993600000001,
                99.99974399999999,
                92.99865600000001
            ],
            "area": 9299.841792344065
        },
        {
            "id": 1471,
            "image_id": 690,
            "category_id": 1,
            "bbox": [
                1033.9990400000002,
                945.999936,
                105.99936,
                99.99974399999999
            ],
            "area": 10599.90886416384
        },
        {
            "id": 1472,
            "image_id": 690,
            "category_id": 1,
            "bbox": [
                1829.0019199999997,
                773.9986560000001,
                109.99910399999999,
                113.00044799999999
            ],
            "area": 12429.94803159859
        },
        {
            "id": 1473,
            "image_id": 691,
            "category_id": 1,
            "bbox": [
                630.99936,
                928.9995519999999,
                124.00128,
                113.99884800000001
            ],
            "area": 14136.003070525441
        },
        {
            "id": 1474,
            "image_id": 691,
            "category_id": 1,
            "bbox": [
                1352.000832,
                917.99872,
                109.99910399999999,
                103.00108800000001
            ],
            "area": 11330.027391025153
        },
        {
            "id": 1475,
            "image_id": 692,
            "category_id": 1,
            "bbox": [
                1009.0013440000001,
                901.99968,
                99.99974399999999,
                103.99948800000001
            ],
            "area": 10399.922176131073
        },
        {
            "id": 1476,
            "image_id": 693,
            "category_id": 1,
            "bbox": [
                1165.0008320000002,
                939.001152,
                107.999232,
                109.99910399999999
            ],
            "area": 11879.818752688127
        },
        {
            "id": 1477,
            "image_id": 693,
            "category_id": 1,
            "bbox": [
                507.999872,
                1340.9984639999998,
                105.99936,
                97.001472
            ],
            "area": 10282.093951057921
        },
        {
            "id": 1478,
            "image_id": 694,
            "category_id": 1,
            "bbox": [
                608.0018560000001,
                924.9996159999997,
                115.99872,
                119.998464
            ],
            "area": 13919.668225966081
        },
        {
            "id": 1479,
            "image_id": 694,
            "category_id": 1,
            "bbox": [
                1246.9993599999998,
                935.0005120000001,
                113.00044799999999,
                109.99910399999999
            ],
            "area": 12429.94803159859
        },
        {
            "id": 1480,
            "image_id": 694,
            "category_id": 1,
            "bbox": [
                1200.999232,
                1483.9991679999998,
                117.000192,
                111.998976
            ],
            "area": 13103.901695803392
        },
        {
            "id": 1481,
            "image_id": 695,
            "category_id": 1,
            "bbox": [
                1024.998912,
                910.9992960000001,
                101.001216,
                107.999232
            ],
            "area": 10908.053759066113
        },
        {
            "id": 1482,
            "image_id": 696,
            "category_id": 1,
            "bbox": [
                1081.998848,
                871.999552,
                115.00032000000002,
                97.001472
            ],
            "area": 11155.200320471042
        },
        {
            "id": 1483,
            "image_id": 697,
            "category_id": 1,
            "bbox": [
                958.0010240000001,
                965.998848,
                109.99910399999999,
                103.99948800000001
            ],
            "area": 11439.850496458752
        },
        {
            "id": 1484,
            "image_id": 698,
            "category_id": 1,
            "bbox": [
                998.998912,
                937.9998719999999,
                138.000384,
                113.99884800000001
            ],
            "area": 15731.884799557633
        },
        {
            "id": 1485,
            "image_id": 699,
            "category_id": 1,
            "bbox": [
                1019.0021119999999,
                973.001024,
                113.99884800000001,
                113.00044799999999
            ],
            "area": 12881.920895483903
        },
        {
            "id": 1486,
            "image_id": 700,
            "category_id": 1,
            "bbox": [
                1012.0007680000001,
                962.9982719999999,
                105.00096,
                99.00134399999999
            ],
            "area": 10395.236161290239
        },
        {
            "id": 1487,
            "image_id": 701,
            "category_id": 1,
            "bbox": [
                505.9984640000001,
                1092.0001920000002,
                111.00057599999998,
                109.99910399999999
            ],
            "area": 12209.9639034839
        },
        {
            "id": 1488,
            "image_id": 701,
            "category_id": 1,
            "bbox": [
                727.99808,
                1217.0014080000003,
                105.00096,
                94.998528
            ],
            "area": 9974.93663858688
        },
        {
            "id": 1489,
            "image_id": 701,
            "category_id": 1,
            "bbox": [
                1420.998272,
                989.00064,
                109.000704,
                115.99872
            ],
            "area": 12643.94214309888
        },
        {
            "id": 1490,
            "image_id": 702,
            "category_id": 1,
            "bbox": [
                890.0021760000001,
                962.9980799999998,
                119.998464,
                103.00108800000001
            ],
            "area": 12359.972350328833
        },
        {
            "id": 1491,
            "image_id": 703,
            "category_id": 1,
            "bbox": [
                728.9987199999999,
                916.9989759999999,
                92.000256,
                86.00064
            ],
            "area": 7912.0808961638395
        },
        {
            "id": 1492,
            "image_id": 703,
            "category_id": 1,
            "bbox": [
                1143.9982719999998,
                1110.998848,
                105.00096,
                99.00134399999999
            ],
            "area": 10395.236161290239
        },
        {
            "id": 1493,
            "image_id": 704,
            "category_id": 1,
            "bbox": [
                1030.998528,
                1020.0005120000002,
                105.00096,
                96.0
            ],
            "area": 10080.09216
        },
        {
            "id": 1494,
            "image_id": 705,
            "category_id": 1,
            "bbox": [
                954.9994879999999,
                1075.0004479999998,
                107.999232,
                101.999616
            ],
            "area": 11015.880192294913
        },
        {
            "id": 1495,
            "image_id": 706,
            "category_id": 1,
            "bbox": [
                980.9990400000002,
                1126.0003840000002,
                99.99974399999999,
                92.99865600000001
            ],
            "area": 9299.841792344065
        },
        {
            "id": 1496,
            "image_id": 707,
            "category_id": 1,
            "bbox": [
                997.0010880000002,
                856.0019200000002,
                90.998784,
                88.99891200000002
            ],
            "area": 8098.792769323009
        },
        {
            "id": 1497,
            "image_id": 708,
            "category_id": 1,
            "bbox": [
                928.9992319999997,
                1018.999424,
                107.99923200000002,
                101.001216
            ],
            "area": 10908.053759066113
        },
        {
            "id": 1498,
            "image_id": 709,
            "category_id": 1,
            "bbox": [
                1282.000256,
                798.998784,
                90.998784,
                97.999872
            ],
            "area": 8917.869184155648
        },
        {
            "id": 1499,
            "image_id": 709,
            "category_id": 1,
            "bbox": [
                685.0000640000001,
                1175.999232,
                101.001216,
                78.999552
            ],
            "area": 7979.050815455232
        },
        {
            "id": 1500,
            "image_id": 710,
            "category_id": 1,
            "bbox": [
                603.9996160000002,
                1242.0018559999999,
                107.999232,
                94.998528
            ],
            "area": 10259.768065130496
        },
        {
            "id": 1501,
            "image_id": 710,
            "category_id": 1,
            "bbox": [
                1010.9996800000001,
                908.0001920000001,
                130.000896,
                115.00032000000002
            ],
            "area": 14950.144640286724
        },
        {
            "id": 1502,
            "image_id": 711,
            "category_id": 1,
            "bbox": [
                440.00025599999987,
                1050.0007039999998,
                128.001024,
                117.998592
            ],
            "area": 15103.940606558208
        },
        {
            "id": 1503,
            "image_id": 711,
            "category_id": 1,
            "bbox": [
                1227.000576,
                1277.999936,
                157.00070399999998,
                132.999168
            ],
            "area": 20880.96300741427
        },
        {
            "id": 1504,
            "image_id": 711,
            "category_id": 1,
            "bbox": [
                1224.0007679999999,
                724.9984640000001,
                161.998848,
                136.000512
            ],
            "area": 22031.926271410175
        },
        {
            "id": 1505,
            "image_id": 712,
            "category_id": 1,
            "bbox": [
                1052.999552,
                1018.00096,
                111.000576,
                99.99974399999999
            ],
            "area": 11100.029183852543
        },
        {
            "id": 1506,
            "image_id": 713,
            "category_id": 1,
            "bbox": [
                1008.998208,
                1035.0004479999998,
                145.001472,
                119.00006400000001
            ],
            "area": 17255.18444809421
        },
        {
            "id": 1507,
            "image_id": 714,
            "category_id": 1,
            "bbox": [
                1301.001728,
                1137.0005119999998,
                101.999616,
                72.001536
            ],
            "area": 7344.129023410176
        },
        {
            "id": 1508,
            "image_id": 714,
            "category_id": 1,
            "bbox": [
                983.9989760000001,
                1071.000128,
                103.00108800000001,
                103.00108800000001
            ],
            "area": 10609.224129183745
        },
        {
            "id": 1509,
            "image_id": 714,
            "category_id": 1,
            "bbox": [
                832.0010239999999,
                684.0003200000001,
                92.000256,
                84.000768
            ],
            "area": 7728.0921601966065
        },
        {
            "id": 1510,
            "image_id": 714,
            "category_id": 1,
            "bbox": [
                808.0010239999999,
                315.999296,
                107.000832,
                94.998528
            ],
            "area": 10164.921534775296
        },
        {
            "id": 1511,
            "image_id": 715,
            "category_id": 1,
            "bbox": [
                1019.9987199999998,
                1106.0012800000002,
                101.001216,
                90.998784
            ],
            "area": 9190.987838521343
        },
        {
            "id": 1512,
            "image_id": 716,
            "category_id": 1,
            "bbox": [
                1048.999936,
                1005.9998080000001,
                105.00096,
                96.0
            ],
            "area": 10080.09216
        },
        {
            "id": 1513,
            "image_id": 717,
            "category_id": 1,
            "bbox": [
                1122.9996159999998,
                976.0009600000001,
                90.998784,
                80.999424
            ],
            "area": 7370.849088700416
        },
        {
            "id": 1514,
            "image_id": 717,
            "category_id": 1,
            "bbox": [
                963.9990399999999,
                865.0003839999999,
                80.001024,
                69.000192
            ],
            "area": 5520.086016196608
        },
        {
            "id": 1515,
            "image_id": 717,
            "category_id": 1,
            "bbox": [
                814.9993600000001,
                598.0005759999998,
                88.998912,
                76.99968
            ],
            "area": 6852.88774434816
        },
        {
            "id": 1516,
            "image_id": 718,
            "category_id": 1,
            "bbox": [
                1217.998848,
                1469.0005760000001,
                88.000512,
                82.00089600000001
            ],
            "area": 7216.120832458753
        },
        {
            "id": 1517,
            "image_id": 718,
            "category_id": 1,
            "bbox": [
                1208.0010239999997,
                952.9998079999998,
                101.999616,
                92.99865600000001
            ],
            "area": 9485.827200516098
        },
        {
            "id": 1518,
            "image_id": 718,
            "category_id": 1,
            "bbox": [
                1283.9992320000001,
                1254.0005119999998,
                78.001152,
                74.001408
            ],
            "area": 5772.195073622016
        },
        {
            "id": 1519,
            "image_id": 718,
            "category_id": 1,
            "bbox": [
                222.00115200000008,
                1239.999872,
                92.000256,
                90.998784
            ],
            "area": 8371.911423688704
        },
        {
            "id": 1520,
            "image_id": 719,
            "category_id": 1,
            "bbox": [
                509.99936,
                949.9981440000001,
                120.99993599999999,
                97.001472
            ],
            "area": 11737.171903905792
        },
        {
            "id": 1521,
            "image_id": 720,
            "category_id": 1,
            "bbox": [
                1024.0016000000003,
                1042.9997440000002,
                78.999552,
                82.999296
            ],
            "area": 6556.9072003153915
        },
        {
            "id": 1522,
            "image_id": 721,
            "category_id": 1,
            "bbox": [
                1041.999744,
                1127.000128,
                88.000512,
                88.000512
            ],
            "area": 7744.090112262144
        },
        {
            "id": 1523,
            "image_id": 722,
            "category_id": 1,
            "bbox": [
                1545.998848,
                620.000576,
                88.000512,
                78.999552
            ],
            "area": 6952.001023770624
        },
        {
            "id": 1524,
            "image_id": 722,
            "category_id": 1,
            "bbox": [
                1669.0001919999997,
                840.9987200000002,
                80.999424,
                72.99993599999999
            ],
            "area": 5912.952768036864
        },
        {
            "id": 1525,
            "image_id": 723,
            "category_id": 1,
            "bbox": [
                1053.00064,
                976.000256,
                103.99948800000001,
                101.999616
            ],
            "area": 10607.907840196609
        },
        {
            "id": 1526,
            "image_id": 724,
            "category_id": 1,
            "bbox": [
                621.000512,
                762.0005120000001,
                90.998784,
                80.999424
            ],
            "area": 7370.849088700416
        },
        {
            "id": 1527,
            "image_id": 725,
            "category_id": 1,
            "bbox": [
                944.00032,
                980.0007040000002,
                105.99936,
                101.999616
            ],
            "area": 10811.89401624576
        },
        {
            "id": 1528,
            "image_id": 726,
            "category_id": 1,
            "bbox": [
                329.99936,
                1243.99968,
                111.000576,
                101.00121599999999
            ],
            "area": 11211.193152700414
        },
        {
            "id": 1529,
            "image_id": 727,
            "category_id": 1,
            "bbox": [
                332.0007679999999,
                837.999552,
                142.00012800000002,
                126.00115199999999
            ],
            "area": 17892.179712147456
        },
        {
            "id": 1530,
            "image_id": 727,
            "category_id": 1,
            "bbox": [
                870.998528,
                1121.998272,
                167.000064,
                132.000768
            ],
            "area": 22044.136704049153
        },
        {
            "id": 1531,
            "image_id": 728,
            "category_id": 1,
            "bbox": [
                1099.999552,
                964.9994879999999,
                109.000704,
                94.998528
            ],
            "area": 10354.90643096371
        },
        {
            "id": 1532,
            "image_id": 729,
            "category_id": 1,
            "bbox": [
                1048.000128,
                1003.0017279999998,
                94.000128,
                90.998784
            ],
            "area": 8553.897343844352
        },
        {
            "id": 1533,
            "image_id": 730,
            "category_id": 1,
            "bbox": [
                982.000832,
                976.0,
                119.998464,
                105.00096
            ],
            "area": 12599.95391852544
        },
        {
            "id": 1534,
            "image_id": 731,
            "category_id": 1,
            "bbox": [
                1017.00096,
                1170.0010880000004,
                115.99872,
                97.999872
            ],
            "area": 11367.85971216384
        },
        {
            "id": 1535,
            "image_id": 731,
            "category_id": 1,
            "bbox": [
                1258.999296,
                694.0008319999998,
                119.00006400000001,
                82.00089600000001
            ],
            "area": 9758.111872057347
        },
        {
            "id": 1536,
            "image_id": 732,
            "category_id": 1,
            "bbox": [
                1072.0020479999998,
                1018.998848,
                94.998528,
                78.999552
            ],
            "area": 7504.841152659455
        },
        {
            "id": 1537,
            "image_id": 733,
            "category_id": 1,
            "bbox": [
                1006.0004479999999,
                926.9999360000002,
                103.00108800000001,
                105.99936
            ],
            "area": 10918.04940730368
        },
        {
            "id": 1538,
            "image_id": 733,
            "category_id": 1,
            "bbox": [
                1394.0017280000002,
                1607.0009599999996,
                103.99948800000001,
                96.0
            ],
            "area": 9983.950848
        },
        {
            "id": 1539,
            "image_id": 734,
            "category_id": 1,
            "bbox": [
                1029.000576,
                941.0010239999999,
                115.00032000000002,
                107.000832
            ],
            "area": 12305.129920266241
        },
        {
            "id": 1540,
            "image_id": 735,
            "category_id": 1,
            "bbox": [
                1186.9989120000002,
                534.000704,
                113.00044799999999,
                97.001472
            ],
            "area": 10961.209792659456
        },
        {
            "id": 1541,
            "image_id": 735,
            "category_id": 1,
            "bbox": [
                735.9985920000001,
                1385.0000000000002,
                105.00096,
                94.998528
            ],
            "area": 9974.93663858688
        },
        {
            "id": 1542,
            "image_id": 736,
            "category_id": 1,
            "bbox": [
                1081.00128,
                1093.9999999999998,
                113.99884800000001,
                103.00108800000001
            ],
            "area": 11742.005374746626
        },
        {
            "id": 1543,
            "image_id": 736,
            "category_id": 1,
            "bbox": [
                835.000128,
                809.0013440000002,
                119.998464,
                105.99936
            ],
            "area": 12719.76038498304
        },
        {
            "id": 1544,
            "image_id": 737,
            "category_id": 1,
            "bbox": [
                966.0010880000001,
                907.999808,
                92.000256,
                109.000704
            ],
            "area": 10028.092672180223
        },
        {
            "id": 1545,
            "image_id": 738,
            "category_id": 1,
            "bbox": [
                917.0000640000003,
                1086.9984639999998,
                105.99935999999998,
                99.00134399999999
            ],
            "area": 10494.079103139837
        },
        {
            "id": 1546,
            "image_id": 738,
            "category_id": 1,
            "bbox": [
                1097.0008320000002,
                956.0007039999999,
                92.99865600000001,
                82.999296
            ],
            "area": 7718.822976946177
        },
        {
            "id": 1547,
            "image_id": 739,
            "category_id": 1,
            "bbox": [
                1079.999616,
                937.999872,
                88.998912,
                84.999168
            ],
            "area": 7564.833472905216
        },
        {
            "id": 1548,
            "image_id": 740,
            "category_id": 1,
            "bbox": [
                1041.9985920000001,
                1027.999552,
                92.000256,
                86.00064
            ],
            "area": 7912.0808961638395
        },
        {
            "id": 1549,
            "image_id": 741,
            "category_id": 1,
            "bbox": [
                1052.000192,
                1061.0006400000002,
                90.000384,
                72.001536
            ],
            "area": 6480.165888589824
        },
        {
            "id": 1550,
            "image_id": 741,
            "category_id": 1,
            "bbox": [
                1463.9984000000002,
                812.999616,
                111.000576,
                92.99865600000001
            ],
            "area": 10322.904383225858
        },
        {
            "id": 1551,
            "image_id": 742,
            "category_id": 1,
            "bbox": [
                1092.000832,
                833.000768,
                94.00012800000002,
                92.000256
            ],
            "area": 8648.03584003277
        },
        {
            "id": 1552,
            "image_id": 742,
            "category_id": 1,
            "bbox": [
                1180.998208,
                797.0015360000001,
                101.001216,
                92.99865600000001
            ],
            "area": 9392.977342365697
        },
        {
            "id": 1553,
            "image_id": 743,
            "category_id": 1,
            "bbox": [
                1097.001536,
                1021.9987200000002,
                84.999168,
                82.00089600000001
            ],
            "area": 6970.007935254529
        },
        {
            "id": 1554,
            "image_id": 744,
            "category_id": 1,
            "bbox": [
                593.00032,
                937.9997439999999,
                109.000704,
                97.001472
            ],
            "area": 10573.228737036288
        },
        {
            "id": 1555,
            "image_id": 744,
            "category_id": 1,
            "bbox": [
                1104.9998079999998,
                982.0000000000001,
                99.00134399999999,
                96.0
            ],
            "area": 9504.129023999998
        },
        {
            "id": 1556,
            "image_id": 745,
            "category_id": 1,
            "bbox": [
                1043.9985279999999,
                1013.001536,
                103.00108800000001,
                94.998528
            ],
            "area": 9784.951742398463
        },
        {
            "id": 1557,
            "image_id": 746,
            "category_id": 1,
            "bbox": [
                966.9991680000002,
                1018.998272,
                126.00115199999999,
                107.000832
            ],
            "area": 13482.228096958463
        },
        {
            "id": 1558,
            "image_id": 747,
            "category_id": 1,
            "bbox": [
                1037.999808,
                577.9999999999999,
                122.001408,
                107.999232
            ],
            "area": 13176.058366918656
        },
        {
            "id": 1559,
            "image_id": 747,
            "category_id": 1,
            "bbox": [
                511.00127999999995,
                922.001024,
                128.999424,
                105.99936
            ],
            "area": 13673.85638436864
        },
        {
            "id": 1560,
            "image_id": 748,
            "category_id": 1,
            "bbox": [
                1047.9998079999998,
                1032.9989759999999,
                107.999232,
                96.0
            ],
            "area": 10367.926272
        },
        {
            "id": 1561,
            "image_id": 749,
            "category_id": 1,
            "bbox": [
                1008.0015359999998,
                1085.001088,
                97.999872,
                96.0
            ],
            "area": 9407.987712
        },
        {
            "id": 1562,
            "image_id": 750,
            "category_id": 1,
            "bbox": [
                1039.000384,
                1019.00128,
                101.999616,
                88.998912
            ],
            "area": 9077.854848417794
        },
        {
            "id": 1563,
            "image_id": 751,
            "category_id": 1,
            "bbox": [
                954.0019199999999,
                1102.999232,
                109.99910399999999,
                101.001216
            ],
            "area": 11110.043262910463
        },
        {
            "id": 1564,
            "image_id": 752,
            "category_id": 1,
            "bbox": [
                1009.0012159999999,
                949.0,
                107.999232,
                94.998528
            ],
            "area": 10259.768065130496
        },
        {
            "id": 1565,
            "image_id": 752,
            "category_id": 1,
            "bbox": [
                1487.001344,
                684.0000640000001,
                90.998784,
                80.001024
            ],
            "area": 7279.995902754816
        },
        {
            "id": 1566,
            "image_id": 753,
            "category_id": 1,
            "bbox": [
                1032.0,
                965.9993600000003,
                103.00108800000001,
                88.99891200000002
            ],
            "area": 9166.984766816258
        },
        {
            "id": 1567,
            "image_id": 754,
            "category_id": 1,
            "bbox": [
                1056.001856,
                994.0008960000001,
                82.999296,
                65.998848
            ],
            "area": 5477.857920811008
        },
        {
            "id": 1568,
            "image_id": 755,
            "category_id": 1,
            "bbox": [
                1031.999488,
                1025.99968,
                78.999552,
                63.000575999999995
            ],
            "area": 4977.017279741951
        },
        {
            "id": 1569,
            "image_id": 756,
            "category_id": 1,
            "bbox": [
                1033.000832,
                1014.9989760000001,
                94.000128,
                88.000512
            ],
            "area": 8272.059392065536
        },
        {
            "id": 1570,
            "image_id": 757,
            "category_id": 1,
            "bbox": [
                1066.000896,
                1033.999744,
                109.99910399999999,
                97.001472
            ],
            "area": 10670.075006681087
        },
        {
            "id": 1571,
            "image_id": 758,
            "category_id": 1,
            "bbox": [
                1091.0002560000003,
                1211.00032,
                111.998976,
                97.001472
            ],
            "area": 10864.065534492673
        },
        {
            "id": 1572,
            "image_id": 758,
            "category_id": 1,
            "bbox": [
                956.0012160000001,
                1015.0005759999999,
                99.99974399999999,
                71.000064
            ],
            "area": 7099.988223983615
        },
        {
            "id": 1573,
            "image_id": 759,
            "category_id": 3,
            "bbox": [
                1231.9987840000001,
                1236.9987199999996,
                136.000512,
                122.999808
            ],
            "area": 16728.036863901696
        },
        {
            "id": 1574,
            "image_id": 759,
            "category_id": 3,
            "bbox": [
                1187.998528,
                168.99948799999993,
                174.001152,
                161.000448
            ],
            "area": 28014.263424516095
        },
        {
            "id": 1575,
            "image_id": 760,
            "category_id": 6,
            "bbox": [
                947.9983360000001,
                960.002176,
                122.001408,
                92.99865600000001
            ],
            "area": 11345.966974107649
        },
        {
            "id": 1576,
            "image_id": 761,
            "category_id": 3,
            "bbox": [
                984.000448,
                1184.999488,
                190.00012800000002,
                151.001088
            ],
            "area": 28690.22604813927
        },
        {
            "id": 1577,
            "image_id": 762,
            "category_id": 3,
            "bbox": [
                991.9988480000001,
                1019.9995520000001,
                193.00147200000004,
                167.000064
            ],
            "area": 32231.258176094216
        },
        {
            "id": 1578,
            "image_id": 763,
            "category_id": 4,
            "bbox": [
                992.0005759999998,
                1043.0016640000001,
                101.999616,
                94.99852799999998
            ],
            "area": 9689.813376565246
        },
        {
            "id": 1579,
            "image_id": 764,
            "category_id": 4,
            "bbox": [
                991.9994879999999,
                941.9996159999998,
                117.998592,
                99.00134399999999
            ],
            "area": 11682.019198107648
        },
        {
            "id": 1580,
            "image_id": 765,
            "category_id": 4,
            "bbox": [
                1033.000704,
                977.000896,
                113.00044799999999,
                103.00108800000001
            ],
            "area": 11639.169088487424
        },
        {
            "id": 1581,
            "image_id": 765,
            "category_id": 3,
            "bbox": [
                1728.9991679999998,
                875.9981440000001,
                97.001472,
                97.001472
            ],
            "area": 9409.285570166785
        },
        {
            "id": 1582,
            "image_id": 765,
            "category_id": 3,
            "bbox": [
                1875.0005760000001,
                995.9996799999999,
                84.999168,
                94.998528
            ],
            "area": 8074.7958412247035
        },
        {
            "id": 1583,
            "image_id": 765,
            "category_id": 2,
            "bbox": [
                1667.0016,
                1281.999808,
                88.998912,
                82.999296
            ],
            "area": 7386.847040765952
        },
        {
            "id": 1584,
            "image_id": 765,
            "category_id": 2,
            "bbox": [
                1596.0015360000002,
                1112.0014720000001,
                76.99968,
                74.999808
            ],
            "area": 5774.96121606144
        },
        {
            "id": 1585,
            "image_id": 766,
            "category_id": 4,
            "bbox": [
                1033.9999360000002,
                937.9983359999999,
                117.000192,
                107.000832
            ],
            "area": 12519.117888159744
        },
        {
            "id": 1586,
            "image_id": 766,
            "category_id": 2,
            "bbox": [
                489.0010239999999,
                913.999872,
                119.00006400000001,
                105.99936
            ],
            "area": 12613.93062395904
        },
        {
            "id": 1587,
            "image_id": 766,
            "category_id": 2,
            "bbox": [
                977.9989120000001,
                615.000576,
                99.00134399999999,
                109.000704
            ],
            "area": 10791.216192946174
        },
        {
            "id": 1588,
            "image_id": 766,
            "category_id": 2,
            "bbox": [
                920.999488,
                316.99967999999996,
                86.99904000000001,
                84.999168
            ],
            "area": 7394.8460167987205
        },
        {
            "id": 1589,
            "image_id": 767,
            "category_id": 2,
            "bbox": [
                1052.0002559999998,
                1071.99968,
                105.00096,
                94.998528
            ],
            "area": 9974.93663858688
        },
        {
            "id": 1590,
            "image_id": 767,
            "category_id": 4,
            "bbox": [
                1022.99904,
                1002.001088,
                119.00006400000002,
                96.00000000000001
            ],
            "area": 11424.006144000004
        },
        {
            "id": 1591,
            "image_id": 768,
            "category_id": 5,
            "bbox": [
                989.9996159999998,
                968.0009600000001,
                124.00128,
                109.99910399999999
            ],
            "area": 13640.029694853118
        },
        {
            "id": 1592,
            "image_id": 768,
            "category_id": 2,
            "bbox": [
                1173.0001920000002,
                1497.999296,
                90.998784,
                84.000768
            ],
            "area": 7643.967743066111
        },
        {
            "id": 1593,
            "image_id": 768,
            "category_id": 2,
            "bbox": [
                1428.0007679999999,
                1579.001792,
                82.999296,
                82.999296
            ],
            "area": 6888.883136495616
        },
        {
            "id": 1594,
            "image_id": 768,
            "category_id": 2,
            "bbox": [
                1161.0009599999998,
                369.99929599999996,
                99.99974399999998,
                90.000384
            ],
            "area": 9000.015359901694
        },
        {
            "id": 1595,
            "image_id": 769,
            "category_id": 4,
            "bbox": [
                1013.999808,
                987.0005120000001,
                88.99891200000002,
                96.0
            ],
            "area": 8543.895552000002
        },
        {
            "id": 1596,
            "image_id": 770,
            "category_id": 4,
            "bbox": [
                997.9996800000001,
                945.0005759999999,
                138.000384,
                109.99910399999999
            ],
            "area": 15179.918591655935
        },
        {
            "id": 1597,
            "image_id": 771,
            "category_id": 4,
            "bbox": [
                1077.9983359999999,
                992.99904,
                105.00096000000002,
                96.0
            ],
            "area": 10080.092160000002
        },
        {
            "id": 1598,
            "image_id": 771,
            "category_id": 2,
            "bbox": [
                1281.999104,
                655.9991039999999,
                99.001344,
                103.00108800000001
            ],
            "area": 10197.246145462273
        },
        {
            "id": 1599,
            "image_id": 771,
            "category_id": 2,
            "bbox": [
                1361.000192,
                637.9987199999999,
                86.99904000000001,
                92.000256
            ],
            "area": 8003.93395175424
        },
        {
            "id": 1600,
            "image_id": 771,
            "category_id": 2,
            "bbox": [
                659.000576,
                613.99872,
                124.00128,
                82.00089600000001
            ],
            "area": 10168.21606514688
        },
        {
            "id": 1601,
            "image_id": 771,
            "category_id": 2,
            "bbox": [
                1551.0003199999999,
                1162.0005120000003,
                69.998592,
                84.999168
            ],
            "area": 5949.822081171456
        },
        {
            "id": 1602,
            "image_id": 771,
            "category_id": 2,
            "bbox": [
                1665.999104,
                1182.0007679999999,
                97.999872,
                90.998784
            ],
            "area": 8917.869184155648
        },
        {
            "id": 1603,
            "image_id": 772,
            "category_id": 2,
            "bbox": [
                1071.9985279999999,
                1011.001792,
                92.000256,
                82.999296
            ],
            "area": 7635.956479819775
        },
        {
            "id": 1604,
            "image_id": 772,
            "category_id": 4,
            "bbox": [
                1056.999488,
                957.9990399999999,
                90.000384,
                69.000192
            ],
            "area": 6210.043776073728
        },
        {
            "id": 1605,
            "image_id": 773,
            "category_id": 4,
            "bbox": [
                1031.000896,
                968.9997439999999,
                113.00044799999999,
                105.00096
            ],
            "area": 11865.15552043008
        },
        {
            "id": 1606,
            "image_id": 774,
            "category_id": 4,
            "bbox": [
                1028.999616,
                992.0007039999999,
                107.999232,
                107.000832
            ],
            "area": 11556.007679361024
        },
        {
            "id": 1607,
            "image_id": 775,
            "category_id": 4,
            "bbox": [
                1083.0012159999999,
                946.001792,
                94.99852799999998,
                94.998528
            ],
            "area": 9024.72032216678
        },
        {
            "id": 1608,
            "image_id": 775,
            "category_id": 3,
            "bbox": [
                805.9989760000001,
                1451.9985920000001,
                97.001472,
                107.000832
            ],
            "area": 10379.238209224704
        },
        {
            "id": 1609,
            "image_id": 775,
            "category_id": 2,
            "bbox": [
                1626.0002559999998,
                1379.0017279999997,
                99.00134399999999,
                84.999168
            ],
            "area": 8415.03187088179
        },
        {
            "id": 1610,
            "image_id": 775,
            "category_id": 2,
            "bbox": [
                499.00172799999996,
                691.0012159999998,
                94.99852799999998,
                90.998784
            ],
            "area": 8644.75052978995
        },
        {
            "id": 1611,
            "image_id": 776,
            "category_id": 3,
            "bbox": [
                1011.0013439999998,
                1008.000256,
                145.99987199999998,
                136.998912
            ],
            "area": 20001.82361613926
        },
        {
            "id": 1612,
            "image_id": 777,
            "category_id": 4,
            "bbox": [
                991.9986560000001,
                954.9994879999999,
                113.00044799999999,
                97.999872
            ],
            "area": 11074.029439942655
        },
        {
            "id": 1613,
            "image_id": 778,
            "category_id": 4,
            "bbox": [
                1067.0008959999998,
                1003.0004480000001,
                99.99974399999999,
                92.000256
            ],
            "area": 9200.002047934462
        },
        {
            "id": 1614,
            "image_id": 778,
            "category_id": 2,
            "bbox": [
                1066.99936,
                1212.000896,
                99.00134399999999,
                101.001216
            ],
            "area": 9999.256129634303
        },
        {
            "id": 1615,
            "image_id": 778,
            "category_id": 2,
            "bbox": [
                1349.9996800000001,
                780.0008960000002,
                92.000256,
                92.000256
            ],
            "area": 8464.047104065534
        },
        {
            "id": 1616,
            "image_id": 778,
            "category_id": 2,
            "bbox": [
                1291.998784,
                451.99884799999995,
                126.99955200000001,
                130.99929600000002
            ],
            "area": 16636.851904315394
        },
        {
            "id": 1617,
            "image_id": 778,
            "category_id": 2,
            "bbox": [
                724.9997440000001,
                275.00096,
                142.998528,
                103.99948800000001
            ],
            "area": 14871.773696753666
        },
        {
            "id": 1618,
            "image_id": 779,
            "category_id": 4,
            "bbox": [
                1007.999616,
                953.9988480000003,
                105.99936,
                107.999232
            ],
            "area": 11447.84947249152
        },
        {
            "id": 1619,
            "image_id": 779,
            "category_id": 2,
            "bbox": [
                1285.0003199999999,
                942.9995520000001,
                86.99904000000001,
                90.000384
            ],
            "area": 7829.94700763136
        },
        {
            "id": 1620,
            "image_id": 779,
            "category_id": 2,
            "bbox": [
                1128.9995520000002,
                896.9994239999999,
                92.99865600000001,
                94.000128
            ],
            "area": 8741.885567827969
        }
    ],
    "categories": [
        {
            "id": 1,
            "name": "chillomastix"
        },
        {
            "id": 2,
            "name": "giardia"
        },
        {
            "id": 3,
            "name": "entamoebaColi"
        },
        {
            "id": 4,
            "name": "entamoebaHart"
        },
        {
            "id": 5,
            "name": "endolimaxNana"
        },
        {
            "id": 6,
            "name": "iodamoeba"
        },
        {
            "id": 7,
            "name": "blastocystis"
        },
        {
            "id": 8,
            "name": "complejoEntamoeba"
        },
        {
            "id": 9,
            "name": "coccidia"
        },
        {
            "id": 10,
            "name": "ascarisLumbricoides"
        },
        {
            "id": 11,
            "name": "taenia"
        },
        {
            "id": 12,
            "name": "tricocefalo"
        },
        {
            "id": 13,
            "name": "strongyloides"
        }
    ]
}


extrator_COCO(coco)