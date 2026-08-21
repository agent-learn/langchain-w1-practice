import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from dotenv import load_dotenv
#load_dotenv()
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))
import unittest
from agent_advanced import AdvancedAgent

class TestAgent(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.agent=AdvancedAgent()

    def test_time_query(self):
        """测试时间查询"""
        response=self.agent.chat("上海现在几点？")
        self.assertIn("上海",response)
        self.assertIn(":",response)
        print(f"✅ 时间查询测试通过：{response}")

    def test_weather_query(self):
        """测试天气查询"""
        response=self.agent.chat("北京的天气怎么样？")
        self.assertIn("北京",response)
        print(f"✅ 天气查询测试通过：{response}")

    def test_calculator(self):
        """测试计算器"""
        response=self.agent.chat("计算 15 * 23 等于多少？")
        self.assertIn("345",response)
        print(f"✅ 计算器测试通过：{response}")

    def test_multi_step(self):
        """测试多步推理"""
        response=self.agent.chat("伦敦现在几度？然后帮我记录一条info日志说'查询完成'")
        self.assertTrue("伦敦" in response or "日志" in response)
        print(f"✅ 多步推理测试通过：{response}")

    def test_error_recovery(self):
        """测试错误恢复"""
        response=self.agent.chat("查询火星的时间")
        self.assertFalse(response.startswith("抱歉"))
        print(f"✅ 错误恢复测试通过：{response}")

if __name__ == '__main__':
    unittest.main(verbosity=2)