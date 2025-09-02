from pptx import Presentation
from pptx.util import Inches
import os
import uuid

def generate_ppt(lesson_data, lesson_id=None):
    """生成PPT文件"""
    prs = Presentation()
    
    # 标题页
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = lesson_data.get('title', '课程标题')
    subtitle.text = lesson_data.get('subtitle', '课程副标题')
    
    # 课程大纲页
    if 'outline' in lesson_data:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        title = slide.shapes.title
        content = slide.placeholders[1]
        
        title.text = "课程大纲"
        content.text = lesson_data['outline']
    
    # 课件内容页
    if 'courseware' in lesson_data:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        title = slide.shapes.title
        content = slide.placeholders[1]
        
        title.text = "课件内容"
        content.text = lesson_data['courseware']
    
    # 生成文件名和路径
    filename = f"lesson_{lesson_id or uuid.uuid4().hex[:8]}.pptx"
    downloads_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'static', 'downloads'))
    filepath = os.path.join(downloads_dir, filename)
    
    # 确保目录存在
    os.makedirs(downloads_dir, exist_ok=True)
    
    # 保存文件
    prs.save(filepath)
    print(f"PPT已保存到: {filepath}")
    
    return filename
