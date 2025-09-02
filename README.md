# PrepareLessons
基于AI Agent的智能备课系统

## 功能特性
- 多Agent协作备课：课程大纲、课件制作、教学指导、讲义生成、作业设计
- 专为中学生Python编程教学设计
- 支持生成Word、PPT、Excel、Python文件等多种课件格式

## 技术架构
- 前端：Next.js
- 后端：Python Flask
- 数据库：MySQL
- AI框架：LangChain

## 快速启动

### 后端启动
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # 配置API密钥
python app.py
```

### 前端启动
```bash
cd frontend
npm install
npm run dev
```

### 数据库初始化
```bash
mysql -u root -p < database/schema.sql
```
