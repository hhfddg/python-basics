# Python 学习笔记
![V](image.png)
## 速查表：符号与命令

### 一、路径符号

| 符号 | 含义 | 例子 |
| --- | --- | --- |
| `.` | 当前目录 | `python .\hello.py` |
| `..` | 上一级目录 | `cd ..` |
| `~` | 用户家目录 = `C:\Users\hp` | `cd ~` |
| `\` | 当前盘符的根 | `cd \` |
| `C:\` `D:\` | 指定盘符的根 | `cd D:\code` |

规则：命令和参数之间必须有空格。`cd .` 正确，`cd.` 会报「无法识别」。

### 二、PowerShell 与 Git Bash 对照

| 操作 | PowerShell（提示符 PS） | Git Bash |
| --- | --- | --- |
| 当前在哪 | `pwd` | `pwd` |
| 列出文件 | `dir` | `ls` |
| 建目录 | `mkdir 名字` | `mkdir 名字` |
| 复制文件 | `copy a.py b.py` | `cp a.py b.py` |
| 移动 / 改名 | `move a.py b.py` | `mv a.py b.py` |
| 删除文件 | `del a.py` | `rm a.py` |
| 清屏 | `cls` | `clear` |
| 路径分隔符 | 反斜杠 `\` | 正斜杠 `/` |
| D 盘路径 | `D:\code` | `/d/code` |

判断用哪种：提示符以 `PS` 开头就是 PowerShell。

### 三、引号

- 双引号 `"文本"`：里面的变量会被替换（PowerShell、Bash 都是）
- 单引号 `'文本'`：原样输出，不替换
- Python 里两者都表示字符串，我统一用双引号
- f-string 里花括号是占位符：`f"我叫{name}"`

### 四、重定向与管道（先认识，不用背）

| 符号 | 作用 | 例子 |
| --- | --- | --- |
| `>` | 输出写入文件（覆盖） | `python hello.py > out.txt` |
| `>>` | 输出追加到文件末尾 | `python hello.py >> out.txt` |
| `\|` | 把左边结果交给右边 | `dir \| findstr py` |

### 五、常见报错对照

| 报错 | 含义 | 常见原因 |
| --- | --- | --- |
| CommandNotFoundException | PowerShell 找不到这个命令 | 拼错、少空格、把 Bash 语法写进了 PS |
| No such file or directory | 文件不存在 | 路径错、没 cd 到正确目录 |
| SyntaxError | 语法错误（运行前报） | 括号、引号、缩进不对 |
| NameError | 名字未定义（运行时报） | 变量名拼错、引号误删 |
| TypeError | 类型不匹配 | 字符串去加减、None 参与运算 |
| ValueError | 值不合法 | `int("abc")` 这类转换失败 |

### 六、Python 小语法备忘

- `print()` 输出，`input()` 接收输入（**返回值永远是字符串**）
- `int()` 转整数，`float()` 转小数，`str()` 转文本
- `type(x)` 看类型，`len(x)` 看长度
- `:.2f` 保留两位小数，只影响显示：`f"{total:.2f}"`
- `#` 开头是注释，Python 不会执行

## 第 1 天（11.28）：hello.py

- 今天搞懂的：`f-string`、`type()`
- 踩的坑：在 PowerShell 里用了 Git Bash 的路径写法 `/d/code`
- 报错类型：`NameError` 是运行时才报，`SyntaxError` 是运行前就报

## 第 2 天（11-29）：路径、输入与格式化

**今天真正学到的**

- 动文件前先 `pwd`，90% 的"找不到文件"是位置错了，不是文件没了
- `.` 是当前目录，`..` 是上一级；命令和参数之间必须有空格（`cd .` 对，`cd.` 报错）
- PowerShell 用 `\` 和 `dir/copy/move/del`，Git Bash 用 `/` 和 `ls/cp/mv/rm`，别混着写
- `input()` 返回的**永远是字符串**，要算数必须先 `float()` 或 `int()`
- `float("abc")` 会抛 `ValueError`，这是数据不合法，不是代码写错了
- `:.2f` 只影响显示，不改变数值；`f"{x:.2f}"` 两位小数
- `print(a, b)` 用逗号连接会自动加空格；想换行用两个 print 或 `\n`
- Markdown：`#` 标题、`-` 列表、反引号包代码、三个反引号包代码块

