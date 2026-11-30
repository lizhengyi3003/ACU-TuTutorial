## Flex布局

上一节学习了[盒子模型](2-3%20盒子模型.md)，可以控制单个盒子的尺寸和间距。这一节继续学习：怎样让多个盒子并排、居中、按比例分配空间，或者在放不下时换行？

Flex是Flexible Box的缩写，通常称为“弹性布局”。它适合沿一个主要方向组织内容，例如导航栏、按钮组和左右分栏。

配套示例：[sources/html/flex布局.html](sources/html/flex布局.html)。页面按本节顺序排列，只使用HTML和CSS。先观察效果，再找到同名类选择器修改，每次只改一个属性。
（还有一种float布局，不过在实际生产环境中已经逐渐被淘汰了，了解即可，这里我们主要学习flex布局）
***

### 0. 准备：弹性容器与弹性项目

先准备一个父盒子和三个子盒子：

```html
<div class="demo">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
</div>
```
```css
.demo {
  display: flex;
  width: 600px;
  max-width: 100%;
  gap: 10px;
  background-color: aliceblue;
  outline: 1px solid steelblue;
}

.item {
  width: 70px;
  height: 50px;
  line-height: 50px;
  text-align: center;
  background-color: lightblue;
}
```
效果如下：
<div class="demo">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
</div>
<style>
.demo {
  display: flex;
  width: 600px;
  max-width: 100%;
  gap: 10px;
  background-color: aliceblue;
  outline: 1px solid steelblue;
}
.item {
  width: 70px;
  height: 50px;
  line-height: 50px;
  text-align: center;
  background-color: lightblue;
}
</style>

设置`display: flex`后，父元素成为**弹性容器**，这里的三个直接子元素成为**弹性项目**，也常叫“弹性盒子”。默认情况下，它们会沿一行排列。

`gap: 10px`设置项目之间的间距，不会在容器四周额外增加10px。`outline`只是给演示区画一圈轮廓，不参与盒子尺寸计算。本节的演示容器没有内边距和边框，便于观察和计算。

注意两个层次：

| 设置位置 | 常用属性                                                                                           |
| -------- | -------------------------------------------------------------------------------------------------- |
| 父容器   | `display`、`justify-content`、`align-items`、`flex-direction`、`flex-wrap`、`align-content`、`gap` |
| 子项目   | `align-self`、`flex`、`flex-grow`、`flex-shrink`、`flex-basis`                                     |

给父容器设置Flex，控制的是它的直接子元素，不会自动把孙元素也按Flex排列。子元素内部需要Flex布局时，再给这个子元素设置`display: flex`。

### 1. 主轴对齐方式：justify-content

#### 1.1 先认识主轴和侧轴

Flex布局有两条相互垂直的轴：

- **主轴**：弹性项目主要排列的方向。
- **侧轴**：与主轴垂直的方向，也叫交叉轴。

本节使用常见的横向书写、从左向右的页面。默认的`flex-direction: row`下，主轴从左向右，侧轴从上向下。

```text
主轴：左 → 右
侧轴：上 ↓ 下
```

先按这个方向学习对齐，后面再修改主轴方向。**主轴不一定是水平方向，侧轴也不一定是垂直方向。**

#### 1.2 用justify-content分配主轴上的空白

在前面的父容器上添加：

```css
.justify-demo {
  justify-content: space-between;
}
```

```html
<div class="demo justify-demo">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
</div>
```

`justify-content`控制项目在**主轴方向**的对齐与剩余空间分配。

| 值              | 效果                                                    |
| --------------- | ------------------------------------------------------- |
| `flex-start`    | 靠主轴起点排列；本节未设置该属性时呈现这种效果 （默认） |
| `flex-end`      | 靠主轴终点排列                                          |
| `center`        | 整组项目在主轴上居中                                    |
| `space-between` | 首尾贴近两端，项目之间的空白相等                        |
| `space-around`  | 每个项目两侧分配等量空白，内部间隔是边缘间隔的两倍      |
| `space-evenly`  | 项目之间、首尾与容器边缘之间的分配空白都相等            |

比较后三项时，可以先把`gap`改成0，便于看清各自的空间分配方式。有`gap`时，项目之间还会保留设置的间距。

要明显看到对齐差异，主轴上需要有剩余空间。如果项目已经占满整行，或者后面学习的`flex-grow`已经把剩余空间分完，修改`justify-content`可能看不出变化。

