# 2-2 创建 Web 服务

上一节我们用端口号找到正在运行的服务。这一节接着看浏览器访问 `/` 后，Node.js 怎样找到磁盘上的 HTML 文件，再把页面发回浏览器。下面沿用课程代码中的 `require()` 和回调函数写法。
## 1. fs 模块

#### 1.1 加载 fs 模块

`fs` 是 Node.js 内置的文件系统模块。在 JS 文件开头用 `require('fs')` 加载模块对象。

```js
const fs = require('fs')
```

#### 1.2 读取文件

`fs.readFile()` 用于异步读取文件。文件读取结束后，Node.js 会调用回调函数。需要使用文件内容的代码写在回调里。

```js
// filePath 填要读取的文件路径，第 2 节会生成这个值。
fs.readFile('filePath', 'utf8', (err, data) => {
  if (err) {
    console.error(err.message)
    return
  }
  else{
    //也可以设置成功的回调函数
  }
})
```

| 参数 | 在模板中的作用 |
| --- | --- |
| `filePath` | 指向磁盘上的目标文件 |
| `'utf8'` | 按 UTF-8 读取文本，回调收到的 `data` 可以直接作为字符串使用 |
| `err` | 读取失败时包含错误信息，成功时为 `null` |
| `data` | 读取成功后的文件内容 |

也可以省略编码格式，对照 `web.js` 时会看到 `data.toString()`。那里的 `readFile()` 省略了编码，返回的是 `Buffer`（字节数据，16进制），所以在发送 HTML 使用`data.toString()`转换为字符串。

#### 1.3 写入文件

`fs.writeFile()` 用于把文本写入指定文件。`filePath` 填目标文件路径，`content` 填要保存的文本。

```js
fs.writeFile('filePath', content, 'utf8', (err) => {
  if (err) {
    console.error(err.message)
    return
  }
  //回调函数
})
```

`writeFile()` 在目标目录已存在时可以新建文件，如果文件已经存在，会覆盖原内容。本课的 `web.js` 只需加载 `fs`，再按 1.2 节的模板读取页面。

## 2. path 模块
Node.js中的相对路径是相对于终端所在路径，所以在不同目录运行时会找不到路径。只能使用绝对路径。
可以使用 `__dirname` 取得当前 JS 文件所在目录，再用 `path.join()` 拼上页面文件名。

### 2.1 加载 path 模块

```js
const path = require('path')//加载path模块
```

### 2.2 拼接文件路径

**定位同目录页面的模板**

```js
const pageFile = 'check_time.html'
```

`web.js` 位于 `sources/js`，用这个模板得到的 `filePath` 就指向`check_time.html`。即使从课程根目录执行 `node sources/js/web.js`，查找页面的起点仍是 `web.js` 所在目录。如果页面放在子目录，就在文件名前加一段目录名，写成 `path.join(__dirname, '子目录名', pageFile)`。

```js
// 本课页面位于 sources/HTML，拼接在一起就得到js文件夹下../HTML/check_time.html
const filePath = path.join(__dirname, '..', 'HTML', pageFile)
```

## 3. 创建服务
创建web服务，并响应内容给浏览器
#### 3.1加载http模块，创建web服务对象
`http.createServer()` 创建服务
```js
const http = require('http')
// 创建web服务
const server = http.createServer()
```
#### 3.2监听request请求事件，设置响应头和响应体
```js
sever.on('request',(req,res)=>{
  res.setHeader('Content-Type','响应内容')
  res.end('欢迎使用web服务')  
})
```
#### 3.3配置端口号并启动web服务
```js
server.listen(端口号，()=>{
  console.log('创建成功！')
})
```
然后就只需要在浏览器访问[http://local:端口号](http://local:端口号)即可

这里只是因为学习了nodejs所以顺便学一学服务器的创建，但是js毕竟只是轻量级的语言，只是适用于简单的后端交互。每个语言有自己的适用场景，对于复杂化的后端，更推荐使用java或者python。不过重在理解原理，web的创建一通具通，不要死记硬背。

这里为大家准备了一个完整示例[参考代码 web.js](sources/js/web.js)，运行看看效果。

