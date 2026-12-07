const http = require('http')
const fs = require("fs")
const path = require('path')
// 创建web服务
const server = http.createServer()
server.on('request', (req, res) => {
  // 使用req.url获取资源路径,同时兼容根路径和相对路径
  if (req.url === '/check_time.html' || req.url === '/') {
    // 读取html资源并返回给请求方
    fs.readFile(path.join(__dirname, '..', 'HTML', 'check_time.html'), (err, data) => {
      if (err) console.log(err)
      else {
        res.setHeader('Content-Type', 'text/html;charset=utf-8')
        res.end(data.toString())
      }
    })
  }
  // 其他路径返回不存在
  else {
    res.setHeader('Content-Type', 'text/html;charset=utf-8')
    res.end('你要访问的资源路径不存在')
  }
})
// 配置端口号并启动web服务
server.listen(8080, () => {
  console.log('web服务创建成功')
  console.log('请在浏览器中访问 http://localhost:8080/check_time.html')
})