### 2. 侧轴对齐方式：align-items

#### 2.1 同一行中的项目怎样对齐？

给容器设置高度，并让第二个项目更高：

```html
<div class="demo align-demo">
  <div class="item">1</div>
  <div class="item tall">2</div>
  <div class="item">3</div>
</div>
```

```css
.align-demo {
  height: 140px;
  align-items: center;
}

.tall {
  height: 80px;
  line-height: 80px;
}
```

`align-items`控制项目在**所在行的侧轴方向**怎样对齐。这里主轴仍是横向，所以它们在140px高的容器中上下居中。

| 值           | 效果                                         |
| ------------ | -------------------------------------------- |
| `flex-start` | 靠所在行的侧轴起点对齐                       |
| `flex-end`   | 靠所在行的侧轴终点对齐                       |
| `center`     | 在所在行的侧轴方向居中                       |
| `stretch`    | 侧轴尺寸为`auto`的项目尽量拉伸到所在行的尺寸 |
| `baseline`   | 按文字基线对齐，适合比较字号不同的文字       |

Flex项目默认通常呈现`stretch`的效果。但我们的`.item`已经写了`height: 50px`，不能直接观察到高度拉伸。练习时把项目高度改成`auto`：

```css
.align-demo {
  align-items: stretch;
}

.align-demo .item {
  height: auto;
}
```

如果要比较`baseline`，可以先移除`.item`与`.tall`上的`line-height`，再给项目设置不同的`font-size`，观察文字基线。

#### 2.2 单独调整一个项目：align-self

`align-items`写在父容器上，统一控制项目；`align-self`写在某个项目上，单独调整它。

```css
.align-demo .special {
  align-self: flex-end;
}
```

给第三个项目添加`special`类，就能让它靠侧轴终点，其余项目继续居中。配套页面已经保留这条规则，可以直接尝试添加类名。

#### 2.3 常见应用：水平、垂直居中

```css
.center-demo {
  display: flex;
  height: 180px;
  justify-content: center;
  align-items: center;
}
```

在默认横向主轴下，这两条对齐属性分别负责水平和垂直居中。垂直方向需要有可供观察的空间，只有内容高度的容器通常看不出效果。

### 3. 修改主轴方向：flex-direction

`flex-direction`写在父容器上，用来决定主轴方向。以下方向以本节的横向书写、从左向右为前提：

| 值               | 主轴方向 | 项目视觉排列 |
| ---------------- | -------- | ------------ |
| `row`            | 从左向右 | 默认横向排列 |
| `row-reverse`    | 从右向左 | 横向反向排列 |
| `column`         | 从上向下 | 纵向排列     |
| `column-reverse` | 从下向上 | 纵向反向排列 |

```css
.direction-demo {
  height: 240px;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
}
```

给三个项目的父容器添加`demo direction-demo`类后，项目会纵向排列，首尾贴近上下两端，并在水平方向居中。

修改主轴后，对齐属性的职责不变，但对应的页面方向会变化：

| 属性              | `row`时                  | `column`时               |
| ----------------- | ------------------------ | ------------------------ |
| `justify-content` | 控制水平方向的对齐与空白 | 控制垂直方向的对齐与空白 |
| `align-items`     | 控制所在行中的垂直对齐   | 控制所在列中的水平对齐   |

所以不要把`justify-content`直接背成“水平对齐”，而应记成“主轴对齐”。

`reverse`改变的是视觉排列，不会改写HTML顺序；键盘访问和朗读顺序也不会简单地跟着反转。内容本身有阅读先后关系时，应先把HTML顺序写正确。

### 4. 弹性伸缩比例：flex

除了排列和对齐，Flex还能让项目根据可用空间增大或缩小。这些属性都写在**子项目**上。

#### 4.1 flex-grow：怎样分配多出来的空间？

```css
.grow-demo .item {
  flex: 1;
  min-width: 0;
}

.grow-demo .wide {
  flex: 2;
}
```

```html
<div class="demo grow-demo">
  <div class="item">1份</div>
  <div class="item wide">2份</div>
  <div class="item">1份</div>
</div>
```

在这个简单例子中，三个项目以接近零的基础尺寸参与分配，最终宽度按1∶2∶1分配。容器宽600px，两个`gap`各10px：

```text
可分配宽度 = 600 - 10 × 2 = 580px
总份数 = 1 + 2 + 1 = 4
第一项 = 580 × 1/4 = 145px
第二项 = 580 × 2/4 = 290px
第三项 = 580 × 1/4 = 145px
```

