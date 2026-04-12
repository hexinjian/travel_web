-- data.sql 文件的用途：
-- 向数据库表中插入初始数据，用于系统初始化和测试
-- 通常在schema.sql执行后运行

-- 插入初始用户数据
INSERT INTO `users` (`username`, `email`, `password`) VALUES
('admin', 'admin@example.com', 'password123'),
('user1', 'user1@example.com', 'password123'),
('user2', 'user2@example.com', 'password123');

-- 插入初始项目数据
INSERT INTO `projects` (`name`, `description`, `user_id`, `status`) VALUES
('项目管理系统', '用于管理项目和任务的系统', 1, 'active'),
('个人网站开发', '开发个人博客网站', 2, 'active'),
('移动应用开发', '开发一款移动应用', 3, 'inactive');

-- 插入初始任务数据
INSERT INTO `tasks` (`title`, `description`, `project_id`, `status`, `priority`, `due_date`) VALUES
('需求分析', '分析项目需求并生成文档', 1, 'in_progress', 'high', '2026-04-15'),
('数据库设计', '设计数据库表结构', 1, 'todo', 'high', '2026-04-20'),
('前端开发', '开发前端界面', 1, 'todo', 'medium', '2026-04-25'),
('后端开发', '开发后端API', 1, 'todo', 'medium', '2026-04-30'),
('测试', '进行系统测试', 1, 'todo', 'medium', '2026-05-05'),
('部署', '部署系统到生产环境', 1, 'todo', 'low', '2026-05-10'),
('设计网站架构', '设计网站的整体架构', 2, 'todo', 'high', '2026-04-20'),
('开发首页', '开发网站首页', 2, 'todo', 'medium', '2026-04-25'),
('开发文章页面', '开发文章列表和详情页面', 2, 'todo', 'medium', '2026-04-30'),
('开发后台管理', '开发后台管理系统', 2, 'todo', 'low', '2026-05-05');
