# KaTex Code Render

把代码文件交给 VSCode / TextMate 的语法高亮定义（`.tmLanguage.json`、
`.tmLanguage`）分词，再按主题渲染成 **KaTeX** 代码，导出为 Markdown。

仓库：<https://github.com/SquCircle/katex-code-render>

输出示例：

```latex
$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{func} \textcolor{#d2a8ff}{factorial}(\textcolor{#ffa657}{n} \textcolor{#4EC9B0}{int}) \textcolor{#4EC9B0}{int64} \{}} \\
...
\end{array}$}
$$
```

## 特性

- **语法、主题、输入、输出分目录**，项目结构清晰；
- 默认按输入扩展名自动选择语法，**没有匹配语法时回退到 `text.plain`
  纯文本高亮**（只有前景色，不做额外着色）；
- 默认主题 **2026-dark**，也可以选内置主题或自己的 VSCode/tmTheme；
- 默认分词后端 `auto`：Node 依赖可用时使用 VSCode 同款
  vscode-textmate/Oniguruma，否则回退纯 Python；
- 大文件自动分块，避免 KaTeX 宏展开/调用栈限制；
- 输出为可直接放进 Markdown 的 KaTeX 公式块。

## 项目结构

```text
.
├── code2katex.py                 主脚本
├── README.md
├── LICENSE
├── .gitignore
├── grammars/                     语法文件
│   ├── JavaScript.tmLanguage.json
│   ├── MagicPython.tmLanguage.json
│   ├── cpp.tmLanguage.json
│   ├── go.tmLanguage.json
│   ├── lua.tmLanguage.json
│   ├── rust.tmLanguage.json
│   └── plaintext.tmLanguage.json 空高亮，作为兜底
├── themes/                       主题文件
│   ├── 2026-dark.json             默认主题
│   ├── dark_modern.json           2026-dark 的 include 链
│   ├── dark_plus.json
│   └── dark_vs.json
├── input/                        示例输入
│   ├── demo.jsx
│   ├── factorial_cpp.cpp
│   ├── factorial_go.go
│   ├── factorial_js.js
│   ├── factorial_lua.lua
│   ├── factorial_py.py
│   ├── factorial_rust.rs
│   ├── sample.txt                 纯文本回退示例
│   ├── server.js
│   └── vact.js
├── output/                       生成的 Markdown
├── tests/
│   ├── test.md                    与 test 主题对照的参考输出
│   └── smoke_test.py              无 Node 依赖的冒烟测试
└── node/                         可选的 Node/Oniguruma 后端
    ├── package.json
    ├── package-lock.json
    └── tokenize.js
```

`node/node_modules/` 属于安装产物，已在 `.gitignore` 中忽略。

## 安装

只需要 Python 3.8+，默认后端不依赖第三方 Python 包：

```bash
python3 code2katex.py input/factorial_go.go
```

如果要使用更精确的 Node/Oniguruma 后端：

```bash
cd node
npm install
cd ..
```

需要 Node.js 18+。依赖为 `vscode-textmate` 和 `vscode-oniguruma`，
版本写在 `node/package.json`。

## 快速开始

### 获取代码

```bash
git clone https://github.com/SquCircle/katex-code-render.git
cd katex-code-render
```

后续命令都在仓库根目录执行。

### 运行

```bash
# 最简：自动选语法 + 2026-dark + Node（可用时）+ 自动分块
python3 code2katex.py input/factorial_go.go
# -> output/factorial_go.md

# 没有匹配语法：自动用 text.plain 空高亮
python3 code2katex.py input/sample.txt
# -> output/sample.md

# 指定语法和主题
python3 code2katex.py input/factorial_js.js \
    -g grammars/JavaScript.tmLanguage.json \
    -t test \
    -o output/factorial_js_test.md

# 指定内置主题 / 自定义主题
python3 code2katex.py input/demo.jsx -t one-dark
python3 code2katex.py input/demo.jsx -t themes/2026-dark.json

# 强制纯 Python / 强制 Node
python3 code2katex.py input/factorial_go.go --tokenizer python
python3 code2katex.py input/factorial_go.go --tokenizer node

# 输出到标准输出
python3 code2katex.py input/factorial_go.go -o -
```

## 默认规则

