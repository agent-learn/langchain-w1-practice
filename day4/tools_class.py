import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from langchain.tools import BaseTool
from pydantic import BaseModel,Field
from typing import Type,Optional
import requests

class WeatherInput(BaseModel):
    """天气查询工具的输入参数"""
    city: str = Field(description="城市名称，如 Beijing、London、Tokyo")

class WeatherTool(BaseTool):
    name: str = "weather_checker"
    description: str = """
    查询指定城市的实时天气情况。
    当你需要了解某个城市的天气时使用此工具。
    输入应为城市名称，例如："Beijing"、"London"。
    """
    args_schema: Type[BaseModel] = WeatherInput

    def _run(self,city: str) -> str:
        """同步执行天气查询"""
        try:
            url=f"https://wttr.in/{city}?format=%C+%t&lang=zh"
            response=requests.get(url,timeout=5)
            response.raise_for_status()

            weather_info=response.text.strip()
            return f"{city.title()} 当前天气：{weather_info}"
        except requests.RequestException as e:
            return f"天气查询失败：{str(e)}"

    async def _arun(self,city: str) -> str:
        """异步执行（可选）"""
        return self._run(city)

class TimeInput(BaseModel):
    city: str = Field(description="城市名称，如 Shanghai、Tokyo、London")

class TimeTool(BaseTool):
    name: str = "time_checker"
    description: str = """
    查询指定城市的当前时间和时区信息。
    当你需要了解某个城市的当前时间时使用此工具。
    输入应为城市名称，例如："Shanghai"、"New York"。
    """
    args_schema: Type[BaseModel]=TimeInput

    def _run(self,city: str) -> str:
        """同步执行时间查询"""
        timezone_map={
            'shanghai': 'Asia/Shanghai',
            'beijing': 'Asia/Shanghai',
            'tokyo': 'Asia/Tokyo',
            'new york': 'America/New_York',
            'london': 'Europe/London',
            'paris': 'Europe/Paris',
        }

        city_lower=city.lower().strip()
        if city_lower not in timezone_map:
            return f"不支持的城市：{city}。支持：{', '.join(timezone_map.keys())}"

        try:
            tz_name=timezone_map[city_lower]
            response=requests.get(
                f"http://worldtimeapi.org/api/timezone/{tz_name}",
                timeout=5
            )
            response.raise_for_status()
            data=response.json()

            from datetime import datetime as dt
            datetime_str=data['datetime'].replace('Z','+00:00')
            parsed_time=dt.fromisoformat(datetime_str)
            formatted=parsed_time.strftime('%Y-%m-%d %H:%M:%S')

            return f"{city.title()} 当前时间：{formatted} {data['abbreviation']}"
        except requests.RequestException as e:
            return f"时间查询失败：{str(e)}"

    async def _arun(self,city: str) -> str:
        return self._run(city)

if __name__ == '__main__':
    weather_tool=WeatherTool()
    time_tool=TimeTool()

    print(f"工具名称：{weather_tool.name}")
    print(f"工具描述：{weather_tool.description}")
    print()
    print(weather_tool.run("London"))
    print(time_tool.run("Tokyo"))