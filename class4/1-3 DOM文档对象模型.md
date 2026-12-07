# DOM 文档对象模型

DOM（Document Object Model）译为文档对象模型，是浏览器提供的、用于访问和操作 HTML 或 XML 文档的编程接口。在网页开发中，JavaScript 可以通过 DOM 获取页面中的元素，修改它们的内容和样式，也可以响应用户的点击等操作。

浏览器读取 HTML 后，会根据文档的层级关系生成一棵 DOM 树，如下图所示。

<img src="sources/img/dom.jpg" width="500" alt="HTML 文档的 DOM 树示意图">

DOM 树由节点组成。以 `<p class="tip">段落标签</p>` 为例，可以区分几种常见的节点：

+ 整个 HTML 文档是一个**文档节点**。
+ 每个 HTML 元素都是一个**元素节点**，例如这里的 `<p>` 元素。
+ 元素里的文字是**文本节点**，例如“段落标签”就是 `<p>` 的子节点。
+ HTML 注释对应**注释节点**。

元素还可以带有属性，例如上面 `<p>` 的 `class` 属性。DOM 也可以用**属性节点**表示属性，但属性归属于元素，不算作它的子节点。

#### DOM 对象

浏览器把这些节点表示为 JavaScript 可以访问的对象。以刚才的 `<p>` 为例，获取它对应的元素对象后，就可以通过对象的属性读取或修改这个段落：

1. `innerText` 可以读取或修改段落显示的文字。
2. `className` 对应 HTML 中的 `class` 属性，修改它可以改变段落使用的类名。

***

<br>

## 1. 获取 DOM 元素

要获取某个元素对象，可以从 `document` 入手。`document` 是浏览器提供的对象，代表当前网页的文档节点。之前学过的 `document.write()` 调用了文档对象的写入方法，这里用文档对象的查询方法获取元素。

#### 1.1 通过 CSS 选择器获取 DOM 元素

下面是两种常用写法。模板中的 `对象` 和 `array` 是变量名，`'CSS选择器'` 可以是 `'#id名'`、`'标签名'` 或`'.类名'`等。

**（1）获取第一个匹配的元素**

```js
const 对象 = document.querySelector('CSS选择器')
//考虑到其不变特性，一般推荐使用const
```

返回值是匹配到的第一个元素对象，可以用变量保存。没有匹配的元素时，返回 `null`。

**（2）获取全部匹配的元素**

```js
const array = document.querySelectorAll('CSS选择器')
```

返回值是包含全部匹配元素的 `NodeList`集合（伪数组）。只匹配到一个元素时，返回的仍是该集合；没有匹配时，集合的长度为 `0`。

#### 1.2 伪数组

上面的 `array` 是类数组对象，也叫**伪数组**（本质对象）。

1. 可以按照索引访问，索引从 `0` 开始。
2. 拥有 `length` 属性，表示集合中的元素个数。
3. `NodeList` 提供 `forEach()`，可以逐个访问元素。但是数组的 `push()`、`pop()`、`map()` 等方法均**不能**直接使用。

```js
array[0]      // 取出第一个元素
array.length  // 获取元素个数
```

#### 1.3 获取 DOM 元素的其他方式

**（1）根据 ID 获取元素**

```js
document.getElementById('标签id')
```

**（2）根据标签名获取该标签的全部元素**

```js
document.getElementsByTagName('标签名')
```

**（3）根据类名获取带有该类名的全部元素**

```js
document.getElementsByClassName('类名')
```

这三种方法直接填写名称。例如，查找 `class="tip"` 的元素时，`querySelectorAll()` 填 `'.tip'`，`getElementsByClassName()` 填 `'tip'`。更加推荐使用`querySelector`。

<br>

## 2.操作元素内容

上面用 `querySelector()` 获取了元素。下面的 `对象` 正就是获取到的元素对象。给它的 `innerText` 或 `innerHTML` 赋值，都可以替换元素原有的内容。

#### 2.1 使用 innerText 设置文本内容

**模板代码**

```js
对象.innerText = '新内容'
```

`innerText` 会把赋给它的字符串作为纯文本显示，包括字符串里的尖括号。可以用它来更新标题、段落或提示文字。

**示例**　在页面中放入一个提示段落，再用脚本修改它：

