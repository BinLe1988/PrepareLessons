class OutlineAgent:
    def __init__(self, client):
        self.client = client
    
    def generate_outline(self, prompt):
        response = self.client.chat.completions.create(
            model="deepseek-reasoner",
            messages=[
                {"role": "system", "content": "你是Python编程教学专家，请简洁回答。"},
                {"role": "user", "content": f"为中学生设计Python课程大纲：{prompt}"}
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
