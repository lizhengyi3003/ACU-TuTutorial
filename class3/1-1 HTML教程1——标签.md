# HTML教程
#### HTML超文本标记语言（HyperText Markup Language，简称：HTML）是一种用于创建网页的标准标记语言。
html文件的后缀名一般为.html和.htm（两者无本质差异，感兴趣的可以自己去查一下缘由）
***
## HTML基本骨架——标签（元素）
&nbsp;&nbsp;一个网页的html文件大体上就是由不同的标签组成，这些标签可以视作一种容器用于存放内容。每个“容器”会有不同的属性，各司其职，标签中存放的内容也就会呈现出不同的效果，或者标签本身就是一种内容。（叠甲：只是学长自己的理解哈）

1. 下面展示最基础的标签
+ `<html>`表示整个网页
+ `<head>`网页的头部
+ `<body>`网页的主体
+ `<title>`网页的标题

2. 标签分类（此处标签仅作展示，可以后面再来说作用）
+ 双标签：例如`<p>这里面可以放东西</p>`，这里就是一个双标签，尾标签作为结束标志会多一个斜杠
+ 单标签：`<input>`这就是一个单标签

3. 创建一个网页
   在先前的课程中已经准备好了前端需要的相关环境吗？我们使用vscode,这里我们使用快捷方式,通过！填充一个空白网页![alt text](sources/img/image.png)
   然后就会创建出下面的一段代码
```html
   <!DOCTYPE html>
<html lang="en">   --这是html标签开始
<head>//这是head标签开始
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>这是标题标签</title>
</head> --这是head标签结束
<body>   --这是body标签
</body>
</html> --这是html标签结束
```
  资源放到这里了[sources/html/test.html](sources/html/test.html)
  标签具体作用可以看这里https://www.runoob.com/html/html-headings.html （比我讲的好）

如何快速的预览静态网页代码的效果呢，这里有两个实用的工具:
live server和open in browser（live server可能会因为安全协议无法获取绝对路径资源）
安装教程：https://www.runoob.com/html/html-editors.html