```html
<p class="tip">等待通知</p>
<script>
  const tip = document.querySelector('.tip')
  tip.innerText = '报名状态：<strong>已开放</strong>'
</script>
```
[查看源码第 11–18 行](./sources/HTML/DOM操作.html#L11-L18)
页面显示 `报名状态：<strong>已开放</strong>`，其中 `<strong>` 和 `</strong>` 都是可见文字。

#### 2.2 使用 innerHTML 设置 HTML 内容

**模板代码**

```js
对象.innerHTML = '新内容'
```

`innerHTML` 会把字符串作为 HTML 解析。内容中有多个标签时，可以用反引号（`` ` ``）包住模板字符串，分行书写。

**示例**　把上个示例中的 `tip.innerText = ...` 一行替换为：

```js
tip.innerHTML = `报名状态：<strong>已开放</strong>`
```

页面显示为「报名状态：**已开放**」。浏览器在段落里创建了一个 `strong` 元素，因此“已开放”按浏览器默认样式加粗显示。
下面是代码在浏览器中的效果：
![alt text](sources/img/innerText&HTML.png)
可以见到两个p标签在被修改后并不相同
<br>

## 3.操作元素属性

上一节修改了元素里的文字。这一节继续使用已经获取到的元素对象，修改链接地址、显示样式和表单状态。每个模板中的 `对象` 都代表要操作的元素。

#### 3.1 操作 HTML 属性

**模板代码**

```js
对象.属性 = 值
```

对于 `href`、`src`、`title` 等常见 HTML 属性，可以通过元素对象上的对应属性读取或修改它们的值。

**示例**　修改链接的 `href`，让“查看详情”跳转到报名表单：

```html
<a class="detail" href="#intro">查看详情</a>
<p id="intro">工作室招新介绍</p>
<form id="signup">报名表单</form>
<script>
  const link = document.querySelector('.detail')
  link.href = '#signup'
</script>
```

运行后，链接文字仍是“查看详情”，点击它会定位到 `id="signup"` 的表单。

#### 3.2 操作 CSS 属性

**模板代码**

```js
对象.style.属性 = 值
```

通过 `style` 可以设置元素的行内样式。
**注意！！！CSS 属性名中有短横线时，自动转换小驼峰写法**。例如 `font-size` 写成 `fontSize`。
字号等需要单位的值要写成字符串，例如 `'20px'`。

**示例**　把报名提示改成绿色，并将字号设为 20 像素（[查看源码第 20–25 行](./sources/HTML/DOM操作.html#L20-L25)）：

```html
<p class="tip">报名已开放</p>
<script>
  const tip = document.querySelector('.tip')
  tip.style.color = 'green'
  tip.style.fontSize = '20px'
</script>
```

#### 3.3 修改类名

也可以先在 CSS 中写好样式，再通过修改类名应用样式。例如，用 `active` 类标记当前选中的按钮。

**模板代码**

```js
对象.className = '新类名'          // 1. 替换整个 class 值
对象.classList.add('类名')         // 2. 追加指定类名，保留其他类名
对象.classList.remove('类名')      // 3. 删除指定类名，保留其他类名
对象.classList.toggle('类名')      // 4. 切换指定类名：有则删除，无则追加
```

**示例**　下面的按钮通过 `tab` 类设置内边距，选中时再加上 `active` 类：

```html
<style>
  .tab { padding: 6px 12px; }
  .active { background-color: navy; color: white; }
</style>
<button class="tab">报名须知</button>
<script>
  const tab = document.querySelector('.tab')
  tab.classList.add('active')
</script>
```
[查看源码第 27–41 行](./sources/HTML/DOM操作.html#L27-L41)
运行后，按钮的类名是 `tab active`，既有内边距，又显示为深蓝底白字。可以用下面任意一行**替换示例中的最后一行 JavaScript**，分别观察效果：

| 替换代码                         | 从初始 `class="tab"` 开始的效果                           |
| -------------------------------- | --------------------------------------------------------- |
| `tab.className = 'active'`       | 类名变为 `active`，按钮失去 `.tab` 设置的内边距           |
| `tab.classList.remove('tab')`    | 移除 `tab`，按钮恢复浏览器默认样式                        |
| `tab.classList.toggle('active')` | 第一次执行时添加 `active`；再执行一次，按钮恢复原来的颜色 |

#### 3.4 操作表单属性

**（1）修改输入框的值和类型**

```js
对象.value = 值
对象.type = 值
```

`value` 表示输入框的当前值，`type` 决定输入框的类型。例如，把文本框的 `type` 改为 `'password'`，输入内容就会以掩码显示。

```html
<input id="code" type="text">
<script>
  const code = document.querySelector('#code')
  code.value = '123456'
  code.type = 'password'
</script>
```

**（2）用布尔值修改表单状态**

```js
对象.disabled = true   // 禁用控件；设为 false 可解除禁用
对象.checked = true    // 勾选复选框或单选框；设为 false 可取消选中
对象.selected = true   // 选中某个 option 选项
```

这些属性要根据元素类型使用。例如，复选框用 `checked` 表示是否勾选，按钮用 `disabled` 表示是否禁用。赋值时使用布尔值 `true` 或 `false`，不加引号。

```html
<label><input id="agree" type="checkbox">已阅读报名须知</label>
<button id="submitBtn" disabled>提交报名</button>
<script>
  const agree = document.querySelector('#agree')
  const submitBtn = document.querySelector('#submitBtn')
  agree.checked = true
  submitBtn.disabled = false
</script>
```
[查看源码第 43–50 行](./sources/HTML/DOM操作.html#L43-L50)
运行后，复选框显示为已勾选，原本可点击的按钮变为禁用。

<br>

## 4.自定义属性

上面用 `disabled` 控制按钮能否点击。如果还想让按钮记录它对应的**课程编号**，可以给它添加 `data-*` 自定义属性，之后再用 JavaScript 读取。

#### 4.1 在 HTML 中添加自定义属性

**模板代码**

```html
<标签名 data-属性名="属性值">内容</标签名>
```

把 `标签名` 换成实际标签，`data-` 后面写要保存的数据名称。名称由多个单词组成时，用短横线连接。

**示例**　给报名按钮记录课程编号：

```html
<button type="button" data-course-id="03">报名</button>
```

页面上显示的按钮文字是“报名”。编号 `03` 保存在按钮的 `data-course-id` 属性中，供后面的脚本使用。

#### 4.2 用 dataset 读取自定义属性

**模板代码**

```js
const 变量名 = 对象.dataset.属性名
```

读取时去掉 `data-` 前缀，并将短横线后的小写字母改为大写。例如，`data-id` 对应 `dataset.id`，`data-course-id` 对应 `dataset.courseId`。

**示例**　在上面按钮后面的 `<script>` 中运行：

```js
const button = document.querySelector('[data-course-id]')
const courseId = button.dataset.courseId
console.log(courseId)        // 03
console.log(typeof courseId) // string
```

`[data-course-id]` 是属性选择器，表示查找带有这个属性的元素。读取到的属性值是字符串，所以编号 `'03'` 的前导零会保留。

#### 4.3 用 dataset 添加或修改自定义属性

**模板代码**

```js
对象.dataset.属性名 = '属性值'
```

同一条赋值语句可以完成两种操作：属性不存在时会添加，已存在时会更新。

**示例**　继续使用上面的 `button`，先记录报名状态，再更新它：

```js
button.dataset.status = 'open'   // 添加 data-status="open"
button.dataset.status = 'closed' // 修改为 data-status="closed"
console.log(button.dataset.status) // closed
```

此时在浏览器开发者工具中查看按钮，可以看到 `data-course-id="03"` 和 `data-status="closed"`。若要同时禁用按钮，可使用上一节的 `button.disabled = true`。

#### 4.4 删除自定义属性

**模板代码**

```js
delete 对象.dataset.属性名
```

**示例**　移除报名状态，再读取它：

```js
delete button.dataset.status
console.log(button.dataset.status) // undefined
```

此时按钮上的 `data-status` 已移除。若写成 `button.dataset.status = ''`，按钮上仍保留 `data-status=""`，读取结果是空字符串。

#### 4.5 完整示例：查看和修改报名状态

假设要在课程页面上记录「DOM 基础课」的报名情况。课程编号 `03` 已经写在标题的 `data-course-id` 属性中，报名状态则由脚本通过 `data-status` 添加、修改和删除。标题用来保存这些数据，下方的段落用来显示每一步读到的值。

```html
  <h1 id="course" data-course-id="03">DOM 基础课</h1>
  <p id="result"></p>

  <script>
    const course = document.querySelector('#course')
    const result = document.querySelector('#result')

    // 1. 读取标题上的 data-course-id，把编号显示在段落里。
    result.innerText = `课程编号：${course.dataset.courseId}`

    // 2. 添加报名状态。+= 会保留前面的文字，\n 表示换行。
    course.dataset.status = '已开放'
   //这里h1标签多了一个自定义属性data-status='已开放'
    result.innerText += `\n开放报名后：${course.dataset.status}`

    // 3. 修改同一个属性，再读出它的新值。
    course.dataset.status = '已截止'
    result.innerText += `\n截止报名后：${course.dataset.status}`

    // 4. 删除报名状态。再次读取这个属性，结果为 undefined。
    delete course.dataset.status
   //这里h1失去自定义属性data-status，如果想要在浏览器看到这个属性可以注释掉上面的删除代码
    result.innerText += `\n清除状态后：${course.dataset.status}`
  </script>
```

打开页面后，段落的第一行显示课程编号 `03`，接下来两行分别显示「已开放」和「已截止」。最后一行显示 `undefined`，因为脚本已经删除了 `data-status`，再次读取时就取不到报名状态了。
这里还体现不出自定义属性的作用，但是等我们在下一节中学习了事件后，才能够完整发挥出其作用
[查看源码第 52–84 行](./sources/HTML/DOM操作.html#L52-L73)