## 第 3 天（11-30）：装 Git 并完成第一次提交

**今天真正学到的**

- Git 是装在**本地**的版本管理工具，GitHub 是存放仓库的**网站**，两者不是一回事
- `git init` 一个项目只做一次，之后会多出隐藏的 `.git` 目录，**所有历史都在里面，永远不要手动删**
- 文件有三种状态：工作区（`status` 里显示红色）→ 暂存区（`status` 里显示绿色）→ 提交历史（`log` 里可见）
- `git status` 是最常用的命令，每次操作前后都该看一眼，确认自己在哪一步
- `git add .` 把改动放进暂存区，`git commit -m "信息"` 才是真正存档
- `.gitignore` 在入口挡住不该入库的文件；**忽略不等于删除**，文件仍在磁盘上
- 提交完成后 `status` 显示 `working tree clean`，代表磁盘内容和历史完全一致
- 提交哈希（如 `dca531d`）是内容算出的唯一指纹，以后回退版本靠它定位
- 全局配置存在 `C:\Users\hp\.gitconfig`，`user.name` / `user.email` 决定提交记录上署名

**命令清单**

| 命令 | 作用 |
| --- | --- |
| `git --version` | 看是否装好 |
| `git config --global --list` | 看全局配置 |
| `git init` | 在当前目录建立仓库（只做一次） |
| `git status` | 查看工作区与暂存区状态 |
| `git add .` | 把当前目录所有改动放入暂存区 |
| `git commit -m "信息"` | 存档并写说明 |
| `git log --oneline` | 查看提交历史（一行一条） |

**今天的坑（全是同一个病根）**

- `user.email"邮箱"` 少空格 → git 把整串当成配置项名字，**静默失败，没有任何报错**
- `git config --global list` 少了 `--` → 报 `error: key does not contain a section: list`
- `cd.` 少空格 → 报 `无法识别`
- 结论：命令行只按字面执行，缺空格、缺 `--` 它不会帮你猜。**报错不可怕，静默失败才可怕**
## 第 4 天（12-02）：远程仓库与嵌套循环

**今天真正学到的**

- 本地仓库和 GitHub 上的仓库是**两处独立存储**，它们不会自动同步
- `origin` 是远程仓库的别名，用 `git remote add origin <地址>` 建立关联
- 首次推送用 `git push -u origin main`，`-u` 把本地分支和远程分支绑定，此后直接 `git push`
- `git status` 里的 **ahead / behind** 是判断“推没推上去”的关键
- 真正推上去的判断依据：`git rev-parse HEAD` 和 `git rev-parse origin/main` 得到**同一个哈希**
- Git 走 libcurl，**不读 Windows 系统代理**，要单独配 `http.proxy` / `https.proxy`
- `Recv failure: Connection was reset` 是网络被阻断，不是命令写错
- `.gitignore` 忽略的文件在 GitHub 上不存在，笔记里引用它会在网页上显示为裂图

**今天的两条循环规则**

- 嵌套循环：**外层管行，内层管列**；内层跑完一轮，外层才进入下一行
- `print()` 默认末尾换行，`end="\t"` 可以改成不换行、加制表符
- `print()` 不传参数就是输出一个换行，这是手动换行的标准写法
- `range(a, b)` **左闭右开**，要 1 到 9 必须写 `range(1, 10)`
- `f"{数值:2d}"` 占 2 字符宽、右对齐，让个位数和两位数对齐

**命令补充**

| 命令 | 作用 |
| --- | --- |
| `git remote -v` | 查看远程地址 |
| `git branch -vv` | 查看本地分支与远程的对应关系 |
| `git push` | 推送（已有绑定时） |
| `git config --global --get http.proxy` | 查看当前代理 |

**今天踩的坑**

- `range(1, 9)` 少了 9，输出停在 8×8 —— 右边界要加一
- 内层循环里直接 `print()` 导致 64 行竖排，需要用 `end` + 空 `print()` 控制换行
- `push` 被 `Connection was reset` 拦下 —— 系统代理开着但 git 不知道