这组数值以容器实际宽600px、项目没有内边距和边框为前提。窄窗口下，页面的`max-width: 100%`会让容器变窄，具体像素值也会改变。

`flex-grow`是放大系数，初始值为0，表示不主动分配正的剩余空间。**只写`flex-grow: 1`和`flex-grow: 2`时，按比例分配的是增加的空间，不保证最终宽度一定是1∶2。** 最终尺寸还要考虑原有基础尺寸和尺寸限制。

`min-width: 0`允许横向项目缩小到默认内容最小宽度以下，避免长文字把比例撑坏；文字如何换行或裁剪，仍要结合上一节处理。

#### 4.2 flex-shrink：空间不够时怎样缩小？

`flex-shrink`是收缩系数，初始值为1。默认不换行时，项目总宽超过容器，不一定立刻溢出，也可能先缩小。

配套页面另有一组收缩示例：

```css
.shrink-demo {
  width: 300px;
}

.shrink-demo .item {
  width: 120px;
  min-width: 0;
  flex-shrink: 1;
}

.shrink-demo .more-shrink {
  flex-shrink: 2;
}
```

三个项目的基础宽度都为120px，中间一项添加`more-shrink`类。加上两个10px间距，总共需要380px，但容器只有300px，因此要缩去80px。

因为基础宽度相同，缩去的宽度按1∶2∶1分配，分别缩去20、40、20px，最终宽度为100、80、100px。

基础尺寸不同时，收缩权重与**`flex-shrink × 基础尺寸`**有关，不能只看系数。项目的最小尺寸限制也可能阻止继续缩小。

如果不希望某个项目被压缩，可以设置：

```css
.item {
  flex-shrink: 0;
}
```

这只能阻止该项目收缩，不能保证所有内容都放得下。还要考虑换行或溢出。

#### 4.3 flex-basis与flex简写

`flex-basis`指定项目分配剩余空间之前的主轴基础尺寸。它的初始值是`auto`：在横向主轴下通常先参考`width`，纵向主轴下通常先参考`height`；相应尺寸也是`auto`时，再根据内容确定。

```css
.item {
  flex-grow: 1;
  flex-shrink: 1;
  flex-basis: 100px;
}

/* 上面的三个属性可以简写成 */
.item {
  flex: 1 1 100px;
}
```

三个值的顺序是：

```text
flex: 放大系数 收缩系数 基础尺寸;
```

| 常见写法         | 含义                                             |
| ---------------- | ------------------------------------------------ |
| `flex: 1`        | 常用于等分空间；浏览器通常展开为`1 1 0%`         |
| `flex: 2`        | 与`flex: 1`项目搭配，使用更大的放大系数          |
| `flex: auto`     | 相当于`1 1 auto`，参考基础尺寸，并允许放大、缩小 |
| `flex: none`     | 相当于`0 0 auto`，不参与放大或缩小               |
| `flex: 0 0 90px` | 基础尺寸90px，不放大、不缩小                     |

`flex`里的系数不带单位，不能把`flex: 1`写成`flex: 1px`来表示一份；后者会被当作基础尺寸。

### 5. 弹性盒子换行：flex-wrap

默认的`flex-wrap: nowrap`表示所有项目留在同一条弹性行内。项目可能收缩，也可能溢出，**不会因为写不下就自动换行**。

```html
<div class="demo wrap-demo">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
  <div class="item">4</div>
  <div class="item">5</div>
</div>
```

```css
.wrap-demo {
  width: 320px;
  flex-wrap: wrap;
}

.wrap-demo .item {
  flex: 0 0 90px;
}
```

容器宽320px，项目宽90px，间距10px。一行放三个需要290px，放四个需要390px，所以初始效果是第一行三个、第二行两个。

| 值             | 效果                                       |
| -------------- | ------------------------------------------ |
| `nowrap`       | 不换行，默认值                             |
| `wrap`         | 沿主轴排列，放不下的项目换到下一条弹性行   |
| `wrap-reverse` | 允许换行，同时反转弹性行在侧轴上的堆叠方向 |

本例把项目设为不伸缩，便于清楚观察换行。切换成`nowrap`后会溢出，不会自动缩窄。实际项目中允许换行时，Flex会先决定分行，再对每一行分别进行弹性空间分配。

