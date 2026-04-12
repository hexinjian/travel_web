// db.js 文件的用途：
// 配置数据库连接，提供数据库操作的基本功能
// 用于在应用程序中连接和操作数据库

// 导入MySQL模块
const mysql = require('mysql2');

// 创建数据库连接池
const pool = mysql.createPool({
  host: 'localhost', // 数据库主机地址
  user: 'root', // 数据库用户名
  password: 'password', // 数据库密码
  database: 'project_management', // 数据库名称
  waitForConnections: true,
  connectionLimit: 10,
  queueLimit: 0
});

// 导出连接池
module.exports = pool;

// 示例：执行SQL查询的函数
/*
使用示例：
const db = require('./db');

db.query('SELECT * FROM users', (err, results) => {
  if (err) {
    console.error(err);
    return;
  }
  console.log(results);
});
*/