**明天要做**

- `while` 循环与计数器：写猜数字游戏（`random.randint` + `while` + `input`）
- 复习：`if/elif` 判断顺序 + `while` 条件何时为假
## 第 5 天（12-03）：while 循环与猜数字

**今天真正学到的**

- `while` 循环的三个必需部分：初始值（循环外）、条件（`while` 后）、变化（循环体内 `+= 1`），缺任何一个都会死循环
- 忘了写递增 → 终端疯狂刷屏 → 唯一急救是 `Ctrl+C`，报出来的是 `KeyboardInterrupt`，那是“用户中断”不是报错
- 循环条件**只在每轮入口检查一次**，循环体里改了变量它不会立刻重判
- 因此 `while guess != answer` **不保证**循环体里 `guess` 一定不等于 `answer`
- `if` / `elif` / `else` 里，`else` 是兜底，会吞掉所有没被前面命中情况——猜中也会落进去
- 两个分支不够时就要写三个，**别用 `else` 偷懒**
- `break` 是主动跳出，`while True` + `break` 是“一直问到对为止”的标准写法
- `random.randint(1, 100)` **两端都包含**，能取到 1 也能取到 100（和 `range` 相反，容易混）
- 不要用内置函数名当变量名：把 `sum` 当累加器后，`sum([1,2,3])` 会报 `TypeError: 'int' object is not callable`

**测试的方法**

- 把随机答案暂时写死成固定值（如 `answer = 50`），就能稳定复现某一次输入
- “程序能跑通”和“每一步都对”是两件事：上面那个 bug 不崩不报错，结果也“对”，只有中间一句提示是错的
- 看输出要看**每一行**，尤其最后一次输入之后那两行

**命令补充**

| 命令 | 作用 |
| --- | --- |
| `Ctrl+C` | 终端里强行中断正在运行的程序 |
| `Ctrl+H`（VS Code） | 批量查找替换（改变量名用） |
| `Shift+Alt+F` | 格式化代码（需装 Black Formatter 或 autopep8） |

**明天要做**

- 函数 `def`：把 `guess.py` 拆成 `play()` 函数，能反复开局
- 理解参数、返回值、`return` 和 `print` 的区别
## 第 6 天（12-04）：函数

**今天真正学到的**

- `def 名字(参数):` 定义函数，`return` 把结果交回去
- `print` 是给人看的（打到屏幕上就结束了），`return` 是给代码用的（`x = f()` 能接住）
- 没有 `return` 的函数返回 `None`——`print(greet("骑"))` 多打出来的那个 `None` 就是它
- 函数里定义的变量外面看不见；函数靠参数拿数据、靠 `return` 给结果
- 函数可以套着用：`square(square(3))` → 9 → 81
- `return` 之后的代码不会执行，`return` 是"交出结果并立刻退出"
- `if __name__ == "__main__":` 让"直接运行"和"被 import"表现不同
- 没有这层保护时，别人 `import` 你的文件会顺带执行里面的 `print`——`funcs.py` 改完再看，`import` 已经零输出
- `import` 一律放文件顶部，不放函数里
- 变量名别用内置函数名：`sum`、`max`、`list` 这些被覆盖后，原来的功能就用不了了
- PEP8：顶层函数之间空两行、缩进 4 空格
- 输入大小写要处理：`"Y".lower() == "y"`

**结构上的取舍**

- 首局 `play()` 和"再来一局"里的 `play()` 是重复的，可以用一个 `while True` 合并
- 但合并之后，输错 `y/n` 会重新开一局，而不是重新问——原来的写法在这一点上反而更合理
- 结论：**"少写代码"不是唯一目标，"行为正确"优先**

**测试的方法**

- 想稳定复现某一次游戏，把答案写死：`answer = 50`，再按顺序喂输入
- 验证 `__main__` 保护：`python -c "import funcs"` 应该一句输出都没有

**命令补充**

| 命令 | 作用 |
| --- | --- |
| `python -c "import 模块名"` | 测 import 有没有副作用 |
| `git show --stat HEAD` | 看最近一次提交改了哪些文件 |

