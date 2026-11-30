## HTML表单

前面几节中，我们用HTML展示了文字、图片和链接。这一节让网页接收用户输入，比如填写用户名、选择爱好、写一段自我介绍。

上一节：[HTML教程4——HTML属性](1-4%20HTML教程4——HTML属性.md)。本节结合这份示例来学习：[sources/html/HTML表单.html](sources/html/HTML表单.html)。可以先用浏览器打开它，一边修改代码，一边保存并刷新观察效果。

本节先认识单个控件：从`input`及其`type`属性开始，再学习`label`、下拉菜单、文本域和按钮，最后用`form`把它们组织起来，了解如何提交数据。

***

### 1. input：通过type决定输入类型

`<input>`是表单控件，单标签，它可以表现为文本框、密码框、选项或按钮，主要由`type`属性决定。

```html
<input type="text" placeholder="请输入用户名">
```
下面就是这行代码的效果，placeholder是文本框中的提示内容
<input type="text" placeholder="请输入用户名">

下面的type可以逐一尝试，体会效果
| type的值   | 用途                                     | 示例               |
| ---------- | ---------------------------------------- | ------------------ |
| `text`     | 单行文本输入框，也是省略type时的默认类型 | 用户名、验证码     |
| `password` | 遮住显示内容的密码框                     | 密码               |
| `email`    | 邮箱输入框，提交时可以检查基本格式       | 联系邮箱           |
| `number`   | 数值输入框，可配合min、max、step         | 人数               |
| `date`     | 日期输入控件                             | 报名日期           |
| `file`     | 文件选择控件                             | 选择附件           |
| `radio`    | 单选框,加checked属性可以默认选中         | 是否已满18岁       |
| `checkbox` | 复选框,加checked属性可以默认选中         | 爱好、是否同意说明 |
| `submit`   | 提交按钮                                 | 提交表单           |
| `reset`    | 重置按钮                                 | 恢复初始内容       |
| `button`   | 普通按钮                                 | 具体功能要配合JS   |

先重点掌握示例中出现的类型，其余几种可以改一改`type`观察。不同浏览器中，日期、数字等控件的外观可能不同。`file`只负责让用户选择文件；实际上传还需要接收文件的服务，通常使用`method="post"`并在`form`上设置`enctype="multipart/form-data"`，本节先不展开。

#### 1.1 text、password和email

```html
用户名：
<input type="text" id="username" name="username" placeholder="请输入用户名" required>

示例密码：
<input type="password" id="password" name="password" value="123456">

邮箱：
<input type="email" id="email" name="email" placeholder="例如：demo@example.com">
```
用户名：
<input type="text" id="username" name="username" placeholder="请输入用户名" required>

示例密码：
<input type="password" id="password" name="password" value="123456">

邮箱：
<input type="email" id="email" name="email" placeholder="例如：demo@example.com">

+ `placeholder`：输入框为空时显示的提示文字。它不是实际内容，也不会作为输入值提交；输入后提示就会消失，不能代替`label`。
+ `value`：对于这里的文本框和密码框，设置初始内容。用户可以修改，提交时使用的是当前输入值。
+ `required`：必填，是上一节认识过的布尔属性。它会在提交表单时参与检查，最后学习`form`时再一起观察效果。

示例密码的初始内容是`123456`，浏览器通常会用圆点或星号遮住显示。这里的`id`和`name`先保留，后面会分别讲它们的作用。**`type="password"`只影响显示方式，不会加密内容**，这里预填密码只是为了演示`value`，不要在真实页面中写入真实密码。

邮箱框在内容非空时会检查基本格式，例如输入`abc`后提交，通常会出现提示。没有`required`的邮箱框允许留空；浏览器也不会因此确认这个邮箱真实存在。

验证码使用`type="text"`，因为验证码可能包含字母或开头的`0`，不适合当作普通数值处理。本例只是一个输入框，不会生成或核对验证码。

#### 1.2 radio：单选框

```html
<input type="radio" id="age-yes" name="age" value="yes" checked>
是
<input type="radio" id="age-no" name="age" value="no">
否
```

先把这两个单选框放在同一个页面中：`name`相同的单选框属于同一组，一组中只能选中一个。后面放进`form`后，同一个表单内也遵循这一规则。这里两个选项都叫`age`，所以选择“否”后，“是”会自动取消选中。

+ 两个`id`各不相同，用来标识各自的控件，下一部分会用它们关联说明文字。
+ 两个`name`相同，用来分组。
+ 两个`value`不同，表示不同的选择；这些值在最后提交表单时会用到。
+ `checked`表示初始选中，也是布尔属性。同一单选组通常只给一个选项设置它。