`wrap-reverse`不等于`row-reverse`：前者改变各行沿侧轴的堆叠方向，后者改变项目沿主轴的排列方向。

方向与换行还可以合写：

```css
.wrap-demo {
  flex-flow: row wrap;
}
```

本节常说的“换行”基于`row`；主轴改为`column`时，通常需要限制容器高度，项目才会在高度不够时换到下一列。

### 6. 行对齐方式：align-content

#### 6.1 多条弹性行怎样分布？

换行后，除了决定每行内部项目怎样对齐，还可以决定**各条弹性行整体如何沿侧轴分布**。

```html
<div class="demo lines-demo">
  <div class="item">1</div>
  <div class="item">2</div>
  <div class="item">3</div>
  <div class="item">4</div>
  <div class="item">5</div>
  <div class="item">6</div>
</div>
```

```css
.lines-demo {
  width: 320px;
  height: 240px;
  flex-wrap: wrap;
  align-items: flex-start;
  align-content: space-between;
}

.lines-demo .item {
  flex: 0 0 90px;
}
```

这里分成两行，每行三个项目。两行分别靠近容器顶部和底部，中间留出较大的空白。

| 值              | 效果                                                 |
| --------------- | ---------------------------------------------------- |
| `flex-start`    | 各行向侧轴起点聚拢                                   |
| `flex-end`      | 各行向侧轴终点聚拢                                   |
| `center`        | 各行整体在侧轴方向居中                               |
| `space-between` | 首尾行靠近两端，行间空白均分                         |
| `space-around`  | 每行两侧分配空白，内部间隔是边缘间隔的两倍           |
| `space-evenly`  | 行之间和首尾边缘的分配空白相等                       |
| `stretch`       | 拉伸各条弹性行，分配侧轴剩余空间，默认通常呈现此效果 |

为了明显观察效果，需要容器的侧轴尺寸大于各行原本需要的尺寸。这里设置`height: 240px`，就是为了留下可分配的高度。

`stretch`拉伸的是**行的尺寸**。如果项目本身固定了高度，或者没有使用`align-items: stretch`，项目不一定跟着变高。可以先把`align-content`改成`stretch`，再分别尝试`align-items: stretch`和项目`height: auto`。

#### 6.2 align-items与align-content的区别

| 属性            | 控制对象         | 如何理解                               |
| --------------- | ---------------- | -------------------------------------- |
| `align-items`   | 每一行内部的项目 | 项目在各自所在行中怎样靠边、居中或拉伸 |
| `align-content` | 容器中的弹性行   | 各行整体怎样靠边、居中、分散或拉伸     |

二者可以同时设置，分别处理两个层次的对齐。

**`flex-wrap: nowrap`的单行Flex容器中，`align-content`不生效。** 但不能简单记成“眼前只有一行就一定不生效”：设置了`wrap`的容器，即使项目暂时只形成一行，也可能受`align-content`影响。

刚开始练习时，先保留本例的六个项目、`wrap`和固定高度，把两行的分布看清，再改变条件。

### 7. 对照配套页面动手练习

1. 修改`.justify-demo`的`justify-content`，依次比较靠左、居中、两端对齐和均匀分布；比较间距时先把`gap`设为0。
2. 修改`.align-demo`的`align-items`，比较不同高度项目的对齐；给第三个项目添加`special`类，观察`align-self`。
3. 把`.direction-demo`依次改成四种主轴方向，指出此时`justify-content`和`align-items`分别控制哪个方向。
4. 把`.grow-demo .wide`的`flex`从2改成3。容器实际宽600px时，三个项目应为116、348、116px。
5. 把收缩示例中间项目的`flex-shrink`从2改成0，观察其他项目是否承担更多收缩。
6. 把`.wrap-demo`改成`nowrap`，观察溢出；再恢复`wrap`并把容器宽度改成220px，观察每行项目数量。
7. 修改`.lines-demo`的`align-content`，比较两行整体的位置；再把`flex-wrap`改为`nowrap`，验证它不再影响行对齐。

遇到“对齐没变化”“项目没有按预期等分”“不换行”的情况，先检查：属性是否写在正确的父子层级，当前主轴方向是什么，是否还有可分配空间，以及项目是否受到固定尺寸或最小尺寸的限制。
配套示例：[sources/html/flex布局.html](sources/html/flex布局.html)。

### 8. 参考资料

- 菜鸟教程：CSS3弹性盒子，(https://www.runoob.com/w3cnote/flex-grammar.html)
