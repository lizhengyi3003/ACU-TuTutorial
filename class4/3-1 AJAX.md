# AJAX
AJAX（阿贾克斯）是异步的JavaScript和XML（Asynchronous JavaScript And XML）,使用XMLHttpRequest对象与服务器进行交互。（也可以使用fetch等现代方法）

看了这段描述是不是一头雾水？（地铁老人手机.jpg）

我们下面来一步一步拆解。

***
## 1.AJAX了解
#### 1.1AJAX用来做什么？
AJAX 是一种用于创建快速动态网页的技术。

通过在后台与服务器进行少量数据交换，AJAX 可以使网页实现异步更新。这意味着可以在不重新加载整个网页的情况下，对网页的某部分进行更新。

例如，在搜索框输入内容后会出现一些待选选项。如下图，
![alt text](sources/img/ajax.png)

#### 1.2异步
异步（Asynchronous, async）是与同步（Synchronous, sync）相对的概念。

在我们学习的传统单线程编程中，程序的运行是同步的（同步不意味着所有步骤同时运行，而是指步骤在一个控制流序列中按顺序执行）。而异步的概念则是不保证同步的概念，也就是说，一个异步过程的执行将不再与原有的序列有顺序关系。比如之前学到的定时器。

简单来理解就是：同步按你的代码顺序执行，异步不按照代码顺序执行，异步的执行效率更高。

例，下面是两种不同类型的服务器接口的差别：
1. 同步请求在等待DB（数据库）的响应时，整段线程就被堵死了
  （一直没有响应就一直堵着不往下运行）
![alt text](sources/img/同步.png)
2. 异步请求在等待DB响应时，不会阻塞线程，比如另外一个请求可以继续执行
![alt text](sources/img/异步.png)

那么AJAX也是同理，它每次更新信息的的时候不会把整个网页卡住来刷新，而是等拿到信息后直接更新到前端.
而它是使用异步的js代码实现的，所以是`AJ`——`Asynchronous JavaScript`

#### 1.3 XML
XML指可扩展标记语言（eXtensible Markup Language）。相较于HTML被设计用来显示数据，XML被设计用来传输和存储数据。

下面实例是 Jani 写给 Tove 的便签，存储为 XML，它标记了信息的结构，我们就能很清晰地区分这段信息的不同部分：
```xml
<note><!-- 这是note -->
<to>Tove</to><!-- 给谁 -->
<from>Jani</from><!-- 来自谁 -->
<heading>Reminder</heading><!-- 开头 -->
<body>Don't forget me this weekend!</body><!-- 内容 -->
</note>
```
相较于更轻量级的JSON（js的对象表示），XML是重量级，适合严格的数据校验和复杂的文档处理等，符合企业级需求，这里我们不过多深入。

事实上，虽然叫`ajax`，但是往往传的是`JSON`数据，只是因为当时起名字的时候`xml`比较火（都叫习惯了懒得改了）

#### 1.4 JSON
JSON是指JavaScrip对象表示法（JavaScript Object Notation），他是轻量级的文本数据交互格式
下面的示例是我们之前用过的`packag.js`,他也可以通过`name`:`value`的方式来标注信息的不同部分。
```json
{
  "name": "js",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs"
}
```
对于现在的`AJAX`工作流来说，`xml`实际上已经很少用到了，大多是采用`XMLHTTPRequest`(`XHR`)向后端发起请求（或者使用更加现代的`axios`或者`fetchAPI`），后端一般回传`JSON`字符串的数据（外面多套了层引号），前端拿到数据集后，使用`JSON.parse()`方法去除引号将其转换为对象，然后直接更新到DOM上。

## 2.URL统一资源定位符
`URL`是指统一资源定位符（Uniform Resource Locator），俗称网址，表示为互联网上的资源，如网页或者 FTP 地址。
`URL`的一般格式是
```url
协议://域名/资源路径
```
#### URL查询参数
查询参数是提供给服务器的额外信息，让服务器精准定位指定的数据然后返回，形式一般是跟在网址`？`符号后
```
http://xxx.com/xxx/xxx?参数1=值1&参数2=值2...
``` 
例如下面这一段
https://www.bilibili.com/video/BV1GJ411x7h7/?share_source=copy_web&vd_source=72bd2c6dff858dd83a66a4e36ce7af87

## 3.HTTP请求方法
URL告诉服务器我们要访问哪个资源。**请求方法**则告诉服务器，我们希望对这个资源做什么。
比如，打开评论区时，浏览器可以用 `GET /comments` 获取评论列表；点击“发表评论”时，可以用 `POST /comments` 把新评论提交给服务器。两次请求的路径相同，服务器可以通过请求方法区分这两个操作。

#### 3.1 常见的请求方法

| 请求方法 | 用途 | 以评论区为例 |
| --- | --- | --- |
| `GET` | 获取资源 | 查看评论列表 |
| `POST` | 提交数据，由服务器处理 | 发表一条评论 |
| `PUT` | 用提交的完整内容替换目标资源，也可在指定地址创建资源 | 整体替换指定评论 |
| `PATCH` | 更新资源的部分内容 | 只修改评论正文 |
| `DELETE` | 删除资源 | 删除指定评论 |

其实常用的就只有`GET` 和 `POST`，其他的了解就好。
如果只想看某一页评论，可以把页码写在 URL 的查询参数里，比如 `GET /comments?page=2`。
发表评论时，可以把正文放进**请求体**，也就是请求中用来携带数据的部分。每个接口支持哪些方法和参数，由服务端决定。

