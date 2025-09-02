class HomeworkAgent:
    def __init__(self, client):
        self.client = client
    
    def create_homework(self, prompt, outline):
        response = self.client.chat.completions.create(
            model="deepseek-reasoner",
            messages=[
                {"role": "system", "content": "你是课后作业设计专家，为中学生Python编程课程设计详细的作业内容。"},
                {"role": "user", "content": f"""
                原始需求：{prompt}
                课程大纲：{outline}
                
                请设计详细的课后作业，必须包含以下结构：
                
                ## 作业题目
                
                ### 基础练习题（3-5题）
                [每题包含：题目描述、输入输出示例、代码框架]
                
                ### 进阶挑战题（1-2题）
                [每题包含：题目描述、解题思路提示、输入输出示例]
                
                ### 实践项目（1个）
                [项目描述、功能要求、实现步骤]
                
                ## 评分标准
                
                ### 基础练习题评分（60分）
                - 题目1：[具体评分点] (12分)
                - 题目2：[具体评分点] (12分)
                - 题目3：[具体评分点] (12分)
                - 题目4：[具体评分点] (12分)
                - 题目5：[具体评分点] (12分)
                
                ### 进阶挑战题评分（25分）
                - 挑战题1：[具体评分点] (15分)
                - 挑战题2：[具体评分点] (10分)
                
                ### 实践项目评分（15分）
                - 功能完整性：[评分标准] (8分)
                - 代码质量：[评分标准] (4分)
                - 创新性：[评分标准] (3分)
                
                ## 参考答案
                [提供关键题目的参考代码和解题思路]
                
                要求：题目具体明确，评分标准详细可操作，适合中学生水平。
                """}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
