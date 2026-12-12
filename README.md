# learnpy — Python 从零到能写测试脚本的过程记录

> 起点：2026-12-12 · 目标：拓竹（Bambu Lab）SQA / 固件系统测试岗
> 这个仓库记录我从"Python 学过就忘"到"能独立写日志分析工具 + pytest 测试"的全过程。
> 练习手册：`D:\workbuddyworkspace\python-phase1-practice.html`

## 目录结构

| 目录 / 文件 | 用途 |
|---|---|
| `scratch/` | 早期试手残留（selenium 打开百度、打印解释器等），保留作起点记录 |
| `learnpy.py` / `算法.md` | 摩尔投票法练习与笔记 |
| `leetcode/` | LeetCode 刷题（每周 1–2 道 Easy，非重点） |
| `daily/` | 每日闭卷练习：`day01_strings.py`、`day02_lists.py` … |
| `topics/` | 专项题库：数据结构与常用库的集中练习 |
| `log-analyzer/` | **主线项目**：解析日志 → 统计 → 输出 CSV 报表 + pytest 测试（面试展示这个） |

## 三周路线（第一阶段 W1–W3）

- **W1（12/14–12/20）** 数据结构：字符串 / list / dict / set / 推导式
- **W2（12/21–12/27）** 常用库：re / collections / csv / json / pathlib / datetime / logging / argparse
- **W3（12/28–1/3）** 面向对象 + pytest：给日志分析工具补 5 个单元测试

## 抗遗忘规则

1. **先闭卷写**，卡住 3 分钟才看答案；
2. 每个知识点在 **D0 / D+3 / D+7** 各默写一遍；
3. 所有代码进 GitHub，**每天一个具体 commit**（如 `day03: 字典统计日志级别 + TopN`）。

> 红线：`log-analyzer/sample.log` 用虚构数据，禁止放入公司真实日志。