| 项目 | 默认行为 |
| --- | --- |
| 语法 | 按扩展名和语法的 `fileTypes` / `scopeName` 自动匹配 |
| 无匹配语法 | 使用 `grammars/plaintext.tmLanguage.json`（`text.plain`，空规则） |
| 主题 | `2026-dark`；找不到时明确报错，可用 `-t test` 等 |
| 分词 | `auto`：Node 依赖可用时用 vscode-textmate/Oniguruma，否则纯 Python |
| 分块 | 超过 250 行自动按 100 行拆成多个 `$$...$$`，`--chunk-size 0` 可关闭 |
| 输出 | 输入在 `input/` 下时写到同级 `output/`；其它路径默认写同目录 `.md` |
| 字体样式 | 应用主题的 `fontStyle`；`--no-font-style` 可关闭 |

输入文件位于 `input/` 时：

```text
input/factorial_go.go  ->  output/factorial_go.md
```

输入不在 `input/` 下时，默认仍输出到代码同目录；也可以用 `-o` 明确指定。

## 语法选择

自动匹配时，脚本会扫描：

1. 当前目录、代码所在目录、脚本所在目录；
2. 这些目录下的 `grammars/`、`syntaxes/`、`syntax/` 等子目录；
3. 常见 VSCode 扩展目录。

按扩展名匹配，例如：

| 扩展名 | 语法 |
| --- | --- |
| `.js` / `.jsx` / `.mjs` / `.cjs` | JavaScript（含 JSX） |
| `.py` / `.pyw` | MagicPython |
| `.cpp` / `.cc` / `.cxx` / `.hpp` | C++ |
| `.go` | Go |
| `.lua` | Lua |
| `.rs` | Rust |
| `.txt` / `.text` / `.log` | Plain Text（空高亮） |

没有匹配时不会报错，而是使用 `text.plain`；例如 `.xyz` 文件也能生成
一份只有前景色的 Markdown。

显式选择语法：

```bash
python3 code2katex.py input/factorial_cpp.cpp -g grammars/cpp.tmLanguage.json
python3 code2katex.py input/factorial_py.py -g MagicPython
python3 code2katex.py input/factorial_go.go -g go
python3 code2katex.py input/factorial_go.go -g text.plain # 纯文本
```

查看可用语法：

```bash
python3 code2katex.py --list-grammars
```

## 主题选择

默认主题是 `themes/2026-dark.json`：

```bash
python3 code2katex.py input/factorial_go.go
```

内置主题：

| 名称 | 说明 |
| --- | --- |
| `2026-dark`（默认） | `themes/2026-dark.json` |
| `test` | 与 `tests/test.md` 对应的参考主题 |
| `one-dark` | Atom One Dark |
| `monokai` | Monokai |
| `github-dark` | GitHub Dark |
| `github-light` | GitHub Light |
| `dracula` | Dracula |

`-t` 也可以指向主题文件：

```bash
python3 code2katex.py input/factorial_cpp.cpp -t themes/2026-dark.json
python3 code2katex.py input/factorial_cpp.cpp -t path/to/MyTheme.tmTheme
```

查看可用主题：

```bash
python3 code2katex.py --list-themes
```

主题文件放在 `themes/` 下，用 `-t` 选择。`2026-dark.json` 通过
`include` 引用同目录的 `dark_modern.json`、`dark_plus.json`、`dark_vs.json`，
这四个文件需要一起保留。

### 字体样式

主题里的 `fontStyle` 会应用：

| fontStyle | 输出 |
| --- | --- |
| `bold` | `\textnormal{\textbf{...}}` |
| `italic` | `\textnormal{\textit{...}}` |
| `bold italic` | `\textnormal{\textbf{\textit{...}}}` |
| `underline` | `\underline{...}` |
| `strikethrough` | `\sout{...}` |

KaTeX 的等宽 Typewriter 字体没有 Bold/Italic 字形，所以粗体/斜体会切到
正文衬线体；下划线/删除线仍保留在等宽文本上。需要纯等宽输出时加
`--no-font-style`。

## 命令行选项

```text
python3 code2katex.py [-h] [code] [-g GRAMMAR] [-o OUT] [-t THEME]
                      [--list-grammars] [--list-themes]
                      [--grammar-dir DIR] [--tab-size N]
                      [--indent-unit N] [--space-width EM]
                      [--max-lines N] [--chunk-size N] [--no-font-style]
                      [--tokenizer {auto,node,python}] [--node-tokenizer]
                      [--python-tokenizer] [--dump-scopes] [-v] [--version]
```

