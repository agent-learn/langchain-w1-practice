import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from langchain.tools import tool
from datetime import datetime,timezone,timedelta
import requests
from typing import Optional

@tool
def get_current_time(city: str) -> str:
    """
    获取指定城市的当前时间。
    
    参数:
        city: 城市名称，例如 "Shanghai", "New York", "London"
        
    返回:
        该城市的当前日期和时间字符串
        
    示例:
        get_current_time("Tokyo") → "2026-08-19 15:30:00 JST"
    """

    timezone_map={
        'shanghai': 'Asia/Shanghai',
        'beijing': 'Asia/Shanghai',
        'tokyo': 'Asia/Tokyo',
        'new york': 'America/New_York',
        'london': 'Europe/London',
        'paris': 'Europe/Paris',
        'sydney': 'Australia/Sydney',
        'dubai': 'Asia/Dubai',
    }

    city_lower=city.lower().strip()
    if city_lower not in timezone_map:
        return f"抱歉，暂不支持城市 '{city}'。支持的城市有：{', '.join(timezone_map.keys())}"

    try:
        tz_name=timezone_map[city_lower]
        response=requests.get(
            f"http://worldtimeapi.org/api/timezone/{tz_name}",
            timeout=5
        )
        response.raise_for_status()
        data=response.json()

        datetime_str=data['datetime']
        abbreviation=data['abbreviation']

        from datetime import datetime as dt
        parsed_time=dt.fromisoformat(datetime_str.replace('Z','+00:00'))
        formatted_time=parsed_time.strftime('%Y-%m-%d %H:%M:%S')

        return f"{city.title()} 当前时间：{formatted_time} {abbreviation}"

    except requests.RequestException as e:
        return f"获取时间失败：{str(e)}"

@tool
def get_weather(city: str) -> str:
    """
    获取指定城市的当前天气状况。
    
    参数:
        city: 城市名称，例如 "Beijing", "London", "Tokyo"
        
    返回:
        该城市的天气描述和温度
        
    示例:
        get_weather("Beijing") → "☀️ +32°C"
    """
    try:
        url=f"https://wttr.in/{city}?format=%C+%t&lang=zh"
        response=requests.get(url,timeout=5)
        response.raise_for_status()

        weather_info=response.text.strip()
        return f"{city.title()} 天气：{weather_info}"

    except requests.RequestException as e:
        return f"获取天气失败：{str(e)}"

if __name__ == '__main__':
    print(get_current_time.invoke("Tokyo"))
    print(get_current_time.invoke("London"))
    print(get_weather.invoke("Beijing"))
    print(get_weather.invoke("Paris"))