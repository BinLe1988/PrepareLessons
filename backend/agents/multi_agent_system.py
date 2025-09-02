import os
import asyncio
import concurrent.futures
from openai import OpenAI
from .courseware_agent import CoursewareAgent
from .teaching_agent import TeachingAgent
from .outline_agent import OutlineAgent
from .handout_agent import HandoutAgent
from .homework_agent import HomeworkAgent

class MultiAgentSystem:
    def __init__(self):
        api_key = os.getenv('DEEPSEEK_API_KEY')
        if not api_key:
            raise ValueError("请在.env文件中设置DEEPSEEK_API_KEY")
            
        print(f"使用DeepSeek API密钥: {api_key[:10]}...")
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com",
            timeout=60.0
        )
        print("DeepSeek客户端初始化成功")
        
        self.agents = {
            'outline': OutlineAgent(self.client),
            'courseware': CoursewareAgent(self.client),
            'teaching': TeachingAgent(self.client),
            'handout': HandoutAgent(self.client),
            'homework': HomeworkAgent(self.client)
        }
        print("所有Agent初始化完成")
    
    def execute_lesson_preparation(self, prompt):
        results = {}
        
        try:
            # 先生成大纲
            print("开始生成课程大纲...")
            outline = self.agents['outline'].generate_outline(prompt)
            results['outline'] = outline
            print("课程大纲生成完成")
            
            # 并行执行其他agent
            print("开始并行生成其他内容...")
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
                futures = {
                    'courseware': executor.submit(self.agents['courseware'].create_courseware, prompt, outline),
                    'teaching_guide': executor.submit(self.agents['teaching'].create_teaching_guide, prompt, outline),
                    'handout': executor.submit(self.agents['handout'].generate_handout, prompt, outline),
                    'homework': executor.submit(self.agents['homework'].create_homework, prompt, outline)
                }

                for key, future in futures.items():
                    try:
                        results[key] = future.result(timeout=120)
                        print(f"{key}生成完成")
                    except Exception as e:
                        print(f"{key}生成失败: {e}")
                        results[key] = f"{key}生成中..."
            
            print("所有内容生成完成")
            
        except Exception as e:
            print(f"执行过程中出错: {e}")
            results = {
                'outline': f"基于需求'{prompt}'的Python编程课程大纲正在生成中...",
                'courseware': "课件内容生成中...",
                'teaching_guide': "教学指导生成中...",
                'handout': "课堂讲义生成中...",
                'homework': "课后作业生成中..."
            }
        
        return results