单选分组依靠`name`，不依靠`id`。如果给两个单选框设置不同的`name`，它们就可能同时选中；如果没有设置`checked`，初始状态可以两个都不选。

#### 1.3 checkbox：复选框

```html
<input type="checkbox" id="hobby-sing" name="hobby" value="sing">
唱
<input type="checkbox" id="hobby-dance" name="hobby" value="dance">
跳
<input type="checkbox" id="hobby-rap" name="hobby" value="rap">
rap
<input type="checkbox" id="hobby-basketball" name="hobby" value="basketball">
篮球
```

复选框可以分别勾选、取消，允许一个都不选，也允许多选。即使`name`相同，也不会像单选框那样互相排斥。

这里用相同的`name="hobby"`表示它们都属于爱好信息，每个选项的`id`仍应唯一。试着同时勾选“唱”和“篮球”，再单独取消其中一个，观察它与单选框的区别。

单选框和复选框可以用`checked`设置初始选中状态。建议给每个选项明确写出不同的`value`，最后讲提交数据时会看到它的用途。

### 2. label：给控件配上说明文字

`<label>`是双标签，用来给表单控件提供文字说明。先看示例里的用户名：

```html
<label for="username">用户名：</label>
<input type="text" id="username" name="username" placeholder="请输入用户名">
```

`label`的`for="username"`与输入框的`id="username"`对应，表示这段文字属于这个输入框。点击“用户名”三个字，输入框就会获得焦点，可以直接输入。

这里先分清两个属性：

| 属性   | 作用                                     | 本例中的写法      |
| ------ | ---------------------------------------- | ----------------- |
| `id`   | 页面中元素的身份标识，同一页面内应当唯一 | `id="username"`   |
| `for`  | 写在`label`上，指向目标控件的`id`        | `for="username"`  |
| `name` | 提交数据时使用的字段名                   | `name="username"` |

`for`要与目标控件的`id`完全一致，不能因为文字挨着输入框，就认为它们已经关联。`name`与这种关联无关，它的提交用途留到最后的`form`部分讲。

也可以把控件直接放进`label`里，这样就不必通过`for`和`id`建立关联：

```html
<label><input type="checkbox" name="agree" value="yes">我已阅读报名说明</label>
```

两种写法都可以。本节大部分示例使用第一种，方便看清对应关系。对于“爱好”这样的整组选项，可以用`<fieldset>`包起来，再用`<legend>`写组标题；每个具体选项仍然有自己的`label`。

### 3. select和option：下拉菜单

城市选项比较多时，可以用下拉菜单来节省空间：

```html
<label for="city">城市：</label>
<select name="city" id="city">
    <option value="beijing">北京</option>
    <option value="shanghai" selected>上海</option>
    <option value="guangzhou">广州</option>
    <option value="shenzhen">深圳</option>
</select>
```
<label for="city">城市：</label>
<select name="city" id="city">
    <option value="beijing">北京</option>
    <option value="shanghai" selected>上海</option>
    <option value="guangzhou">广州</option>
    <option value="shenzhen">深圳</option>
</select>

+ `<select>`是下拉菜单，`name`和`id`写在它上面。
+ `<option>`是其中的选项，标签中的文字是用户看到的内容。
+ `option`的`value`是选中后提交的值。看到的是“上海”，提交的是`city=shanghai`。
+ `selected`表示初始默认选中的选项，也是布尔属性。没有指定它时，通常选中第一个选项。

`select`和`option`都是双标签。注意默认选中属性的区别：单选框、复选框用`checked`，下拉菜单中的选项用`selected`。

给`select`添加`multiple`可以允许多选，不过桌面浏览器中的操作方式通常与普通下拉菜单不同，本节先掌握默认的单选用法即可。

### 4. textarea：输入多行文字的文本域

用户名用一行就够了，自我介绍、留言等内容更适合用`<textarea>`：

```html
<label for="intro">自我介绍：</label><br>
<textarea id="intro" name="intro" rows="4" cols="40" placeholder="介绍一下自己和想学习的内容"></textarea>
```
<label for="intro">自我介绍：</label><br>
<textarea id="intro" name="intro" rows="4" cols="40" placeholder="介绍一下自己和想学习的内容">这是文本域</textarea>
+ `textarea`是双标签，可以输入多行文字，不需要再写`type="text"`。
+ `rows`表示初始可见的行数。
+ `cols`表示初始可见宽度，大致以字符数计，不是像素，实际外观受字体等因素影响。
+ `rows`和`cols`不限制输入内容的行数或字数。如果要限制最多输入多少个字符，可以使用`maxlength`。
+ `name`、`id`、`placeholder`和`required`在这里也可以使用。