#### 3.2 GET 和 POST

用 2-2 的 `sources/js/web.js` 做个实验。它已经能返回 `check_time.html` 页面了，我们再加一个接收评论的入口。在 `server.on('request', (req, res) => {` 的下一行插入下面的代码，放在原有的路径判断前面：

```js
console.log(req.method, req.url)

if (req.method === 'POST' && req.url === '/comments') {
  res.setHeader('Content-Type', 'text/plain; charset=utf-8')
  res.end('已收到评论')
  return
}
```

保存文件，在 `sources/js` 目录运行 `node web.js`。（如果上节课的服务还在运行，先按 `Ctrl+C` 停止，再启动）保持这个窗口打开，另开一个 PowerShell 窗口，用 `curl.exe` 向本地服务发送请求。

**第一次，获取页面。** 只给 `curl.exe` 一个网址，它默认发送 `GET` 请求：

```powershell
curl.exe http://localhost:8080/check_time.html
```

发请求的窗口会显示页面的 HTML 源码，运行 Node 的窗口会打印 `GET /check_time.html`。

**第二次，提交评论。** `-d` 把 `text=hello` 放进请求体，这时 `curl.exe` 默认发送 `POST` 请求：

```powershell
curl.exe -d "text=hello" http://localhost:8080/comments
```

发请求的窗口会显示“已收到评论”，运行 Node 的窗口会打印 `POST /comments`。
这行日志只打印了方法和路径，所以看不到请求体里的 `text=hello`。这里的接口只回复一条确认消息，评论暂时没有保存。

碍于篇幅，这里只简单介绍一下HTTP的请求方法，然而HTTP还有很多内容都值得我们去学习。

刚才我们在终端里指定了要访问的网址和请求方法。下一节换到浏览器，可以用JavaScript 的 `XMLHttpRequest` 发出同样的请求。

## 4.XMLHttpRequest对象（XHR，小黄人）
XHR是浏览器提供的一个js对象，专门用在后台与服务器交换数据。

所有现代浏览器（IE7+、Edge、Firefox、Chrome、Safari 以及 Opera）均内建 XMLHttpRequest 对象。

虽然名字里面带XML，但是实际上XHR可以处理任何类型的数据（包括JSON，HTML，text，buffer）

XHR最大的特点正如先前所说，**异步**和**局部刷新**
#### 4.1 创建XHR对象
因为浏览器已经为我们提供了XHR对象，这里我们只用实例化就好
```js
const xhr = new XMLHttpRequest()
//这里用到了构造函数，可以理解为一个现成的模板拓印到xhr对象里面
```
#### 4.2 发送请求（拿到数据）
如需将请求发送到服务器，我们使用`XMLHttpRequest`对象的`open()`和`send()`方法。
1. xhr实例对象使用`open()`方法配置请求方法和请求文件在服务器的url地址
   ```js
   xhr.open('请求方法','url',是否异步)
   //第三个参数true异步，false同步，可以省略，默认true
   ```
2. xhr实例对象使用`send()`方法来发送请求
   ```js
   xhr.send()
   ```
3. 接收数据
  + 当设置为同步（即参数为false）时，`send()`方法会卡住整个浏览器，直到响应返回为止。（不推荐，很多浏览器已经弃用了）
  + 当设置为异步（即参数为true）时，`send()`方法调用后就会立即返回，所以我们要提前准备事件监听来接收返回信息。
     ```js
     xhr.addEventListener('loadend',()=>{//监听loadend事件
     const data=JSON.parse(xhr.response)//上面1.4提到的，返回JSON的字符串,要转换为JSON
     //......其他对返回数据data的操作
     })
    ```
注意：事件监听一定要在`send`之前提前设置，不然若是返回太快了会来不及。
所以**完整流程是:1 => 3 => 2**
#### 4.3 提交数据
上面讲的是如何拿到数据，接下来说说如何把数据从前端提交到后端。
1. 创建xhr对象并添加事件监听（与上面一致）
    ```js
    const xhr = new XMLHttpRequest()
    xhr.open('请求方法','url')//第三个参数可以直接省略,请求方法一般用POST
    
    xhr.addEventListener('loadend',()=>{
     const data=JSON.parse(xhr.response)
     //......其他对返回数据data的操作
     })
    ```
2. 设置请求头，告诉服务器要提交的数据类型（这里就用JSON）
   ```js
   xhr.setRequestHeader('Content-Type','application/json')
   ```
3. 准备要提交的数据
   ```js
   const data对象 ={
    参数1:'值1'
    参数2:'值2'
    参数3:'值3'
    //......
    //这里只是图省事拿现成的，实际项目开发中会更复杂
   }
   const 字符串 = JSON.stringfy(data对象)//类型反向转回去
   ```
4. 发起请求
   ```js
   xhr.send()
   ```
## 总结
那么这就是ajax的学习，事实上我们所学的东西还只是冰山一角，革命尚未成功，同志仍需努力，对于前后端交互板块的深入学习，承接这节所学，还可以有下面的方向
1. axios：对AJAX的封装而来，相当于XHR的升级版
2. fetch API：另一条路子，它允许你通过 JavaScript 异步地请求资源，而不需要使用传统的 XMLHttpRequest 对象。
3. HTTP协议：什么是响应头，什么是状态码，一套交互的规则
下一节将为大家带来一个简单的实践