const http = require('http')
const fs = require('fs')
const path = require('path')

const comments = ['能看到这里，你真的很厉害，不要放弃啊']
const page = path.join(__dirname, '../HTML/comments.html')

function sendJSON(res, status, data) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' })
  res.end(JSON.stringify(data))
}

const server = http.createServer((req, res) => {
  console.log(req.method, req.url)
  if (req.method === 'GET' && req.url === '/') {
    fs.readFile(page, (err, html) => {
      if (err) return sendJSON(res, 500, { message: '页面读取失败' })
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' })
      res.end(html)
    })
    return
  }

  if (req.url !== '/comments') return sendJSON(res, 404, { message: '找不到资源' })
  if (req.method === 'GET') return sendJSON(res, 200, comments)
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'GET, POST')
    return sendJSON(res, 405, { message: '该接口只接受 GET 和 POST' })
  }

  let body = ''
  req.setEncoding('utf8')
  req.on('data', chunk => {
    if (body.length <= 4096) body += chunk
  })
  req.on('end', () => {
    if (body.length > 4096) return sendJSON(res, 413, { message: '请求体过大' })
    let data
    try {
      data = JSON.parse(body)
    } catch {
      return sendJSON(res, 400, { message: '请求体需要使用 JSON 格式' })
    }
    const text = typeof data?.text === 'string' ? data.text.trim() : ''
    if (!text || text.length > 200) {
      return sendJSON(res, 400, { message: '请输入 1 至 200 个字符' })
    }
    comments.push(text)
    sendJSON(res, 201, { text })
  })
})

server.listen(8081, '127.0.0.1', () => {
  console.log('打开 http://127.0.0.1:8081/ 查看留言板')
})
