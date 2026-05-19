#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import platform
import math
import requests
from datetime import datetime

class ComputerAgent:
    def __init__(self):
        self.name = "智能助手"
        self.greetings = [
            "你好！我是你的智能助手，有什么可以帮助你的？",
            "嗨！很高兴为你服务，请问需要什么帮助？",
            "你好呀！随时为你解答问题。"
        ]
    
    def get_system_info(self):
        """获取系统信息"""
        info = {
            "操作系统": platform.system(),
            "版本": platform.version(),
            "架构": platform.machine(),
            "处理器": platform.processor()
        }
        return info
    
    def execute_command(self, command):
        """执行系统命令"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"命令执行失败: {result.stderr.strip()}"
        except subprocess.TimeoutExpired:
            return "命令执行超时"
        except Exception as e:
            return f"执行错误: {str(e)}"
    
    def calculate(self, expression):
        """计算数学表达式"""
        try:
            allowed_funcs = {
                'sin': math.sin,
                'cos': math.cos,
                'tan': math.tan,
                'sqrt': math.sqrt,
                'log': math.log,
                'abs': abs,
                'pow': pow
            }
            result = eval(expression, {"__builtins__": None}, allowed_funcs)
            return f"计算结果: {result}"
        except SyntaxError:
            return "表达式语法错误"
        except Exception as e:
            return f"计算错误: {str(e)}"
    
    def get_time(self):
        """获取当前时间"""
        now = datetime.now()
        return now.strftime("%Y年%m月%d日 %H:%M:%S")
    
    def get_weather(self, city="Beijing"):
        """获取天气信息"""
        try:
            url = f"http://wttr.in/{city}?format=3"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return response.text.strip()
            else:
                return f"获取天气失败，状态码: {response.status_code}"
        except requests.exceptions.RequestException as e:
            return f"获取天气失败: {str(e)}"
    
    def analyze_input(self, user_input):
        """分析用户输入并执行相应操作"""
        user_input = user_input.strip()
        user_input_lower = user_input.lower()
        
        if user_input_lower in ["你好", "嗨", "hello", "hi"]:
            return self.greetings[0]
        
        elif user_input_lower in ["时间", "现在几点", "当前时间"]:
            return f"当前时间是: {self.get_time()}"
        
        elif user_input_lower in ["系统信息", "电脑信息", "系统"]:
            info = self.get_system_info()
            return "\n".join([f"{k}: {v}" for k, v in info.items()])
        
        elif user_input_lower.startswith("计算"):
            expression = user_input[2:].strip()
            return self.calculate(expression)
        
        elif user_input_lower.startswith("运行") or user_input_lower.startswith("执行"):
            command = user_input[2:].strip()
            return self.execute_command(command)
        
        elif user_input_lower.startswith("天气"):
            city = user_input[2:].strip()
            if not city:
                city = "Beijing"
            return self.get_weather(city)
        
        elif user_input_lower in ["帮助", "help", "功能"]:
            return self.show_help()
        
        elif user_input_lower in ["退出", "bye", "exit", "goodbye"]:
            return "再见！有需要随时找我。"
        
        else:
            return self.chat_response(user_input)
    
    def chat_response(self, message):
        """简单的聊天回复"""
        responses = {
            "你是谁": "我是你的智能助手，可以帮你执行命令、计算和聊天。",
            "你能做什么": "我可以执行系统命令、进行数学计算、获取系统信息、查询天气和当前时间。",
            "谢谢": "不客气！很高兴能帮到你。",
            "新闻": "抱歉，我无法获取实时新闻。"
        }
        
        for keyword, response in responses.items():
            if keyword in message:
                return response
        
        return f"我收到了你的消息: '{message}'\n如需帮助，请输入'帮助'查看可用功能。"
    
    def show_help(self):
        """显示帮助信息"""
        help_text = """
可用命令：
- 你好/嗨/hello/hi - 打招呼
- 时间/现在几点/当前时间 - 获取当前时间
- 系统信息/电脑信息 - 获取系统信息
- 计算 [表达式] - 数学计算，例如: 计算 2+3*4
- 天气 [城市] - 查询天气，例如: 天气 北京 (默认北京)
- 运行 [命令] - 执行系统命令，例如: 运行 dir
- 帮助/help - 显示此帮助信息
- 退出/bye/exit - 退出程序
        """
        return help_text.strip()
    
    def run(self):
        """运行智能体主循环"""
        print("=" * 50)
        print(f"欢迎使用 {self.name}")
        print("=" * 50)
        print(self.greetings[0])
        print("输入'帮助'查看可用功能\n")
        
        while True:
            try:
                user_input = input("> ")
                if not user_input:
                    continue
                
                response = self.analyze_input(user_input)
                print(response)
                
                if user_input.strip().lower() in ["退出", "bye", "exit", "goodbye"]:
                    break
                    
            except KeyboardInterrupt:
                print("\n再见！")
                break
            except Exception as e:
                print(f"发生错误: {str(e)}")

if __name__ == "__main__":
    agent = ComputerAgent()
    agent.run()