**明天要做**

- `for` 循环与列表：遍历、`append`、`len`、切片
- 用列表存多局游戏的成绩，最后算平均
## 第 7 天（12-05）：for 循环与列表

**今天真正学到的**

- 列表用方括号：`scores = [3, 7, 5, 9, 2]`，括号里每一项空格分开
- 索引从 0 开始：`scores[0]` 是第一个，`scores[1]` 是第二个
- 负数索引从末尾数：`scores[-1]` 是最后一个（注意 `append` 之后它会变）
- `append` 是**原地修改**，没有返回值；写成 `scores = scores.append(6)` 会让 `scores` 变成 `None`
- `len` 取长度，`sum` 求和，`min` / `max` 取最小最大——都能直接吃列表
- `for s in scores:` 逐项遍历，比"用 `while` 加计数器"更省事
- 切片 `[起点:终点]`：**含起点、不含终点**
  - `scores[1:4]` → 索引 1、2、3，即 `[7, 5, 9]`
  - `scores[:2]` → 从 0 到 1，即 `[3, 7]`
  - `scores[3:]` → 从 3 到末尾，即 `[9, 2, 6]`
- `f"{avg:.1f}"` 保留 1 位小数，只影响显示、不改变量本身

**结构上的坑（都在 play.py 里踩过）**

- `history` 必须写在 `while` **外面**，写里面每轮被重新清零
- `history.append(times)` 放在 `play()` 之后、判断 `y/n` 之前，首局也会被记下
- 累加统计放在退出分支：`len` 算局数、`sum/len` 算平均、`min` 算最好
- `sum([]) / len([])` 会 `ZeroDivisionError`，但当前结构不可能为空（`play()` 先执行）

**命令补充**

| 命令 | 作用 |
| --- | --- |
| `git show --stat HEAD` | 看最近一次提交改了哪些文件 |
| `Shift+Alt+F` | 格式化（装了格式化器才可用） |

**明天要做**

- 字典：`{"名字": 分数}` 这种成对数据
- 为什么有了列表还要字典（按键取值 vs 按下标取值）
## 第 8 天（12-06）：字典

**今天真正学到的**

- 字典是"键值对"：`{"小明": 85, "小红": 92}`，花括号、成对出现
- 按键取值：`grades["小红"]` —— 不用下标，用名字
- 键不存在时 `grades["小强"]` 报 `KeyError: '小强'`（注意不是 `IndexError`，那个是列表越界）
- 安全取值：`grades.get("小强")` 返回 `None`，`grades.get("小强", 0)` 返回默认值
- 新增和修改是同一个写法：`grades["小强"] = 66`
- 判断键在不在：`"小明" in grades`
- `for name in grades:` 拿到的**是键不是值**；要键值一起用 `grades.items()`
- `pop(键)` 删掉并返回被删的值
- `len` 数键值对个数；`sum(grades.values()) / len(grades)` 算平均
- `max(grades)` 拿到的是**最大键**（按字符串比），要按值比得写 `max(grades, key=grades.get)`
- 排序要成对：`sorted(grades.items(), key=lambda kv: kv[1], reverse=True)`
  - `lambda kv: kv[1]` 意思是"给一个 (名字, 分数) 对，只要第二个元素"，所以按分数排
- `values()` / `keys()` / `items()` 是字典的三个视图，`items()` 才能同时拿键和值

**踩的坑**

- f-string 里变量必须用 `{}` 包起来：`f"最高分:{students_max}"` 是对的，`f"最高分:students_max"` 会把变量名当文字打出来
- 这类错误不报错、不崩溃，只是输出错——必须逐行看输出验证

**命令补充**

| 命令 | 作用 |
| --- | --- |
| `git status --short` | 只看改动行数的简版状态 |

**明天要做**

- 函数收尾：把 `scores.py` 的三个功能包成函数
- 错误处理 `try/except`：输入非数字时不崩溃
---

## 第 9 天（12-07）：try/except 与输入容错

**今天搞懂的**