| 选项 | 说明 |
| --- | --- |
| `code` | 代码文件路径；`-` 表示从标准输入读取 |
| `-g, --grammar` | 语法路径、名称、scopeName 或 `--list-grammars` 序号 |
| `-o, --out` | 输出路径；`-` 表示标准输出；省略时按默认规则 |
| `-t, --theme` | 主题名或主题文件路径，默认 `2026-dark` |
| `--list-grammars` | 列出扫描到的语法 |
| `--list-themes` | 列出内置主题和 `themes/` 下的文件 |
| `--grammar-dir DIR` | 额外语法目录，可重复 |
| `--tab-size N` | Tab 展开宽度，默认 4 |
| `--indent-unit N` | 多少空格算一层缩进，默认 2 |
| `--space-width EM` | 连续空格每个占多少 em，默认 0.5 |
| `--max-lines N` | 只处理前 N 行 |
| `--chunk-size N` | `-1`=自动（>250 行按 100 行拆），`0`=不拆，或指定行数 |
| `--no-font-style` | 忽略主题的字体样式 |
| `--tokenizer {auto,node,python}` | 分词后端，默认 `auto` |
| `--node-tokenizer` | 等价于 `--tokenizer node` |
| `--python-tokenizer` | 等价于 `--tokenizer python` |
| `--dump-scopes` | 打印每个 token 的作用域，便于调试 |
| `-v, --verbose` | 显示后端、主题、语法、耗时和警告 |
| `--version` | 显示版本 |

## Node / Oniguruma 后端

纯 Python 分词器不依赖第三方包，但无法完整支持 Oniguruma 的
`\g<...>` 子表达式调用等特性。`auto` 模式在检测到 Node 和
`node/node_modules` 后会自动使用 vscode-textmate/Oniguruma：

```bash
python3 code2katex.py input/factorial_cpp.cpp
```

强制选择：

```bash
python3 code2katex.py input/factorial_cpp.cpp --tokenizer node
python3 code2katex.py input/factorial_cpp.cpp --tokenizer python
```

Node 后端支持 `\g<...>`、动态作用域名、`captures[N].patterns` 等，
作用域与 VSCode 一致。它只会在语法文件同目录查找
`<scopeName>.tmLanguage.json` 作为外部嵌入语法；没有提供的仍会退化。

## 输出格式

- 每行代码一个 `\texttt{\textcolor{前景色}{...}}`；
- 行内不同颜色片段用嵌套 `\textcolor{...}{...}`；
- 前导缩进和连续空格转换为 `\hspace{Nem}`；
- LaTeX 特殊字符转义；
- 整块包在 `\colorbox{背景色}{$\begin{array}{l} ... \end{array}$}`；
- `--chunk-size` 分块时，每块独立 `$$...$$`，块间空一行。

参考对照（`test` 主题）：

```bash
python3 code2katex.py input/factorial_js.js -t test --max-lines 6 \
    -o output/factorial_js_test.md
diff tests/test.md output/factorial_js_test.md
```

`tests/test.md` 末尾没有换行，生成文件会保留一个换行；其余内容应一致。

## 已知限制

- **内置 Python 后端**无法等价转换少数 Oniguruma 特性；相关规则会在
  `-v` 中列出。C++/Go 等复杂语法建议使用 Node 后端。
- 外部嵌入语法（CSS/HTML/汇编/GLSL 等）不会自动全部加载；普通单语法
  文件不受影响。
- KaTeX 对单个公式有宏展开/调用栈限制；脚本对超过 250 行默认自动分块。
- KaTeX 缺少 emoji 字体时，emoji 可能显示为缺字，但不会让整块公式失败。
- 粗体/斜体使用正文衬线体是 KaTeX 等宽字体缺字形的折中；字体族、
  连字、OpenType 变体和小型大写字母无法复现。
- 没有对恶意正则做超时保护。

## 测试

```bash
python3 tests/smoke_test.py
```

## 许可

MIT License，Copyright (c) 2026 katex-code-render contributors，见 [LICENSE](LICENSE)。

语法文件、主题文件和示例代码的版权归各自作者所有。
