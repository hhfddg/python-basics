# python-basics

每天 1 小时的 Python 练习记录，从零开始，一天一个脚本。

## 这是什么
一个github自学者的历程
## 脚本清单

| 文件 | 内容 | 语法点 |
| --- | --- | --- |
| [hello.py](hello.py) | 打印姓名年龄 | 变量、f-string、type() |
| [tip.py](tip.py) | 小费计算 | input、float、`:.2f` 格式化 |
| [grade.py](grade.py) | 成绩转等级 | if / elif / else |
| [table.py](table.py) | 九九乘法表 | 嵌套 for、`end=` |
| [sum.py](sum.py) | 1 到 100 累加 | while、累加器 |
| [guess.py](guess.py) | 猜数字 | while、random.randint |
| [funcs.py](funcs.py) | 加减、奇偶、平方 | def、return、None |
| [lists.py](lists.py) | 列表与切片 | 索引、append、`[1:4]` |
| [dicts.py](dicts.py) | 字典基本操作 | 增删改查、KeyError |
| [scores.py](scores.py) | 字典统计 | sum、max(key=)、sorted、lambda |
| [errors.py](errors.py) | 四段异常演示 | try / except / else / finally |
| [play.py](play.py) | 猜数字完整版 | 函数 + 循环 + 输入容错 |
| [strings.py](strings.py) | 字符串方法 | strip、split、join、replace |
| [files.py](files.py) | 文件读写四种模式 | open、with、encoding |
| [report.py](report.py) | 读名单算成绩报告 | 读文件、字典统计、写文件 |

## 怎么运行

需要 Python 3.10 以上（开发环境 3.13）。在仓库目录下：

```powershell
python hello.py
```

`guess.py`、`play.py` 是交互式的，运行后按提示输入数字；`play.py` 输 `n` 结束并打印历史成绩。
`python report.py` 会读 `data.txt`，把结果打印到屏幕并写入 `report.txt`。

## 学习进度

| 天 | 内容 | 脚本 |
| --- | --- | --- |
| 第 1 天 | 变量、f-string | hello.py |
| 第 2 天 | 路径、input、格式化 | tip.py |
| 第 3 天 | 装 Git、第一次提交 | grade.py |
| 第 4 天 | 远程仓库、嵌套循环 | table.py |
| 第 5 天 | while、猜数字 | sum.py、guess.py |
| 第 6 天 | 函数 | funcs.py |
| 第 7 天 | for 与列表 | lists.py |
| 第 8 天 | 字典 | dicts.py、scores.py |
| 第 9 天 | try/except、输入容错 | errors.py、play.py |
| 第 10 天 | 字符串方法、README | strings.py |
| 第 11 天 | 文件读写、成绩报告 | files.py、report.py |

## 环境

- Windows 11
- Python 3.13
- Git、VS Code

## 笔记

[notes.md](notes.md) —— 每天的原理、踩过的坑、异常速查表。