- 异常（exception）：运行时出错会抛出异常对象，没人接就崩，并打印 Traceback
- Traceback 从上往下读：上面是调用链，**最后一行才是错误类型和信息**
- `int("abc")` 抛 `ValueError`；`10 / 0` 抛 `ZeroDivisionError`。两种异常不是一回事，不能互相替代
- `try` 里只放**会出错的那一行**，圈得越小越好，`print` 之类放外面
- 多个 `except` **从上往下匹配**，第一个匹配上就执行，后面的跳过
- `else` 只在 try 没出错时执行；`finally` 无论成败都执行

**执行时机**

| 情况 | except | else | finally |
| --- | --- | --- | --- |
| try 正常结束 | 跳过 | 执行 | 执行 |
| try 抛异常并被捕获 | 执行 | 跳过 | 执行 |
| 异常没被捕获 | — | 跳过 | 执行，然后程序崩 |

**输入容错的标准写法**

```python
while True:
    raw = input("请输入 1-100 的整数（q 退出）：")
    if raw == "q":
        break
    try:
        guess = int(raw)
    except ValueError:
        print("这不是整数，请重新输入")
        continue
    if guess < 1 or guess > 100:
        print("请输入 1 到 100 之间的数")
        continue
    count += 1        # 计数必须放在校验之后
```

- `continue` 直接回到循环开头，后面的行不执行
- 先用 `raw` 接字符串再单独 `int()`，比一行 `int(input())` 好在出错时能定位
- 计数、统计这类副作用，都要放在「校验通过」之后，否则非法输入也被算进去

**异常速查**

| 异常 | 什么时候出现 |
| --- | --- |
| `ValueError` | 类型对、值不对，如 `int("abc")` |
| `ZeroDivisionError` | 除以 0 |
| `TypeError` | 类型不对，如 `"1" + 1` |
| `NameError` | 用了没定义的名字，运行到那行才报 |
| `IndexError` | 列表下标越界 |
| `KeyError` | 字典的键不存在 |
| `IndentationError` | 缩进不一致，属于 `SyntaxError` 家族，一行都不执行就报 |

**踩的坑**

- 四段 try/except 全注释掉 = 一行都没跑过。`else`/`finally` 的执行时机光读代码记不住，必须真跑
- 同一个 try 块里两行缩进一个 3 空格、一个 2 空格 → `IndentationError: unindent does not match any outer indentation level`
- 开 VS Code「渲染空白字符」能一眼看出缩进对不齐
- 测随机答案：临时把 `random.randint(1, 100)` 换成 `answer = 50`，测完删掉
- `Ctrl+P` 按文件名跳转，比在文件树里翻快
---

## 第 10 天（12-08）：字符串方法与 README

**今天搞懂的**

- 字符串方法都是 `s.方法名()` 的形式，返回新字符串，**原字符串不变**（字符串不可变）
- 方法可以连着点：`s.strip().lower()`，前一个的返回值接着调下一个
- `strip()` 去两端空白，中间的不动；`replace()` 只管替换，不管空白
- `split(分隔符)` 把字符串切成列表，**不会顺手去掉元素两边的空格**
- `join` 是**分隔符**的方法，不是列表的方法：`"-".join(["a","b"])` → `a-b`
- `startswith()` / `endswith()` 返回 `True` / `False`，判断用
- `in` 判断子串是否存在：`"World" in s` → `True`

**今天跑的 strings.py**

```python
s = "  Hello, World  "
print(s.strip())                        # Hello, World
print(s.strip().lower())                # hello, world
print(s.replace("World", "Python"))     #   Hello, Python
print(s.strip().split(","))             # ['Hello', ' World']
print("-".join(["a", "b", "c"]))        # a-b-c
print(s.strip().startswith("Hello"))    # True
```

注意第 4 条输出里 `' World'` 前面那个空格——`split(",")` 只按逗号切，不负责清理。

**README 是什么**

- 仓库根目录下的 `README.md` 会被 GitHub **自动渲染在仓库首页**，是别人点进来的第一屏
- 文件名必须全大写 `README.md`；写成 `Readme.md` 大多数情况也能识别，但 `README.md.txt` 一定不行
- 内容只回答四个问题：这是什么、有哪些文件、怎么运行、现在学到哪了

