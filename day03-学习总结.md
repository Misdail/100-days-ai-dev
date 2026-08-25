# 第三课学习总结

> 日期：2026-08-25　|　学员：晋文　|　阶段：阶段 1「地基加固」第 3 课

---

## 一、本课目标

把本地 Git 仓库连上 GitHub，掌握「上传 → 下载 → 同步」的完整闭环，代码从此"上云"，不再怕电脑丢。

---

## 二、完成事项

1. 确认 GitHub 远程仓库 `Misdail/100-days-ai-dev` 已创建（8/21）。
2. 发现**本地与远程分叉**：8/21 在 GitHub 网页上改过 `hello.py`（2 次提交），本地没有这些记录。
3. 用 `git fetch` + `git merge` 把远程改动拉到本地，消除分叉。
4. 验证时发现网页改动带 bug：全角括号 `）` 导致 Python 语法错误，定位到第 19 行并修复。
5. 配置 Git Credential Manager（`credential.helper manager`），让凭据可长期记住。
6. 生成 GitHub Personal Access Token（PAT），完成身份认证。
7. **学员独立完成第一次 push**：提交 `1a9b6b3 第三课：修复全角括号语法错误` 并成功推上 GitHub。

---

## 三、掌握的核心概念

- **远程仓库（origin）**：GitHub 上那份"云端保险柜"，`origin` 是它的别名。
- **三板斧**：
  - `git push` —— 本地 → GitHub（上传）
  - `git fetch` —— GitHub → 本地（只下载，不合并，先看看）
  - `git pull` —— fetch + merge（下载并合并，直接用）
- **认证方式**：push 需要用户名 + **PAT token**（GitHub 2021 年起不接受账号密码，token 就是"钥匙"）。
- **凭据管理**：GCM（Git Credential Manager）把 token 记在系统里，输一次以后都不用再输。
- **`git log --oneline`**：确认提交历史的快速方式。
- **`git status -s`**：快速查看有没有未提交的改动。

---

## 四、踩坑记录（今日最大收获）

| # | 问题 | 根因 | 解决 |
|---|------|------|------|
| 1 | 网页改的代码跑不起来 | 网页编辑时用了全角括号 `）`，Python 报 `SyntaxError: invalid character '）' (U+FF09)` | 中文输入法打代码易踩坑；报错信息里直接给了行号和字符编码，照着修 |
| 2 | `git add` 报 `fatal: not a git repository` | 终端当前目录不在项目里，找不到 `.git` | 先 `cd` 进项目目录再执行 git 命令；迷路用 `pwd` 查当前位置 |
| 3 | `git add day01/gello.py` 找不到文件 | 文件名打错：`gello` → `hello` | 打命令时留意拼写，报错先读一遍 |
| 4 | `git push` 显示 `Everything up-to-date` | 不是报错！意思是"已经推过了"，之前某次 push 已成功 | 读懂输出，区分「报错」和「正常提示」 |
| 5 | 本地和远程"分叉" | 网页上改了代码 + 本地也有提交，两边各走各的 | `git pull` 先同步再干活；重要项目改动尽量只在一处做 |

---

## 五、学员独立挑战

目标：不靠演示，独立完成「生成 PAT → commit → push」闭环。

**成果**：独立生成 token、提交修复并推送成功，远程 main 与本地完全一致（都指向 `1a9b6b3`）。✅

---

## 六、关键成果与文件

- 本地与 GitHub 远程仓库**完全同步**（7+1 次提交，都在 `1a9b6b3`）
- `day01/hello.py` —— 修复语法错误，恢复正常运行
- GCM 凭据管理已配置，以后 push 不用重复输密码
- 仓库地址：https://github.com/Misdail/100-days-ai-dev

---

## 七、下一步

进入 **阶段 1 第 4 课：分支与合并** —— 学会开"平行世界"（branch）做实验性改动，不动主线代码；合并（merge）回主线；以及遇到冲突怎么办。这是团队协作和 PR（Pull Request）的地基。