与`input`不同，文本域的初始内容写在开始标签和结束标签之间，不是写在`value`属性里：

```html
<textarea name="intro" rows="4" cols="40">大家好，我想学习前端开发。</textarea>
```

标签之间的换行和缩进也可能成为初始内容。想让它一开始为空，就像第一个例子那样，让`<textarea ...></textarea>`之间没有文字或空白。

### 5. 按钮：提交、重置和普通按钮

按钮既可以用`<input>`创建，也可以用`<button>`创建：

```html
<!-- input是单标签，按钮文字通过value设置。 -->
<input type="submit" value="提交">
<input type="reset" value="恢复初始内容">
<input type="button" value="普通按钮">

<!-- button是双标签，按钮文字写在标签之间。 -->
<button type="submit">提交</button>
<button type="reset">恢复初始内容</button>
<button type="button">普通按钮</button>
```

| type     | 点击后的行为                                               |
| -------- | ---------------------------------------------------------- |
| `submit` | 触发表单提交；如果必填等检查没有通过，浏览器通常先提示修改 |
| `reset`  | 把控件恢复到初始状态                                       |
| `button` | 没有默认的提交或重置行为，通常需要JavaScript添加功能       |

重置并不等于清空所有内容。示例密码原来是`123456`，修改后点击重置，会恢复成`123456`；默认选中的年龄和城市也会恢复。

在表单中，普通的`<button>`省略`type`时默认会作为提交按钮使用，所以建议明确写出类型。`<input>`省略`type`时则默认是文本框，不要把两者混淆。

本节示例保留了两种提交按钮供比较，它们都提交同一份表单。实际页面按需要选择一种即可。“普通按钮”暂时没有绑定功能，点击后没有变化是正常的。

### 6. form表单区域：把表单内容组织起来

前面已经认识了输入框、说明文字、下拉菜单、文本域和按钮。现在用`<form>`把它们组织起来，让提交按钮知道要提交哪一组控件的数据。可以简单理解为把一组表单内容打包分组，方便后面提交。`<form>`是双标签，用来组织需要一起提交的表单控件。

```html
<form action="#" method="get">
    <label for="username">用户名：</label>
    <input type="text" id="username" name="username">
    <input type="submit" value="提交">
</form>
```

+ `action`：提交数据的目标地址。这里的`#`指向当前页面，用于练习，没有连接处理注册信息的后端程序。
+ 放在`<form>`中的输入框、下拉菜单等，统称为“表单控件”。表单不要相互嵌套。
+ `method`：提交数据方法，常见的有`get`和`post`，不写时默认是`get`。（前后端交互重点，这里简单讲讲）
  
| 提交方法 | 数据放在哪里                          | 常见用途         |
| -------- | ------------------------------------- | ---------------- |
| `get`    | URL的查询参数中，通常可以在地址栏看到 | 搜索、筛选等     |
| `post`   | 请求体中                              | 注册、提交资料等 |

本节使用`get`，方便观察提交的数据。**练习时只填写虚构信息，不要输入真实密码。**真实的密码提交应使用HTTPS，并通常配合`post`；仅仅改成`post`不会自动加密数据。

HTML可以展示表单、提供一些基本检查并发起提交；保存资料、核对密码等工作还需要后端程序。点击提交后没有出现“注册成功”，并不代表表单标签写错了。

#### 6.1 提交时，name和value怎样配合？

可以把提交的数据理解成一组“字段名=字段值”：

```html
<input type="text" id="username" name="username" value="xiaoming">
```

没有修改内容就提交时，这个输入框提供的数据是`username=xiaoming`。输入框的`id`用于标识元素，旁边的`label`用于说明，它们都不会代替提交字段名。

| 控件                   | 提交的值来自哪里    |
| ---------------------- | ------------------- |
| 文本框、密码框、邮箱框 | 当前输入的内容      |
| 单选框、复选框         | 被选中选项的value   |
| 下拉菜单               | 被选中option的value |
| 文本域                 | 当前输入的多行文字  |

缺少非空`name`的控件通常不会提供提交字段；未选中的单选框和复选框不会提供字段；带有`disabled`的控件也不会提交。示例中的按钮没有设置`name`，它们只用于触发操作。

选择“是”、勾选“唱”和“篮球”、选择“上海”后，相关GET参数可以读作：

```text
age=yes&hobby=sing&hobby=basketball&city=shanghai
```

这是从完整参数中抽出的一部分，`&`用来分隔不同的字段。中文、空格和换行等内容在URL中可能经过编码，地址栏里看到的形式不一定与输入时完全相同。