**Markdown 表格三条规矩**

- 表格**前后各留一个空行**，否则不渲染成表格，会显示成一堆竖线
- 第二行必须是分隔行：`| --- | --- |`
- 链接用相对路径 `[notes.md](notes.md)`，不能写 `D:\code\...`（别人机器上没有这个盘）

**踩的坑**

- 以为 `split(",")` 会顺便去空格，实际不会；要么 `split(", ")`，要么对每个元素 `strip()`
- `join` 的写法容易记反：是 `分隔符.join(列表)`，不是 `列表.join(分隔符)`
- Windows 默认隐藏扩展名，存 `README.md` 时可能变成 `README.md.txt`，保存后要在资源管理器里核对一次
- 表格写对了但首页不渲染，八成是表格前后少了空行

**今天产出**

- `strings.py`：6 个字符串方法各跑一次
- `README.md`：仓库首页说明，13 个脚本清单 + 学习进度表

---

## 第 11 天（12-09）：文件读写

**今天搞懂的**

- 变量只在一次运行里活着，想留住数据就要写进文件
- `open(路径, 模式, encoding="utf-8")` 三个参数：位置、读写方式、编码
- `with open(...) as f:` 自动关闭文件，程序中途抛异常也会关；手写 `f.close()` 常常漏
- 读有三种：`read()` 全拿、`readlines()` 拿列表、`for line in f` 逐行
- 写有两种：`"w"` 覆盖（会清空）、`"a"` 追加（接着末尾写）
- 读出来的行**都带 `\n`**，解析前要 `.strip()`
- `encoding="utf-8"` 在 Windows 上必须写，本机 Python 默认是 `cp936`（GBK）
- 相对路径按**当前工作目录**算，跟脚本放在哪无关

**模式对照**

| 模式 | 作用 | 文件不存在时 | 原有内容 |
| --- | --- | --- | --- |
| `r` | 读 | 报 `FileNotFoundError` | 保留 |
| `w` | 写 | 自动创建 | **清空** |
| `a` | 追加 | 自动创建 | 保留，写在末尾 |
| `r+` | 读写 | 报 `FileNotFoundError` | 保留 |

**三种读法**

| 写法 | 返回什么 | 什么时候用 |
| --- | --- | --- |
| `f.read()` | 一个长字符串 | 小文件，想整体处理 |
| `f.readlines()` | 列表，每个元素一行（带 `\n`） | 想按行索引、排序 |
| `for line in f:` | 一次一行字符串 | 大文件，不占内存 |

**输入 / 程序 / 输出 分离**

```python
scores = {}
with open("data.txt", encoding="utf-8") as f:
    for line in f:
        name, score = line.strip().split(",")
        scores[name] = int(score)

avg = sum(scores.values()) / len(scores)
best = max(scores, key=scores.get)
ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)

lines = [f"平均分: {avg:.1f}", f"最高分: {best} ({scores[best]})", "排名:"]
for i, (name, score) in enumerate(ranked, start=1):
    lines.append(f"{i}. {name} {score}")
text = "\n".join(lines)
print(text)
with open("report.txt", "w", encoding="utf-8") as f:
    f.write(text)
```

数据在文件里、规则在代码里，换一份名单不用改代码。

**踩的坑**

- 在 `C:\Users\hp\AppData\Local\Programs\Microsoft VS Code` 目录下跑脚本，`demo.txt` 就生成在那儿了。`open("demo.txt")` 的基准是**终端当前目录**，不是脚本所在目录
- 不写 `encoding` 时中文可能乱码或抛 `UnicodeDecodeError`，本机默认编码 `cp936`
- `"w"` 写在已有文件上会立刻清空，误用会丢数据
- `readlines()` 的结果带 `\n`，不 `strip()` 会把换行带进值里
- `enumerate(ranked, start=1)` 不加 `start` 就从 0 编号

**今天产出**

- `files.py`：四种 `open()` 模式各跑一遍
- `data.txt` → `report.py` → `report.txt`：读名单、算平均与最高、排序写报告
- `demo.txt` 是练手产物，已删除，不提交
