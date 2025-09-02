from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from agents.multi_agent_system import MultiAgentSystem
from database import save_lesson
from ppt_generator import generate_ppt
import json
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# 检查环境变量
if not os.getenv('DEEPSEEK_API_KEY'):
    print("警告: 未设置 DEEPSEEK_API_KEY 环境变量")

try:
    multi_agent = MultiAgentSystem()
    print("MultiAgentSystem 初始化成功")
except Exception as e:
    print(f"MultiAgentSystem 初始化失败: {e}")
    multi_agent = None

@app.route('/api/prepare-lesson', methods=['POST'])
def prepare_lesson():
    try:
        print("收到备课请求")
        data = request.json
        prompt = data.get('prompt', '')
        print(f"提示词: {prompt}")
        
        if not multi_agent:
            return jsonify({"error": "系统未正确初始化"}), 500
        
        if not prompt:
            return jsonify({"error": "请输入备课需求"}), 400
            
        print("开始执行备课...")
        result = multi_agent.execute_lesson_preparation(prompt)
        
        # 保存到数据库
        lesson_id = save_lesson(prompt, result)
        if lesson_id:
            result['lesson_id'] = lesson_id
            print(f"备课结果已保存，ID: {lesson_id}")
        
        # 生成PPT文件
        try:
            ppt_filename = generate_ppt(result, lesson_id)
            result['ppt_download_url'] = f"/api/download/{ppt_filename}"
            print(f"PPT文件已生成: {ppt_filename}")
        except Exception as e:
            print(f"PPT生成失败: {e}")
        
        print("备课完成")
        return jsonify(result)
        
    except Exception as e:
        print(f"备课过程出错: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/download/<filename>', methods=['GET'])
def download_file(filename):
    try:
        # 使用绝对路径
        filepath = os.path.abspath(os.path.join('static', 'downloads', filename))
        downloads_dir = os.path.abspath(os.path.join('static', 'downloads'))
        
        # 安全检查：确保文件在downloads目录内
        if not filepath.startswith(downloads_dir):
            return jsonify({"error": "非法文件路径"}), 400
            
        if os.path.exists(filepath):
            print(f"下载文件: {filepath}")
            return send_file(filepath, as_attachment=True, download_name=filename)
        else:
            print(f"文件不存在: {filepath}")
            return jsonify({"error": "文件不存在"}), 404
    except Exception as e:
        print(f"下载错误: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/files', methods=['GET'])
def list_files():
    try:
        downloads_dir = os.path.abspath(os.path.join('static', 'downloads'))
        files = []
        if os.path.exists(downloads_dir):
            for filename in os.listdir(downloads_dir):
                filepath = os.path.join(downloads_dir, filename)
                if os.path.isfile(filepath):
                    files.append({
                        'name': filename,
                        'size': os.path.getsize(filepath),
                        'path': filepath
                    })
        return jsonify({'files': files, 'downloads_dir': downloads_dir})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        "status": "ok", 
        "deepseek_key_set": bool(os.getenv('DEEPSEEK_API_KEY')),
        "multi_agent_ready": multi_agent is not None,
        "mysql_configured": all([
            os.getenv('MYSQL_HOST'),
            os.getenv('MYSQL_USER'),
            os.getenv('MYSQL_DATABASE')
        ])
    })

if __name__ == '__main__':
    print("启动Flask服务器...")
    app.run(debug=True, port=5000)