单选框和复选框应明确写出`value`；省略时，选中后默认提交的值通常是`on`，并不会自动使用旁边的说明文字。多个选中的复选框可以使用相同的`name`提交多个值。

#### 6.2 把这些控件放进一个完整网页

下面是配套示例的完整代码，保留了原来的用户名、密码、验证码、年龄、爱好和城市，补充了邮箱、文本域及不同按钮，并为控件补全了`name`、选项值和对应的`label`。

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML表单</title>
</head>
<body>
    <h1>HTML表单练习</h1>
    <p>本页仅用于练习，请使用虚构信息和示例密码。提交不会完成注册或保存资料。</p>
    <p>本例使用GET，提交的内容会出现在地址栏中，请勿输入真实密码。</p>

    <!-- #指向当前页面；实际项目中应填写接收数据的地址。 -->
    <form action="#" method="get">
        <p>
            <label for="username">用户名：</label>
            <input type="text" id="username" name="username" placeholder="请输入用户名" required>
        </p>
        <p>
            <label for="password">示例密码：</label>
            <input type="password" id="password" name="password" value="123456">
        </p>
        <p>
            <label for="email">邮箱：</label>
            <input type="email" id="email" name="email" placeholder="例如：demo@example.com">
        </p>
        <p>
            <label for="yanzhengma">验证码：</label>
            <input type="text" id="yanzhengma" name="code" placeholder="仅练习输入，不校验验证码">
        </p>

        <fieldset>
            <legend>是否已满18岁</legend>
            <input type="radio" id="age-yes" name="age" value="yes" checked>
            <label for="age-yes">是</label>
            <input type="radio" id="age-no" name="age" value="no">
            <label for="age-no">否</label>
        </fieldset>

        <fieldset>
            <legend>爱好（可以多选）</legend>
            <input type="checkbox" id="hobby-sing" name="hobby" value="sing">
            <label for="hobby-sing">唱</label>
            <input type="checkbox" id="hobby-dance" name="hobby" value="dance">
            <label for="hobby-dance">跳</label>
            <input type="checkbox" id="hobby-rap" name="hobby" value="rap">
            <label for="hobby-rap">rap</label>
            <input type="checkbox" id="hobby-basketball" name="hobby" value="basketball">
            <label for="hobby-basketball">篮球</label>
        </fieldset>

        <p>
            <label for="city">城市：</label>
            <select name="city" id="city">
                <option value="beijing">北京</option>
                <option value="shanghai" selected>上海</option>
                <option value="guangzhou">广州</option>
                <option value="shenzhen">深圳</option>
            </select>
        </p>
        <p>
            <label for="intro">自我介绍：</label><br>
            <textarea id="intro" name="intro" rows="4" cols="40" placeholder="介绍一下自己和想学习的内容"></textarea>
        </p>
        <p>
            <input type="submit" value="提交（input）">
            <button type="submit">提交（button）</button>
            <button type="reset">恢复初始内容</button>
            <button type="button">普通按钮（暂未绑定功能）</button>
        </p>
    </form>
</body>
</html>
```

这里用`<p>`把各项分开，用`fieldset`和`legend`表示整组选项。`label`后面的`<br>`只用于让文本域另起一行，更精细的间距和布局以后交给CSS。

#### 6.3 自己动手试一试

+ 点击“用户名”“是”和“篮球”的文字，观察输入框是否获得焦点、选项是否改变；再检查各自的`for`和`id`。
+ 暂时给两个年龄选项设置不同的`name`，观察是否还能保证二选一，然后恢复原来的分组。
+ 给一个爱好加上`checked`，给另一个城市选项设置`selected`（删掉原来的`selected`），观察初始状态。
+ 给文本域写上初始内容，修改后点击“恢复初始内容”，观察它与“清空”的区别。
+ 用户名留空时提交；再填好用户名，邮箱输入`abc`后提交，分别观察`required`和`type="email"`的检查。
+ 填写虚构信息并提交，在地址栏找到`username`、`age`、`hobby`和`city`；暂时删除用户名的`name`再提交，比较参数有什么变化。
+ 在`form`内加一个`<button>测试按钮</button>`，观察它会不会提交；再补上`type="button"`比较结果。

建议每次只修改一处，先猜结果，再到浏览器里验证。先熟悉“控件怎么写、用户怎么操作、提交什么数据”，学到后面再用CSS调整外观，用JavaScript添加交互。示例：[sources/html/HTML表单.html](sources/html/HTML表单.html)。了解更多:[https://www.runoob.com/html/html-forms.html](runoob)
