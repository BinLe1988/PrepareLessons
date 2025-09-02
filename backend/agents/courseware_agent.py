import os

class CoursewareAgent:
    def __init__(self, client):
        self.client = client
    
    def create_courseware(self, prompt, outline):
        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是课件制作专家，需要为Python编程课程创建课件内容。"},
                    {"role": "user", "content": f"""
                    原始需求：{prompt}
                    课程大纲：{outline}
                    
                    请生成PPT大纲和关键内容。
                    """}
                ],
                temperature=0.7,
                timeout=60
            )
            
            content = response.choices[0].message.content
            self._create_files(content)
            return content
            
        except Exception as e:
            print(f"CoursewareAgent错误: {e}")
            return f"课件生成失败: {str(e)}"
    
    def _create_files(self, content):
        try:
            courseware_dir = os.path.join(os.path.dirname(__file__), '..', 'courseware')
            os.makedirs(courseware_dir, exist_ok=True)
            with open(os.path.join(courseware_dir, 'content.txt'), 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception as e:
            print(f"文件创建失败: {e}")
