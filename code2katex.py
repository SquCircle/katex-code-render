#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
code2katex.py
=============

把代码文件交给 VSCode / TextMate 的语法高亮定义（.tmLanguage.json 或
.tmLanguage XML）进行分词，再按选定的配色主题输出 KaTeX 代码，最终存成
Markdown 文件。

输出格式与 tests/test.md 相同：

    $$
    \\colorbox{#2b2b2b}{$\\begin{array}{l}
    \\texttt{\\textcolor{#ABB7C6}{...}} \\\\
    ...
    \\end{array}$}
    $$

用法示例：

    # 最简：自动选语法/主题/输出
    python3 code2katex.py input/factorial_go.go
    # -> output/factorial_go.md

    # 直接指定语法与输出
    python3 code2katex.py input/factorial_js.js -g grammars/JavaScript.tmLanguage.json -o output/factorial_js.md

    # 用其它主题，或从 VSCode .tmTheme 读取主题
    python3 code2katex.py input/factorial_js.js -g grammars/JavaScript.tmLanguage.json -t one-dark
    python3 code2katex.py input/factorial_js.js -g grammars/JavaScript.tmLanguage.json -t themes/2026-dark.json

    # 没有对应语言语法时，自动使用 txt 纯文本高亮
    python3 code2katex.py input/sample.txt

    # 复杂 C++/Go 语法默认会优先 Node/Oniguruma 精确分词
    python3 code2katex.py input/factorial_cpp.cpp

脚本默认只依赖 Python 标准库（Python 3.8+）；Node/Oniguruma 后端可选，
--tokenizer auto 会在依赖可用时自动使用。
"""

from __future__ import annotations

import argparse
import json
import os
import plistlib
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

APP_NAME = "code2katex"
VERSION = "1.6.0"

# 一行最多允许的分词事件数，防止畸形语法造成的死循环。
MAX_EVENTS_PER_LINE = 100000

# 大文件自动分块：超过阈值时按 100 行拆分，避免 KaTeX 宏展开/调用栈限制。
AUTO_CHUNK_THRESHOLD = 250
AUTO_CHUNK_SIZE = 100
DEFAULT_THEME_NAMES = ("2026-dark.json", "2026-dark.tmTheme")

# 用来表示“缓存尚未计算”的哨兵对象。
_UNSET = object()


# ---------------------------------------------------------------------------
# 异常与提示
# ---------------------------------------------------------------------------


class AppError(Exception):
    """可以直接展示给用户的错误。"""


class UnsupportedRegex(Exception):
    """当前正则引擎无法等价表达某条 Oniguruma 正则。"""


def _eprint(*args: Any, **kwargs: Any) -> None:
    print(*args, file=sys.stderr, **kwargs)


# ---------------------------------------------------------------------------
# Oniguruma -> Python re 的正则转换
# ---------------------------------------------------------------------------


def _replace_unescaped_start_anchor(source: str) -> str:
    """把字符类外的 \\A 替换成 (?!)；\\A 只应在文件第一行匹配。"""
    out: List[str] = []
    i = 0
    in_class = False
    while i < len(source):
        ch = source[i]
        if ch == "\\":
            if i + 1 < len(source):
                nxt = source[i + 1]
                if nxt == "A" and not in_class:
                    out.append("(?!)")
                    i += 2
                    continue
                out.append(source[i : i + 2])
                i += 2
                continue
            out.append(ch)
            i += 1
            continue
        if ch == "[":
            in_class = True
        elif ch == "]":
            in_class = False
        out.append(ch)
        i += 1
    return "".join(out)


class RegexTranslator:
    """把 VSCode 语法中常见的 Oniguruma 正则转换成 Python re 能接受的写法。

    文本匹配语义尽量保持一致，但 Python 的 re 和 Oniguruma 毕竟不是同一个
    引擎。遇到无法安全转换的构造（\\K、\\X、变长后顾断言等）会抛出
    UnsupportedRegex，由上层跳过这条规则并给出提示；\\G 由分词器用
    “只在当前扫描位置匹配”的方式单独支持。
    """

    POSIX_CLASSES: Dict[str, str] = {
        "alnum": "a-zA-Z0-9",
        "alpha": "a-zA-Z",
        "ascii": "\\x00-\\x7f",
        "blank": " \\t",
        "cntrl": "\\x00-\\x1f\\x7f",
        "digit": "0-9",
        "graph": "\\x21-\\x7e",
        "lower": "a-z",
        "print": "\\x20-\\x7e",
        "punct": "!-/:-@\\[-`{-~",
        "space": " \\t\\r\\n\\v\\f",
        "upper": "A-Z",
        "word": "a-zA-Z0-9_",
        "xdigit": "0-9A-Fa-f",
    }

    # \p{...} 的粗略近似。前一个用于字符类外，后一个用于字符类内。
    UNICODE_CLASSES: Dict[str, Tuple[str, str]] = {
        "L": ("[^\\W\\d_]", "A-Za-z"),
        "Letter": ("[^\\W\\d_]", "A-Za-z"),
        "Alpha": ("[A-Za-z]", "A-Za-z"),
        "Alnum": ("[A-Za-z0-9]", "A-Za-z0-9"),
        "Word": ("\\w", "A-Za-z0-9_"),
        "Digit": ("\\d", "0-9"),
        "Nd": ("\\d", "0-9"),
        "Number": ("\\d", "0-9"),
        "Space": ("\\s", " \\t\\r\\n\\v\\f"),
        "Punct": ("[!-/:-@\\[-`{-~]", "!-/:-@\\[-`{-~"),
        "Upper": ("[A-Z]", "A-Z"),
        "Lower": ("[a-z]", "a-z"),
        "ASCII": ("[\\x00-\\x7f]", "\\x00-\\x7f"),
        "Any": (".", "."),
    }

    def __init__(self) -> None:
        self._translated: Dict[str, str] = {}
        self._compiled: Dict[str, Any] = {}
        self.failures: List[Tuple[str, str]] = []

    # -- 对外接口 ---------------------------------------------------------

    def compile(self, source: str) -> "re.Pattern[str]":
        if not source:
            raise UnsupportedRegex("空正则")

        cached = self._compiled.get(source)
        if cached is not None:
            if isinstance(cached, Exception):
                raise cached
            return cached

        try:
            translated = self._translated.get(source)
            if translated is None:
                translated = self._translate(source)
                self._translated[source] = translated
            compiled = re.compile(translated)
        except (re.error, UnsupportedRegex) as exc:
            err = UnsupportedRegex(str(exc))
            self._compiled[source] = err
            raise err

        self._compiled[source] = compiled
        return compiled

    def translated(self, source: str) -> str:
        cached = self._translated.get(source)
        if cached is not None:
            return cached
        translated = self._translate(source)
        self._translated[source] = translated
        return translated

    def compile_without_start_anchor(self, source: str) -> "re.Pattern[str]":
        """编译把 \\A 替换成永不匹配的版本，用于第 2 行及以后。"""
        key = (source, "no-start-anchor")
        cached = self._compiled.get(key)
        if cached is not None:
            if isinstance(cached, Exception):
                raise cached
            return cached

        try:
            translated = self.translated(source)
            variant = _replace_unescaped_start_anchor(translated)
            compiled = re.compile(variant)
        except (re.error, UnsupportedRegex) as exc:
            err = UnsupportedRegex(str(exc))
            self._compiled[key] = err
            raise err

        self._compiled[key] = compiled
        return compiled

    @staticmethod
    def has_unescaped(source: str, token: str) -> bool:
        """判断 source 中是否存在未被转义的 token（例如 \\A）。"""
        i = source.find(token)
        while i != -1:
            backslashes = 0
            j = i - 1
            while j >= 0 and source[j] == "\\":
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                return True
            i = source.find(token, i + 1)
        return False

    # -- 转换流程 ---------------------------------------------------------

    def _translate(self, source: str) -> str:
        src = source

        # \G、\K、\X、\g<...> 无法可靠模拟，直接放弃该规则。
        if self.has_unescaped(src, "\\K"):
            raise UnsupportedRegex("\\K（保留起点）不受支持")
        if self.has_unescaped(src, "\\X"):
            raise UnsupportedRegex("\\X（字形簇）不受支持")

        src = self._strip_extended_mode(src)
        src = self._expand_posix_classes(src)
        src = self._split_lookbehinds(src)
        src = self._convert_named_groups(src)
        src = self._replace_subroutine_calls(src)
        src = self._translate_escapes(src)
        src = self._handle_python_version(src)
        return src

    def _strip_extended_mode(self, source: str) -> str:
        """处理 (?x) 扩展模式：去掉注释与无意义空白，保留其余内联标志。"""
        m = re.match(r"\(\?([imsx]+)\)", source)
        if not m:
            # 行内 (?i) 这类全局标志在 Python 3.11+ 只能出现在开头；
            # (?x:...) 这类作用域扩展模式我们也无法安全改写。
            if re.search(r"\(\?[imsx]*x[imsx]*:", source):
                raise UnsupportedRegex("作用域 (?x:...) 扩展模式不受支持")
            if re.search(r"\(\?[imsx]+\)", source):
                raise UnsupportedRegex("正则中部的内联标志不受支持")
            return source

        flags = m.group(1)
        if "x" not in flags:
            return source

        rest = source[m.end() :]
        out: List[str] = []
        i = 0
        in_class = False
        while i < len(rest):
            ch = rest[i]

            if ch == "\\":
                out.append(rest[i : i + 2])
                i += 2
                continue

            if rest.startswith("(?#", i):
                end = rest.find(")", i + 3)
                if end < 0:
                    raise UnsupportedRegex("未闭合的 (?# 注释")
                out.append(rest[i : end + 1])
                i = end + 1
                continue

            if ch == "[":
                in_class = True
            elif ch == "]":
                in_class = False

            if not in_class:
                if ch == "#":
                    end = rest.find("\n", i)
                    if end < 0:
                        break
                    i = end + 1
                    continue
                if ch.isspace():
                    i += 1
                    continue

            out.append(ch)
            i += 1

        remaining_flags = "".join(ch for ch in flags if ch in "ims")
        prefix = "(?%s)" % remaining_flags if remaining_flags else ""
        return prefix + "".join(out)

    def _expand_posix_classes(self, source: str) -> str:
        """把 [[:alpha:]] 之类的 POSIX 字符类展开成普通字符类。"""

        # 先处理“整个类只有取反 POSIX 类”的形式。
        def _negated(match: "re.Match[str]") -> str:
            name = match.group(1)
            expansion = self.POSIX_CLASSES.get(name)
            if expansion is None:
                raise UnsupportedRegex("未知 POSIX 字符类 %r" % name)
            return "[^%s]" % expansion

        source = re.sub(r"\[\[:\^([a-z]+):\]\]", _negated, source)

        out: List[str] = []
        i = 0
        while i < len(source):
            ch = source[i]
            if ch == "\\":
                out.append(source[i : i + 2])
                i += 2
                continue
            if source.startswith("[:", i):
                m = re.match(r"\[:(\^?)([a-z]+):\]", source[i:])
                if m:
                    if m.group(1):
                        raise UnsupportedRegex("复合字符类中的取反 POSIX 类不受支持")
                    expansion = self.POSIX_CLASSES.get(m.group(2))
                    if expansion is None:
                        raise UnsupportedRegex("未知 POSIX 字符类 %r" % m.group(2))
                    out.append(expansion)
                    i += m.end()
                    continue
            out.append(ch)
            i += 1

        return "".join(out)

    def _split_lookbehinds(self, source: str) -> str:
        """把变长后顾断言拆成多个定长后顾断言的组合。

        Oniguruma 允许 (?<=a|bc)、(?<!a|bc) 这种变长分支，Python 要求每个
        后顾断言定长。正向后顾的“或”可以拆成多个正向后顾的“或”；负向后顾
        的“或”等价于多个负向后顾的“与”。每一条拆出来的分支本身仍必须是
        定长的，Python 能编译才接受。
        """

        for _ in range(100):
            changed = False
            for start, body_start, body_end, sign, body in self._iter_lookbehinds(source):
                parts = self._split_top_level(body, "|")
                if len(parts) < 2:
                    continue
                if any(self._branch_has_captures(p) for p in parts):
                    continue
                if not all(self._branch_compiles(p, sign) for p in parts):
                    continue

                if sign == "=":
                    replacement = "(?:" + "|".join("(?<=%s)" % p for p in parts) + ")"
                else:
                    replacement = "(?:" + "".join("(?<!%s)" % p for p in parts) + ")"

                source = source[:start] + replacement + source[body_end + 1 :]
                changed = True
                break
            if not changed:
                break
        return source

    def _iter_lookbehinds(
        self, source: str
    ) -> Iterable[Tuple[int, int, int, str, str]]:
        i = 0
        in_class = False
        n = len(source)
        while i < n:
            ch = source[i]
            if ch == "\\":
                i += 2
                continue
            if in_class:
                if ch == "]":
                    in_class = False
                i += 1
                continue
            if ch == "[":
                in_class = True
                i += 1
                continue
            if source.startswith("(?<=", i) or source.startswith("(?<!", i):
                sign = "=" if source[i + 3] == "=" else "!"
                body_start = i + 4
                depth = 1
                j = body_start
                inner_class = False
                while j < n and depth > 0:
                    cj = source[j]
                    if cj == "\\":
                        j += 2
                        continue
                    if inner_class:
                        if cj == "]":
                            inner_class = False
                        j += 1
                        continue
                    if cj == "[":
                        inner_class = True
                        j += 1
                        continue
                    if cj == "(":
                        depth += 1
                    elif cj == ")":
                        depth -= 1
                    j += 1
                if depth != 0:
                    return
                yield (i, body_start, j - 1, sign, source[body_start : j - 1])
                i = j
                continue
            i += 1

    def _split_top_level(self, body: str, sep: str) -> List[str]:
        parts: List[str] = []
        current: List[str] = []
        depth = 0
        in_class = False
        i = 0
        while i < len(body):
            ch = body[i]
            if ch == "\\":
                current.append(body[i : i + 2])
                i += 2
                continue
            if in_class:
                if ch == "]":
                    in_class = False
                current.append(ch)
                i += 1
                continue
            if ch == "[":
                in_class = True
                current.append(ch)
                i += 1
                continue
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == sep and depth == 0:
                parts.append("".join(current))
                current = []
                i += 1
                continue
            current.append(ch)
            i += 1
        parts.append("".join(current))
        return parts

    def _branch_has_captures(self, branch: str) -> bool:
        i = 0
        in_class = False
        while i < len(branch):
            ch = branch[i]
            if ch == "\\":
                if i + 1 < len(branch) and branch[i + 1].isdigit():
                    return True
                i += 2
                continue
            if in_class:
                if ch == "]":
                    in_class = False
                i += 1
                continue
            if ch == "[":
                in_class = True
                i += 1
                continue
            if ch == "(":
                if branch.startswith("(?:", i):
                    i += 3
                    continue
                if (
                    branch.startswith("(?<=", i)
                    or branch.startswith("(?<!", i)
                    or branch.startswith("(?!", i)
                    or branch.startswith("(?=", i)
                    or branch.startswith("(?#", i)
                ):
                    i += 3
                    continue
                if branch.startswith("(?P<", i) or branch.startswith("(?<", i):
                    return True
                if branch.startswith("(?", i):
                    i += 2
                    continue
                return True
            i += 1
        return False

    def _branch_compiles(self, branch: str, sign: str) -> bool:
        try:
            re.compile("(?<%s%s)" % (sign, branch))
            return True
        except re.error:
            return False

    def _convert_named_groups(self, source: str) -> str:
        source = re.sub(r"\(\?<([A-Za-z_][A-Za-z0-9_]*)>", r"(?P<\1>", source)
        source = re.sub(r"\(\?'([A-Za-z_][A-Za-z0-9_]*)'", r"(?P<\1>", source)
        source = re.sub(r"\\k<([A-Za-z_][A-Za-z0-9_]*)>", r"(?P=\1)", source)
        return source

    # 对 C++ 等语法里的 \g<3> 子表达式调用做近似处理。Python re 不支持
    # Oniguruma 的子表达式调用，直接跳过整条规则会让 C++ 的函数定义、
    # 调用、模板等大量规则失效。这里替换成一个可匹配“简单嵌套内容”的
    # 子模式，让外层规则至少能匹配，具体的内部捕获会有所损失。
    SUBROUTINE_APPROX = (
        r"(?:[^(){}\[\]<>]|\[[^\[\]]*\]|\([^()]*\)|\{[^{}]*\}|<[^<>]*>)*?"
    )

    def _replace_subroutine_calls(self, source: str) -> str:
        if "\\g<" not in source:
            return source
        out: List[str] = []
        i = 0
        in_class = False
        while i < len(source):
            ch = source[i]
            if ch == "\\":
                if i + 1 < len(source) and source[i + 1] == "g" and not in_class:
                    m = re.match(r"\\g<(\d+)>", source[i:])
                    if not m:
                        m = re.match(r"\\g<[A-Za-z_][A-Za-z0-9_]*>", source[i:])
                    if m:
                        out.append(self.SUBROUTINE_APPROX)
                        i += m.end()
                        continue
                out.append(source[i : i + 2])
                i += 2
                continue
            if ch == "[":
                in_class = True
            elif ch == "]":
                in_class = False
            out.append(ch)
            i += 1
        return "".join(out)

    def _translate_escapes(self, source: str) -> str:
        out: List[str] = []
        i = 0
        in_class = False
        while i < len(source):
            ch = source[i]
            if ch == "\\" and i + 1 < len(source):
                nxt = source[i + 1]

                if nxt == "Q":
                    end = source.find("\\E", i + 2)
                    if end < 0:
                        raise UnsupportedRegex("\\Q 缺少 \\E")
                    out.append(re.escape(source[i + 2 : end]))
                    i = end + 2
                    continue

                if nxt == "z":
                    out.append("\\Z")
                    i += 2
                    continue

                if nxt == "G":
                    # 当前扫描位置锚点。真正的“只能在此处匹配”由分词器用
                    # sticky 匹配（regex.match）保证，这里直接去掉。
                    i += 2
                    continue

                if nxt == "h":
                    out.append(" \\t" if in_class else "[ \\t]")
                    i += 2
                    continue

                if nxt == "H":
                    if in_class:
                        raise UnsupportedRegex("字符类内的 \\H 不受支持")
                    out.append("[^ \\t]")
                    i += 2
                    continue

                if nxt == "R":
                    if in_class:
                        raise UnsupportedRegex("字符类内的 \\R 不受支持")
                    out.append("(?:\\r\\n|\\r|\\n)")
                    i += 2
                    continue

                if nxt in ("p", "P"):
                    m = re.match(r"\\([pP])\{([^}]+)\}", source[i:])
                    if not m:
                        raise UnsupportedRegex("无法解析的 \\p 转义")
                    negated = m.group(1) == "P"
                    prop = m.group(2)
                    mapping = self.UNICODE_CLASSES.get(prop)
                    if mapping is None:
                        raise UnsupportedRegex("未知 Unicode 字符属性 %r" % prop)
                    outside, inside = mapping
                    if negated:
                        if in_class:
                            raise UnsupportedRegex("字符类内的 \\P 不受支持")
                        out.append("[^%s]" % inside)
                    else:
                        out.append(inside if in_class else outside)
                    i += m.end()
                    continue

                if nxt == "x" and source.startswith("\\x{", i):
                    m = re.match(r"\\x\{([0-9a-fA-F]+)\}", source[i:])
                    if m:
                        try:
                            out.append(re.escape(chr(int(m.group(1), 16))))
                        except ValueError:
                            raise UnsupportedRegex("无效的 \\x{...}")
                        i += m.end()
                        continue

                out.append(source[i : i + 2])
                i += 2
                continue

            if ch == "[":
                in_class = True
            elif ch == "]":
                in_class = False
            out.append(ch)
            i += 1

        return "".join(out)

    def _handle_python_version(self, source: str) -> str:
        if sys.version_info >= (3, 11):
            return source
        # Python 3.10 及更早版本不支持原子组与占有量词，退化为普通写法。
        source = source.replace("(?>", "(?:")
        return self._strip_possessive_quantifiers(source)

    @staticmethod
    def _strip_possessive_quantifiers(source: str) -> str:
        """把 a*+ / a++ / a?+ / a{2,3}+ 的占有量词退化成普通量词。"""
        out: List[str] = []
        i = 0
        in_class = False
        digits = set("0123456789,")
        while i < len(source):
            ch = source[i]
            if ch == "\\":
                out.append(source[i : i + 2])
                i += 2
                continue
            if in_class:
                if ch == "]":
                    in_class = False
                out.append(ch)
                i += 1
                continue
            if ch == "[":
                in_class = True
                out.append(ch)
                i += 1
                continue

            if ch in "*+?" and i + 1 < len(source) and source[i + 1] == "+":
                out.append(ch)
                i += 2
                continue

            if ch == "}" and i + 1 < len(source) and source[i + 1] == "+":
                k = i - 1
                while k >= 0 and source[k] in digits:
                    k -= 1
                if k >= 0 and source[k] == "{":
                    out.append("}")
                    i += 2
                    continue

            out.append(ch)
            i += 1
        return "".join(out)


# ---------------------------------------------------------------------------
# 语法文件与编译
# ---------------------------------------------------------------------------


@dataclass
class Grammar:
    path: str
    data: Dict[str, Any]
    scope_name: str
    name: str
    file_types: List[str]

    @property
    def display_name(self) -> str:
        return self.name or os.path.basename(self.path)


def load_grammar_file(path: str) -> Grammar:
    path = os.path.abspath(os.path.expanduser(path))
    if not os.path.isfile(path):
        raise AppError("语法文件不存在：%s" % path)
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise AppError("无法读取语法文件：%s（%s）" % (path, exc))

    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    stripped = raw.lstrip()
    try:
        if stripped.startswith(b"<"):
            data = plistlib.loads(raw)
        else:
            data = json.loads(raw.decode("utf-8-sig"))
    except (ValueError, plistlib.InvalidFileException, UnicodeDecodeError) as exc:
        raise AppError("语法文件格式错误：%s（%s）" % (path, exc))

    if isinstance(data, dict) and isinstance(data.get("grammar"), dict):
        outer = data
        data = data["grammar"]
        for key in ("scopeName", "name", "fileTypes"):
            if key not in data and key in outer:
                data[key] = outer[key]
    if not isinstance(data, dict):
        raise AppError("语法文件根节点必须是对象：%s" % path)
    if "patterns" not in data:
        raise AppError("语法文件缺少 patterns：%s" % path)

    scope = data.get("scopeName") or ""
    name = data.get("name") or os.path.splitext(os.path.basename(path))[0]
    file_types_raw = data.get("fileTypes") or []
    if isinstance(file_types_raw, str):
        file_types = [
            x.strip().lstrip(".").lower()
            for x in file_types_raw.split(",")
            if x.strip()
        ]
    elif isinstance(file_types_raw, (list, tuple)):
        file_types = [str(x).lstrip(".").lower() for x in file_types_raw]
    else:
        file_types = []
    return Grammar(path=path, data=data, scope_name=scope, name=name, file_types=file_types)


def split_scope_names(name: Any) -> Tuple[str, ...]:
    """TextMate 的 name 可以是用空格分隔的多个作用域。"""
    if not isinstance(name, str):
        return ()
    return tuple(part for part in name.split() if part)


def normalize_captures(node: Any) -> Dict[int, Tuple[str, ...]]:
    result: Dict[int, Tuple[str, ...]] = {}
    if not isinstance(node, dict):
        return result
    for key, value in node.items():
        try:
            index = int(key)
        except (TypeError, ValueError):
            continue
        if not isinstance(value, dict):
            continue
        scopes = split_scope_names(value.get("name"))
        if scopes:
            result[index] = scopes
    return result


class RuleGroup:
    """repository 里的一个规则容器。

    语法中的 include 图可以是递归的（例如类型语法里 type -> object type ->
    type）。如果编译时就把 include 摊平成列表，递归处只能二选一：无限展开，
    或者丢掉整棵子树。这里保留一张可变的“组”图，等所有组都填好之后，在真正
    分词前再做一次扁平化，递归处由扁平化时的栈来截断。
    """

    __slots__ = ("key", "items")

    def __init__(self, key: Any) -> None:
        self.key = key
        self.items: List[Any] = []  # Rule 或 RuleGroup


def flatten_rules(items: Sequence[Any], stack: Optional[set] = None) -> List["Rule"]:
    """把嵌套的 Rule/RuleGroup 摊平成有序、去重的 Rule 列表。"""
    if stack is None:
        stack = set()
    result: List[Rule] = []
    seen = set()

    def visit(sequence: Sequence[Any]) -> None:
        for item in sequence:
            if isinstance(item, RuleGroup):
                if item in stack:
                    # 递归 include：截断，避免无限展开。
                    continue
                stack.add(item)
                visit(item.items)
                stack.discard(item)
            else:
                if id(item) not in seen:
                    seen.add(id(item))
                    result.append(item)

    visit(items)
    return result


class Rule:
    """一条已编译的 TextMate 规则。"""

    __slots__ = (
        "kind",
        "name_scopes",
        "content_scopes",
        "captures",
        "capture_patterns",
        "scan_source",
        "scan_re",
        "scan_re_rest",
        "end_source",
        "end_re",
        "end_re_rest",
        "end_captures",
        "end_capture_patterns",
        "end_has_backrefs",
        "child_items",
        "children",
        "apply_end_last",
        "anchored_start",
        "sticky",
        "label",
    )

    def __init__(self, kind: str) -> None:
        self.kind = kind  # "match" | "begin"
        self.name_scopes: Tuple[str, ...] = ()
        self.content_scopes: Tuple[str, ...] = ()
        self.captures: Dict[int, Tuple[str, ...]] = {}
        self.capture_patterns: Dict[int, List[Any]] = {}
        self.scan_source: str = ""
        self.scan_re: Any = None
        self.scan_re_rest: Any = None
        self.end_source: Optional[str] = None
        self.end_re: Any = None
        self.end_re_rest: Any = None
        self.end_captures: Dict[int, Tuple[str, ...]] = {}
        self.end_capture_patterns: Dict[int, List[Any]] = {}
        self.end_has_backrefs = False
        self.child_items: List[Any] = []
        self.children: Optional[List["Rule"]] = None
        self.apply_end_last = False
        self.anchored_start = False
        self.sticky = False
        self.label = ""

    @property
    def name(self) -> str:
        return " ".join(self.name_scopes)

    def get_children(self) -> List["Rule"]:
        if self.children is None:
            self.children = flatten_rules(self.child_items)
        return self.children

    def scan_regex(self, line_no: int) -> Any:
        # \A 只允许在第一行匹配；第二行起使用把 \A 换成 (?!) 的版本，
        # 但规则本身仍然参与匹配（C++ 语法把 \A 用在分隔符的或分支里）。
        if line_no > 0 and self.scan_re_rest is not None:
            return self.scan_re_rest
        return self.scan_re


class GrammarCompiler:
    """把语法 JSON 编译成规则图，再在分词前扁平化。"""

    def __init__(self, grammar: Grammar, verbose: bool = False) -> None:
        self.grammar = grammar
        self.verbose = verbose
        self.translator = RegexTranslator()
        repo = grammar.data.get("repository")
        self.repo: Dict[str, Any] = repo if isinstance(repo, dict) else {}
        self.warnings: List[str] = []
        self._warned_messages = set()
        self._groups: Dict[str, RuleGroup] = {}
        self._root_group = RuleGroup(("root",))
        self.root_rules: List[Rule] = []
        self._compile_root()

    # -- 编译入口 ---------------------------------------------------------

    def _compile_root(self) -> None:
        patterns = self.grammar.data.get("patterns") or []
        self._root_group.items = self._compile_items(patterns, "根 patterns")
        self.root_rules = flatten_rules([self._root_group])

        if not self.root_rules:
            if self.grammar.scope_name == "text.plain":
                return
            raise AppError("语法文件没有编译出任何可用规则：%s" % self.grammar.path)

    def _compile_items(self, items: Any, label: str) -> List[Any]:
        if not isinstance(items, list):
            return []
        result: List[Any] = []
        for item in items:
            result.extend(self._rules_from_item(item, label))
        return result

    def _rules_from_item(self, item: Any, label: str) -> List[Any]:
        if not isinstance(item, dict):
            self._warn("忽略非对象规则（%s）" % label)
            return []

        if "include" in item:
            return self._include(str(item.get("include")), label)

        if "match" in item:
            rule = self._make_rule(item, "match", label)
            return [rule] if rule else []

        if "begin" in item:
            rule = self._make_rule(item, "begin", label)
            return [rule] if rule else []

        if "patterns" in item:
            # 内联容器：保留它的子项，让扁平化阶段再展开。
            if isinstance(item.get("name"), str) and self.verbose:
                self._warn("内联容器的作用域 %r 未单独处理（%s）" % (item.get("name"), label))
            return self._compile_items(item.get("patterns"), label)

        return []

    def _compile_capture_patterns(
        self, node: Any, label: str
    ) -> Dict[int, List[Any]]:
        """编译 captures[N].patterns（捕获区间内的二次分词规则）。"""
        result: Dict[int, List[Any]] = {}
        if not isinstance(node, dict):
            return result
        for key, value in node.items():
            if not isinstance(value, dict):
                continue
            patterns = value.get("patterns")
            if not isinstance(patterns, list):
                continue
            try:
                index = int(key)
            except (TypeError, ValueError):
                continue
            items = self._compile_items(patterns, "%s[%s]" % (label, key))
            rules = flatten_rules(items)
            if rules:
                result[index] = rules
        return result

    def _include(self, target: str, label: str) -> List[Any]:
        target = target.strip()
        if target in ("$self", "$base"):
            return [self._root_group]

        if target.startswith("#"):
            return [self._get_repo_group(target[1:], label)]

        # 其它 scopeName 的外部语法。默认不加载；这些通常是嵌入的
        # 汇编/GLSL/正则等语法，普通 C++ 代码用不到。只在 -v 下提示。
        if self.verbose:
            self._warn_once("忽略外部语法 include: %s（%s）" % (target, label))
        return []

    def _get_repo_group(self, key: str, label: str) -> RuleGroup:
        group = self._groups.get(key)
        if group is not None:
            return group

        group = RuleGroup(("repo", key))
        self._groups[key] = group

        entry = self.repo.get(key)
        if entry is None:
            self._warn("找不到 repository 条目 #%s（%s）" % (key, label))
            return group

        if isinstance(entry, dict) and (
            "match" in entry or "begin" in entry or "include" in entry
        ):
            group.items = self._rules_from_item(entry, "#" + key)
        elif isinstance(entry, dict) and "patterns" in entry:
            if isinstance(entry.get("name"), str):
                self._warn_once("repository 容器 #%s 的 name 未单独处理" % key)
            group.items = self._compile_items(entry.get("patterns"), "#" + key)
        else:
            self._warn("repository 条目 #%s 没有可识别的规则" % key)

        return group

    # -- 单条规则 ---------------------------------------------------------

    def _make_rule(self, item: Dict[str, Any], kind: str, label: str) -> Optional[Rule]:
        rule = Rule(kind)
        rule.label = label
        rule.name_scopes = split_scope_names(item.get("name"))
        content_name_scopes = split_scope_names(item.get("contentName"))
        # VSCode/TextMate：同时存在 name 与 contentName 时，内容会同时带上
        # 两者（先是 name，再是 contentName）；分隔符只带 name。
        rule.content_scopes = (
            rule.name_scopes + content_name_scopes
            if content_name_scopes
            else rule.name_scopes
        )
        if kind == "begin":
            # begin/end 规则的 beginCaptures 才作用于起始分隔符；
            # 少数语法把 captures 当作 beginCaptures 用，这里兼容一下。
            capture_node = item.get("beginCaptures")
            if capture_node is None:
                capture_node = item.get("captures")
            rule.captures = normalize_captures(capture_node)
            rule.capture_patterns = self._compile_capture_patterns(
                capture_node, label + " > beginCaptures"
            )
        else:
            rule.captures = normalize_captures(item.get("captures"))
            rule.capture_patterns = self._compile_capture_patterns(
                item.get("captures"), label + " > captures"
            )
        rule.apply_end_last = bool(item.get("applyEndPatternLast"))

        scan_source = item.get("match") if kind == "match" else item.get("begin")
        if not isinstance(scan_source, str):
            self._warn("忽略缺少 %s 的规则（%s）" % ("match" if kind == "match" else "begin", label))
            return None

        try:
            rule.scan_re = self.translator.compile(scan_source)
        except UnsupportedRegex as exc:
            self._warn(
                "跳过无法转换的正则（%s，%s）：%s" % (label, rule.name or "无作用域", exc)
            )
            self._report_regex_failure(scan_source, exc)
            return None
        if RegexTranslator.has_unescaped(scan_source, "\\g<"):
            self._warn_once(
                "语法使用了 \\g<...> 子表达式调用，已用近似子模式处理（部分内部捕获可能丢失）"
            )
        rule.scan_source = scan_source
        rule.anchored_start = RegexTranslator.has_unescaped(scan_source, "\\A")
        rule.sticky = RegexTranslator.has_unescaped(scan_source, "\\G")
        if rule.anchored_start:
            try:
                rule.scan_re_rest = self.translator.compile_without_start_anchor(
                    scan_source
                )
            except UnsupportedRegex as exc:
                self._warn(
                    "第 2 行起的 \\A 变体无法编译（%s，%s）：%s"
                    % (label, rule.name or "无作用域", exc)
                )

        if kind == "begin":
            end_source = item.get("end")
            while_source = item.get("while")
            if not isinstance(end_source, str) and isinstance(while_source, str):
                end_source = while_source
                self._warn_once("while 规则按 end 规则近似处理（%s）" % label)
            if not isinstance(end_source, str):
                self._warn("忽略缺少 end 的 begin 规则（%s）" % label)
                return None

            rule.end_source = end_source
            if RegexTranslator.has_unescaped(end_source, "\\g<"):
                self._warn_once(
                    "语法使用了 \\g<...> 子表达式调用，已用近似子模式处理（部分内部捕获可能丢失）"
                )
            rule.end_captures = normalize_captures(item.get("endCaptures"))
            rule.end_capture_patterns = self._compile_capture_patterns(
                item.get("endCaptures"), label + " > endCaptures"
            )
            rule.end_has_backrefs = bool(re.search(r"\\[1-9]", end_source))
            if not rule.end_has_backrefs:
                try:
                    rule.end_re = self.translator.compile(end_source)
                except UnsupportedRegex as exc:
                    self._warn(
                        "跳过 end 正则无法转换的规则（%s，%s）：%s"
                        % (label, rule.name or "无作用域", exc)
                    )
                    self._report_regex_failure(end_source, exc)
                    return None
                if RegexTranslator.has_unescaped(end_source, "\\A"):
                    try:
                        rule.end_re_rest = self.translator.compile_without_start_anchor(
                            end_source
                        )
                    except UnsupportedRegex:
                        rule.end_re_rest = None

            if "patterns" in item:
                rule.child_items = self._compile_items(
                    item.get("patterns"), label + " > 内容"
                )
            else:
                # TextMate 规定：没有 patterns 的 begin/end 块内部不再细分。
                rule.child_items = []
            rule.children = None

            # While 规则本应“循环匹配”，这里按普通 begin/end 处理；只有极少
            # 数语法使用 while，遇到时给出提示。
            if isinstance(item.get("while"), str):
                self._warn_once("while 规则仅做近似处理（%s）" % label)

        return rule

    # -- 辅助 -------------------------------------------------------------

    def _warn(self, message: str) -> None:
        self.warnings.append(message)

    def _warn_once(self, message: str) -> None:
        if message not in self._warned_messages:
            self._warned_messages.add(message)
            self.warnings.append(message)

    def _report_regex_failure(self, source: str, exc: Exception) -> None:
        if any(existing == source for existing, _ in self.translator.failures):
            return
        snippet = source.replace("\n", "\\n")
        if len(snippet) > 160:
            snippet = snippet[:157] + "..."
        self.translator.failures.append((source, "%s :: %s" % (exc, snippet)))

    @property
    def regex_failures(self) -> List[Tuple[str, str]]:
        return self.translator.failures


def resolve_backreferences(source: str, match: "re.Match[str]") -> str:
    """把 end 正则里的 \\1..\\9 替换成 begin 匹配到的实际文本。"""
    out: List[str] = []
    i = 0
    while i < len(source):
        ch = source[i]
        if ch == "\\" and i + 1 < len(source):
            nxt = source[i + 1]
            if nxt.isdigit() and nxt != "0":
                index = int(nxt)
                try:
                    text = match.group(index)
                except IndexError:
                    text = None
                if text is not None:
                    out.append(re.escape(text))
                    i += 2
                    continue
            out.append(source[i : i + 2])
            i += 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


# ---------------------------------------------------------------------------
# 分词器
# ---------------------------------------------------------------------------


_DYNAMIC_SCOPE_RE = re.compile(r"\$(?:\{(\d+)\}|(\d+))")


def _resolve_dynamic_scopes(
    scopes: Tuple[str, ...], match: Optional["re.Match[str]"]
) -> Tuple[str, ...]:
    """替换作用域名里的 $1/$2... 动态占位符（C++ 语法常用）。"""
    if not scopes or match is None:
        return scopes
    if not any("$" in scope for scope in scopes):
        return scopes

    def replace(match_group: "re.Match[str]") -> str:
        index = int(match_group.group(1) or match_group.group(2))
        try:
            value = match.group(index)
        except IndexError:
            value = None
        return value if isinstance(value, str) else ""

    return tuple(_DYNAMIC_SCOPE_RE.sub(replace, scope) for scope in scopes)


@dataclass
class Token:
    start: int
    end: int
    scopes: Tuple[str, ...]


class Context:
    """一个 begin/end 规则压栈后产生的上下文。"""

    __slots__ = (
        "children",
        "end_re",
        "end_re_rest",
        "end_captures",
        "end_capture_patterns",
        "name",
        "content_scope",
        "has_content_scope",
        "apply_end_last",
        "child_cache",
        "end_cache",
    )

    def __init__(
        self,
        children: List[Rule],
        end_re: Any,
        end_re_rest: Any,
        end_captures: Dict[int, Tuple[str, ...]],
        end_capture_patterns: Dict[int, List[Any]],
        name_scopes: Tuple[str, ...],
        content_scopes: Tuple[str, ...],
        apply_end_last: bool,
    ) -> None:
        self.children = children
        self.end_re = end_re
        self.end_re_rest = end_re_rest
        self.end_captures = end_captures
        self.end_capture_patterns = end_capture_patterns
        self.name = name_scopes
        self.content_scope = content_scopes
        self.has_content_scope = bool(content_scopes)
        self.apply_end_last = apply_end_last
        self.child_cache: List[Any] = []
        self.end_cache: Any = _UNSET
        self.reset_line_cache()

    def reset_line_cache(self) -> None:
        self.child_cache = [_UNSET] * len(self.children)
        self.end_cache = _UNSET


class Tokenizer:
    def __init__(
        self,
        compiler: GrammarCompiler,
        grammar: Grammar,
        verbose: bool = False,
    ) -> None:
        self.compiler = compiler
        self.grammar = grammar
        self.verbose = verbose
        self.scopes: List[str] = [grammar.scope_name] if grammar.scope_name else []
        self.stack: List[Context] = [
            Context(
                children=compiler.root_rules,
                end_re=None,
                end_re_rest=None,
                end_captures={},
                end_capture_patterns={},
                name_scopes=(),
                content_scopes=(grammar.scope_name,) if grammar.scope_name else (),
                apply_end_last=False,
            )
        ]
        self.tokens: List[Token] = []
        self.line_no = 0
        self._fallback_end = re.compile(r"(?=$)")
        self._warned: set = set()
        self.event_count = 0
        self.anchor_pos = -1
        self._initial_anchor: Optional[int] = None
        self._capture_depth = 0

    # -- 对外接口 ---------------------------------------------------------

    def tokenize(self, text: str) -> List[List[Token]]:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        lines = text.split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        if not lines:
            lines = [""]

        result: List[List[Token]] = []
        for line_no, line in enumerate(lines):
            self.line_no = line_no
            result.append(self.tokenize_line(line))
        return result

    def tokenize_line(self, line: str) -> List[Token]:
        self.tokens = []
        self.anchor_pos = (
            self._initial_anchor if self._initial_anchor is not None else -1
        )
        # 所有仍处于栈中的规则都要清空当前行的搜索缓存。
        for context in self.stack:
            context.reset_line_cache()

        pos = 0
        events = 0
        stalls = 0
        line_len = len(line)

        while True:
            events += 1
            self.event_count += 1
            if events > MAX_EVENTS_PER_LINE:
                self._warn("单行分词事件过多，已截断：第 %d 行" % (self.line_no + 1))
                break

            context = self.stack[-1]
            event = self._find_event(context, line, pos)
            if event is None:
                if pos < line_len:
                    self._add(pos, line_len, tuple(self.scopes))
                break

            kind, rule, match = event
            start = match.start()
            if start > pos:
                self._add(pos, start, tuple(self.scopes))
            elif start < pos:
                # 理论上不会发生；保护性修正。
                start = pos

            depth_before = len(self.stack)
            if kind == "end":
                new_pos = self._handle_end(context, match)
            elif kind == "match":
                self._emit_with_captures(
                    match,
                    tuple(self.scopes),
                    rule.name_scopes,
                    rule.captures,
                    rule.capture_patterns,
                )
                new_pos = match.end()
            else:
                new_pos = self._handle_begin(rule, match)
                if kind == "begin":
                    self.anchor_pos = new_pos

            progressed = new_pos > pos or len(self.stack) != depth_before
            pos = max(new_pos, pos)
            if pos > line_len:
                pos = line_len

            if progressed:
                stalls = 0
            else:
                # 零宽规则：给同一位置几次机会，然后强制前进一个字符。
                stalls += 1
                if stalls > 3:
                    if pos < line_len:
                        self._add(pos, pos + 1, tuple(self.scopes))
                        pos += 1
                        stalls = 0
                    else:
                        break

        return self.tokens

    # -- 查找下一个事件 ---------------------------------------------------

    def _find_event(
        self, context: Context, line: str, pos: int
    ) -> Optional[Tuple[str, Optional[Rule], Any]]:
        end_match = None
        if context.end_re is not None:
            end_match = self._cached_end_search(context, line, pos)

        best_match = None
        best_rule = None
        best_index = -1
        sticky_match = None
        sticky_rule = None
        sticky_index = -1

        for index, rule in enumerate(context.children):
            if rule.sticky:
                # \G 只允许在当前上下文的锚点位置匹配；vscode-textmate 的
                # anchor 不是任意当前位置，否则函数头的 \G ? 会在行尾重复进入。
                if self.anchor_pos != pos:
                    continue
                if sticky_match is None:
                    candidate = rule.scan_regex(self.line_no).match(line, pos)
                    if candidate is not None:
                        sticky_match = candidate
                        sticky_rule = rule
                        sticky_index = index
                continue

            match = self._cached_child_search(context, index, rule, line, pos)
            if match is None:
                continue
            if best_match is None or match.start() < best_match.start():
                best_match = match
                best_rule = rule
                best_index = index

        # 在“普通子规则”和“粘性子规则”之间选出位置最靠前、序号最小的一个。
        if best_match is None:
            child_match, child_rule = sticky_match, sticky_rule
        elif sticky_match is None:
            child_match, child_rule = best_match, best_rule
        elif best_match.start() > pos:
            child_match, child_rule = sticky_match, sticky_rule
        elif best_match.start() == pos and sticky_index < best_index:
            child_match, child_rule = sticky_match, sticky_rule
        else:
            child_match, child_rule = best_match, best_rule

        if end_match is None and child_match is None:
            return None
        if end_match is None:
            return self._kind_for(child_rule), child_rule, child_match
        if child_match is None:
            return ("end", None, end_match)

        if end_match.start() < child_match.start():
            return ("end", None, end_match)
        if end_match.start() > child_match.start():
            return self._kind_for(child_rule), child_rule, child_match

        # 同一位置：默认 end 优先，除非 applyEndPatternLast。
        if context.apply_end_last:
            return self._kind_for(child_rule), child_rule, child_match
        return ("end", None, end_match)

    @staticmethod
    def _kind_for(rule: Rule) -> str:
        return "begin" if rule.kind == "begin" else "match"

    def _cached_child_search(
        self, context: Context, index: int, rule: Rule, line: str, pos: int
    ) -> Any:
        cached = context.child_cache[index]
        if cached is not _UNSET:
            if cached is None:
                return None
            if cached.start() >= pos:
                return cached
        match = rule.scan_regex(self.line_no).search(line, pos)
        context.child_cache[index] = match
        return match

    def _cached_end_search(self, context: Context, line: str, pos: int) -> Any:
        cached = context.end_cache
        if cached is not _UNSET:
            if cached is None:
                return None
            if cached.start() >= pos:
                return cached
        regex = context.end_re
        if self.line_no > 0 and context.end_re_rest is not None:
            regex = context.end_re_rest
        match = regex.search(line, pos)
        context.end_cache = match
        return match

    # -- 事件处理 ---------------------------------------------------------

    def _handle_begin(self, rule: Rule, match: "re.Match[str]") -> int:
        self._emit_with_captures(
            match,
            tuple(self.scopes),
            rule.name_scopes,
            rule.captures,
            rule.capture_patterns,
        )

        end_re = rule.end_re
        end_re_rest = rule.end_re_rest
        if rule.end_has_backrefs:
            try:
                resolved = resolve_backreferences(rule.end_source or "", match)
                end_re = self.compiler.translator.compile(resolved)
                end_re_rest = None
                if RegexTranslator.has_unescaped(resolved, "\\A"):
                    try:
                        end_re_rest = self.compiler.translator.compile_without_start_anchor(
                            resolved
                        )
                    except UnsupportedRegex:
                        end_re_rest = None
            except UnsupportedRegex as exc:
                self._warn("end 反引用展开失败，规则在本行末尾结束：%s" % exc)
                end_re = None
                end_re_rest = None

        if end_re is None:
            # 没有可用 end 时，避免把后续整个文件都吞进当前作用域。
            end_re = self._fallback_end
            end_re_rest = None

        content_scopes = _resolve_dynamic_scopes(
            rule.content_scopes or rule.name_scopes, match
        )
        context = Context(
            children=rule.get_children(),
            end_re=end_re,
            end_re_rest=end_re_rest,
            end_captures=rule.end_captures,
            end_capture_patterns=rule.end_capture_patterns,
            name_scopes=rule.name_scopes,
            content_scopes=content_scopes,
            apply_end_last=rule.apply_end_last,
        )
        self.stack.append(context)
        if content_scopes:
            self.scopes.extend(content_scopes)
        return match.end()

    def _handle_end(self, context: Context, match: "re.Match[str]") -> int:
        base = list(self.scopes)
        if context.has_content_scope and base:
            del base[-len(context.content_scope) :]
        self._emit_with_captures(
            match,
            tuple(base),
            context.name,
            context.end_captures,
            context.end_capture_patterns,
        )
        self.stack.pop()
        if context.has_content_scope and self.scopes:
            del self.scopes[-len(context.content_scope) :]
        return match.end()

    # -- token 生成 -------------------------------------------------------

    def _add(self, start: int, end: int, scopes: Tuple[str, ...]) -> None:
        if end <= start:
            return
        if self.tokens:
            last = self.tokens[-1]
            if last.end == start and last.scopes == scopes:
                last.end = end
                return
        self.tokens.append(Token(start, end, scopes))

    def _retokenize_fragment(
        self, text: str, rules: List[Any], base_scopes: Tuple[str, ...]
    ) -> List[Token]:
        """在一个捕获区间内用 captures[N].patterns 再做一次分词。"""
        if not text or not rules:
            return []
        child = Tokenizer(self.compiler, self.grammar, self.verbose)
        child.stack = [
            Context(
                children=rules,
                end_re=None,
                end_re_rest=None,
                end_captures={},
                end_capture_patterns={},
                name_scopes=(),
                content_scopes=base_scopes,
                apply_end_last=False,
            )
        ]
        child.scopes = list(base_scopes)
        child.line_no = -1
        child.anchor_pos = 0
        child._initial_anchor = 0
        child._capture_depth = self._capture_depth + 1
        child.tokenize_line(text)
        return child.tokens

    def _emit_with_captures(
        self,
        match: "re.Match[str]",
        base_scopes: Tuple[str, ...],
        rule_name: Tuple[str, ...],
        captures: Dict[int, Tuple[str, ...]],
        capture_patterns: Optional[Dict[int, List[Any]]] = None,
    ) -> None:
        start, end = match.start(), match.end()
        if end <= start:
            return

        resolved_rule_name = _resolve_dynamic_scopes(rule_name, match)
        layers: List[Tuple[int, int, Tuple[str, ...]]] = []
        if resolved_rule_name:
            layers.append((start, end, resolved_rule_name))
        if captures:
            # captures[0] 是整个匹配的作用域，应该位于其他捕获分组的外层。
            if 0 in captures:
                scopes = _resolve_dynamic_scopes(captures[0], match)
                if scopes and scopes != resolved_rule_name:
                    layers.append((start, end, scopes))
            for index in sorted(captures):
                if index == 0:
                    continue
                try:
                    group_start = match.start(index)
                    group_end = match.end(index)
                except IndexError:
                    continue
                if group_start < 0 or group_end <= group_start:
                    continue
                scopes = _resolve_dynamic_scopes(captures[index], match)
                if scopes and scopes != resolved_rule_name:
                    layers.append((group_start, group_end, scopes))

        # 捕获区间内的二次分词（captures[N].patterns）。C++ 语法用它给
        # 数字、类型、参数等分配更细的作用域。
        if capture_patterns and self._capture_depth < 4:
            for index, rules in capture_patterns.items():
                if not rules:
                    continue
                try:
                    group_start = match.start(index)
                    group_end = match.end(index)
                except IndexError:
                    continue
                if group_start < 0 or group_end <= group_start:
                    continue
                capture_scopes = _resolve_dynamic_scopes(
                    captures.get(index, ()), match
                )
                child_base = base_scopes + resolved_rule_name + capture_scopes
                child_tokens = self._retokenize_fragment(
                    match.string[group_start:group_end], rules, child_base
                )
                prefix_len = len(child_base)
                for token in child_tokens:
                    suffix = token.scopes[prefix_len:]
                    if suffix and token.end > token.start:
                        layers.append(
                            (
                                group_start + token.start,
                                group_start + token.end,
                                suffix,
                            )
                        )

        points = {start, end}
        for layer_start, layer_end, _ in layers:
            points.add(max(layer_start, start))
            points.add(min(layer_end, end))
        ordered = sorted(p for p in points if start <= p <= end)

        for left, right in zip(ordered, ordered[1:]):
            if right <= left:
                continue
            names: List[str] = []
            for layer_start, layer_end, scopes in layers:
                if layer_start <= left and right <= layer_end:
                    names.extend(scopes)
            self._add(left, right, base_scopes + tuple(names))

    def _warn(self, message: str) -> None:
        if message not in self._warned:
            self._warned.add(message)
            _eprint("警告: " + message)


# ---------------------------------------------------------------------------
# Node + vscode-textmate / Oniguruma 后端（可选）
# ---------------------------------------------------------------------------


def node_backend_status() -> Tuple[bool, str]:
    """检查 Node 分词后端是否可用，返回 (可用, 原因/路径)。"""
    node = shutil.which("node")
    if not node:
        return False, "找不到 node"
    script = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "node", "tokenize.js"
    )
    if not os.path.isfile(script):
        return False, "缺少 node/tokenize.js"
    modules = os.path.join(os.path.dirname(script), "node_modules")
    for package in ("vscode-textmate", "vscode-oniguruma"):
        if not os.path.isdir(os.path.join(modules, package)):
            return False, "缺少 node 依赖：%s" % package
    return True, node


def tokenize_with_node(
    grammar: Grammar, text: str, verbose: bool = False, timeout: int = 300
) -> List[List[Token]]:
    """调用 node/tokenize.js 做精确的 TextMate 分词。

    Python re 无法支持 Oniguruma 的 \\g<...> 子表达式调用等特性；这个后端
    直接使用 VSCode 同款的 vscode-textmate + vscode-oniguruma，作用域与
    VSCode 一致。需要先在 node/ 目录执行 npm install。
    """
    node = shutil.which("node")
    if not node:
        raise AppError(
            "找不到 node 可执行文件。--node-tokenizer 需要 Node.js；"
            "请先安装 Node，或去掉该参数使用内置分词器。"
        )

    script = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "node", "tokenize.js"
    )
    if not os.path.isfile(script):
        raise AppError("找不到 Node 分词脚本：%s" % script)
    if not grammar.scope_name:
        raise AppError("语法文件没有 scopeName，Node 分词器无法加载。")

    env = os.environ.copy()
    module_paths = []
    script_node_modules = os.path.join(os.path.dirname(script), "node_modules")
    parent_node_modules = os.path.join(
        os.path.dirname(os.path.dirname(script)), "node_modules"
    )
    if os.path.isdir(script_node_modules):
        module_paths.append(script_node_modules)
    if os.path.isdir(parent_node_modules):
        module_paths.append(parent_node_modules)
    if env.get("NODE_PATH"):
        module_paths.append(env["NODE_PATH"])
    if module_paths:
        env["NODE_PATH"] = os.pathsep.join(module_paths)

    command = [
        node,
        script,
        os.path.abspath(grammar.path),
        grammar.scope_name,
    ]
    try:
        proc = subprocess.run(
            command,
            input=text,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            timeout=timeout,
            env=env,
        )
    except subprocess.TimeoutExpired:
        raise AppError("Node 分词超时（%d 秒）：%s" % (timeout, grammar.path))
    except OSError as exc:
        raise AppError("无法启动 Node 分词器：%s" % exc)

    if proc.returncode != 0:
        message = (proc.stderr or "").strip() or "Node 分词器没有输出错误信息。"
        if "Cannot find module" in message:
            message += "\n请在 node 目录执行：npm install"
        raise AppError("Node 分词失败：\n%s" % message)

    if verbose and proc.stderr.strip():
        _eprint("Node 分词器提示：")
        for line in proc.stderr.strip().splitlines():
            _eprint("  " + line)

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise AppError("无法解析 Node 分词结果：%s" % exc)
    if not isinstance(data, list):
        raise AppError("Node 分词结果格式错误：期望行数组。")

    result: List[List[Token]] = []
    for line_tokens in data:
        tokens: List[Token] = []
        if isinstance(line_tokens, list):
            for item in line_tokens:
                if not isinstance(item, dict):
                    continue
                try:
                    start = int(item.get("start", 0))
                    end = int(item.get("end", start))
                except (TypeError, ValueError):
                    continue
                if end <= start:
                    continue
                scopes = item.get("scopes") or []
                tokens.append(
                    Token(start, end, tuple(str(scope) for scope in scopes))
                )
        result.append(tokens)
    return result


# ---------------------------------------------------------------------------
# 主题
# ---------------------------------------------------------------------------


FONT_STYLE_NAMES = ("bold", "italic", "underline", "strikethrough")


def parse_font_style(value: Any) -> Optional[Tuple[str, ...]]:
    """解析 VSCode/tmTheme 的 fontStyle。

    None 表示“这条规则没有设置字体样式”；空元组表示明确重置为普通字体。
    """
    if value is None:
        return None
    if isinstance(value, (list, tuple)):
        text = " ".join(str(x) for x in value)
    elif isinstance(value, str):
        text = value
    else:
        return None

    text = text.strip().lower()
    if not text or text in ("none", "normal"):
        return ()

    result: List[str] = []
    for part in re.split(r"[\s,]+", text):
        if part in FONT_STYLE_NAMES and part not in result:
            result.append(part)
    return tuple(result)


@dataclass
class ThemeRule:
    selectors: Tuple[Tuple[str, ...], ...]
    color: Optional[str]
    font_style: Optional[Tuple[str, ...]]
    order: int


class Theme:
    def __init__(
        self,
        name: str,
        background: str,
        foreground: str,
        rules: Sequence[ThemeRule],
        source: str = "",
        default_style: Tuple[str, ...] = (),
    ) -> None:
        self.name = name
        self.background = background
        self.foreground = foreground
        self.rules = list(rules)
        self.source = source
        self.default_style = tuple(default_style)
        self._cache: Dict[Tuple[str, ...], Tuple[str, Tuple[str, ...]]] = {}

    def resolve(self, scopes: Tuple[str, ...]) -> Tuple[str, Tuple[str, ...]]:
        """返回 (颜色, 字体样式)。颜色和样式分别按作用域向内查找。"""
        if not scopes:
            return self.foreground, self.default_style

        cached = self._cache.get(scopes)
        if cached is not None:
            return cached

        color: Optional[str] = None
        style: Optional[Tuple[str, ...]] = None

        # 从最内层作用域向外找。颜色和字样式独立继承：某条规则只设置
        # fontStyle 时，颜色仍可来自更外层的规则，反之亦然。
        for index in range(len(scopes) - 1, -1, -1):
            best_color_rule: Optional[ThemeRule] = None
            best_color_spec = (-1, -1)
            best_color_order = -1
            best_style_rule: Optional[ThemeRule] = None
            best_style_spec = (-1, -1)
            best_style_order = -1

            for rule in self.rules:
                for selector in rule.selectors:
                    if not self._selector_matches(selector, scopes, index):
                        continue
                    spec = (len(selector), sum(len(part.split(".")) for part in selector))

                    if color is None and rule.color is not None:
                        if spec > best_color_spec or (
                            spec == best_color_spec and rule.order > best_color_order
                        ):
                            best_color_rule = rule
                            best_color_spec = spec
                            best_color_order = rule.order

                    if style is None and rule.font_style is not None:
                        if spec > best_style_spec or (
                            spec == best_style_spec and rule.order > best_style_order
                        ):
                            best_style_rule = rule
                            best_style_spec = spec
                            best_style_order = rule.order

            if color is None and best_color_rule is not None:
                color = best_color_rule.color
            if style is None and best_style_rule is not None:
                style = best_style_rule.font_style
            if color is not None and style is not None:
                break

        if color is None:
            color = self.foreground
        if style is None:
            style = self.default_style

        result = (color, style)
        self._cache[scopes] = result
        return result

    def color_for(self, scopes: Tuple[str, ...]) -> str:
        return self.resolve(scopes)[0]

    @staticmethod
    def _scope_matches(selector: str, scope: str) -> bool:
        return scope == selector or scope.startswith(selector + ".")

    def _selector_matches(
        self, selector: Tuple[str, ...], scopes: Tuple[str, ...], end_index: int
    ) -> bool:
        if not selector:
            return False
        if not self._scope_matches(selector[-1], scopes[end_index]):
            return False
        # 前面的部分必须按顺序出现在更外层的作用域里。
        j = end_index - 1
        for part in reversed(selector[:-1]):
            while j >= 0 and not self._scope_matches(part, scopes[j]):
                j -= 1
            if j < 0:
                return False
            j -= 1
        return True


def _selector_tuple(text: str) -> Optional[Tuple[str, ...]]:
    text = text.strip()
    if not text:
        return None
    # TextMate 选择器用空格表示后代关系，用 > 的写法也兼容一下。
    text = text.replace(">", " ")
    parts = tuple(part for part in text.split() if part)
    return parts or None


def _normalize_color(value: Any, background: Optional[str] = None) -> Optional[str]:
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text.lower() in ("none", "transparent"):
        return None
    if text.startswith("#"):
        hex_part = text[1:]
        if len(hex_part) == 3:
            hex_part = "".join(ch * 2 for ch in hex_part)
        elif len(hex_part) == 4:
            hex_part = "".join(ch * 2 for ch in hex_part)
        if len(hex_part) == 6:
            return "#" + hex_part
        if len(hex_part) == 8:
            # #RRGGBBAA：与背景混合成不透明颜色。
            try:
                r = int(hex_part[0:2], 16)
                g = int(hex_part[2:4], 16)
                b = int(hex_part[4:6], 16)
                a = int(hex_part[6:8], 16) / 255.0
            except ValueError:
                return None
            bg = (0, 0, 0)
            if background and background.startswith("#") and len(background) == 7:
                try:
                    bg = (
                        int(background[1:3], 16),
                        int(background[3:5], 16),
                        int(background[5:7], 16),
                    )
                except ValueError:
                    pass
            blended = tuple(
                int(round(fg * a + base * (1.0 - a)))
                for fg, base in zip((r, g, b), bg)
            )
            return "#%02X%02X%02X" % blended
        return None

    names = {
        "black": "#000000",
        "white": "#FFFFFF",
        "red": "#FF0000",
        "green": "#008000",
        "blue": "#0000FF",
        "yellow": "#FFFF00",
        "cyan": "#00FFFF",
        "magenta": "#FF00FF",
        "gray": "#808080",
        "grey": "#808080",
        "orange": "#FFA500",
        "purple": "#800080",
        "pink": "#FFC0CB",
        "brown": "#A52A2A",
    }
    return names.get(text.lower())


def _theme_from_parts(
    name: str,
    background: str,
    foreground: str,
    entries: Sequence[Tuple[Any, ...]],
    source: str = "",
    default_style: Tuple[str, ...] = (),
) -> Theme:
    rules: List[ThemeRule] = []
    order = 0
    for entry in entries:
        if not entry:
            continue
        scope_text = entry[0]
        color = entry[1] if len(entry) > 1 else None
        font_style = entry[2] if len(entry) > 2 else None
        if font_style is not None and not isinstance(font_style, tuple):
            font_style = parse_font_style(font_style)
        if not isinstance(scope_text, str) or (color is None and font_style is None):
            continue

        parts: List[Tuple[str, ...]] = []
        for chunk in scope_text.split(","):
            selector = _selector_tuple(chunk)
            if selector:
                parts.append(selector)
        if not parts:
            continue
        rules.append(ThemeRule(tuple(parts), color, font_style, order))
        order += 1
    return Theme(name, background, foreground, rules, source, default_style)


BUILTIN_THEMES: Dict[str, Dict[str, Any]] = {
    "test": {
        "name": "Test（tests/test.md 同款）",
        "background": "#2b2b2b",
        "foreground": "#ABB7C6",
        "rules": [
            ("comment", "#5E6B75"),
            ("keyword.operator", "#517F8E"),
            ("keyword", "#CC7833"),
            ("storage", "#CC7833"),
            ("constant.numeric", "#6A98BB"),
            ("constant.language", "#6A98BB"),
            ("constant.character", "#6A98BB"),
            ("entity.name.function", "#6080AE"),
            ("support.function", "#6080AE"),
            ("variable.function", "#6080AE"),
            ("entity.name.type", "#C9A26D"),
            ("entity.name.class", "#C9A26D"),
            ("entity.name.namespace", "#C9A26D"),
            ("support.class", "#C9A26D"),
            ("support.type", "#C9A26D"),
            ("entity.name.tag", "#CC7833"),
            ("entity.other.attribute-name", "#6A98BB"),
            ("string.regexp", "#9CB07E"),
            ("string", "#9CB07E"),
            ("variable.parameter", "#ABB7C6"),
            ("punctuation.definition.comment", "#5E6B75"),
            ("markup.heading", "#CC7833"),
            ("markup.raw", "#9CB07E"),
            ("markup.inserted", "#9CB07E"),
            ("markup.deleted", "#C05858"),
            ("markup.changed", "#6A98BB"),
            ("invalid", "#C05858"),
        ],
    },
    "one-dark": {
        "name": "Atom One Dark",
        "background": "#282C34",
        "foreground": "#ABB2BF",
        "rules": [
            ("comment", "#5C6370"),
            ("keyword.operator", "#56B6C2"),
            ("keyword", "#C678DD"),
            ("storage", "#C678DD"),
            ("constant.numeric", "#D19A66"),
            ("constant.language", "#D19A66"),
            ("constant.character", "#56B6C2"),
            ("entity.name.function", "#61AFEF"),
            ("support.function", "#61AFEF"),
            ("variable.function", "#61AFEF"),
            ("entity.name.type", "#E5C07B"),
            ("entity.name.class", "#E5C07B"),
            ("support.class", "#E5C07B"),
            ("support.type", "#E5C07B"),
            ("entity.name.tag", "#E06C75"),
            ("entity.other.attribute-name", "#D19A66"),
            ("string.regexp", "#98C379"),
            ("string", "#98C379"),
            ("variable", "#E06C75"),
            ("variable.parameter", "#E06C75"),
            ("punctuation.definition.comment", "#5C6370"),
            ("markup.heading", "#E5C07B"),
            ("markup.inserted", "#98C379"),
            ("markup.deleted", "#E06C75"),
            ("invalid", "#E06C75"),
        ],
    },
    "monokai": {
        "name": "Monokai",
        "background": "#272822",
        "foreground": "#F8F8F2",
        "rules": [
            ("comment", "#75715E"),
            ("keyword.operator", "#F92672"),
            ("keyword", "#F92672"),
            ("storage", "#F92672"),
            ("constant.numeric", "#AE81FF"),
            ("constant.language", "#AE81FF"),
            ("constant.character", "#E6DB74"),
            ("entity.name.function", "#A6E22E"),
            ("support.function", "#A6E22E"),
            ("variable.function", "#A6E22E"),
            ("entity.name.type", "#66D9EF"),
            ("entity.name.class", "#66D9EF"),
            ("support.class", "#66D9EF"),
            ("support.type", "#66D9EF"),
            ("entity.name.tag", "#F92672"),
            ("entity.other.attribute-name", "#A6E22E"),
            ("string.regexp", "#E6DB74"),
            ("string", "#E6DB74"),
            ("variable.parameter", "#FD971F"),
            ("punctuation.definition.comment", "#75715E"),
            ("markup.heading", "#A6E22E"),
            ("markup.inserted", "#A6E22E"),
            ("markup.deleted", "#F92672"),
            ("invalid", "#F92672"),
        ],
    },
    "github-dark": {
        "name": "GitHub Dark",
        "background": "#0D1117",
        "foreground": "#C9D1D9",
        "rules": [
            ("comment", "#8B949E"),
            ("keyword.operator", "#FF7B72"),
            ("keyword", "#FF7B72"),
            ("storage", "#FF7B72"),
            ("constant.numeric", "#79C0FF"),
            ("constant.language", "#79C0FF"),
            ("constant.character", "#A5D6FF"),
            ("entity.name.function", "#D2A8FF"),
            ("support.function", "#D2A8FF"),
            ("variable.function", "#D2A8FF"),
            ("entity.name.type", "#FFA657"),
            ("entity.name.class", "#FFA657"),
            ("support.class", "#FFA657"),
            ("support.type", "#FFA657"),
            ("entity.name.tag", "#7EE787"),
            ("entity.other.attribute-name", "#79C0FF"),
            ("string.regexp", "#A5D6FF"),
            ("string", "#A5D6FF"),
            ("variable", "#FFA657"),
            ("variable.parameter", "#FFA657"),
            ("punctuation.definition.comment", "#8B949E"),
            ("markup.heading", "#79C0FF"),
            ("markup.inserted", "#7EE787"),
            ("markup.deleted", "#FF7B72"),
            ("invalid", "#FF7B72"),
        ],
    },
    "github-light": {
        "name": "GitHub Light",
        "background": "#FFFFFF",
        "foreground": "#24292F",
        "rules": [
            ("comment", "#6E7781"),
            ("keyword.operator", "#CF222E"),
            ("keyword", "#CF222E"),
            ("storage", "#CF222E"),
            ("constant.numeric", "#0550AE"),
            ("constant.language", "#0550AE"),
            ("constant.character", "#0A3069"),
            ("entity.name.function", "#8250DF"),
            ("support.function", "#8250DF"),
            ("variable.function", "#8250DF"),
            ("entity.name.type", "#953800"),
            ("entity.name.class", "#953800"),
            ("support.class", "#953800"),
            ("support.type", "#953800"),
            ("entity.name.tag", "#116329"),
            ("entity.other.attribute-name", "#0550AE"),
            ("string.regexp", "#0A3069"),
            ("string", "#0A3069"),
            ("variable", "#953800"),
            ("variable.parameter", "#953800"),
            ("punctuation.definition.comment", "#6E7781"),
            ("markup.heading", "#0550AE"),
            ("markup.inserted", "#116329"),
            ("markup.deleted", "#CF222E"),
            ("invalid", "#CF222E"),
        ],
    },
    "dracula": {
        "name": "Dracula",
        "background": "#282A36",
        "foreground": "#F8F8F2",
        "rules": [
            ("comment", "#6272A4"),
            ("keyword.operator", "#FF79C6"),
            ("keyword", "#FF79C6"),
            ("storage", "#FF79C6"),
            ("constant.numeric", "#BD93F9"),
            ("constant.language", "#BD93F9"),
            ("constant.character", "#F1FA8C"),
            ("entity.name.function", "#50FA7B"),
            ("support.function", "#50FA7B"),
            ("variable.function", "#50FA7B"),
            ("entity.name.type", "#8BE9FD"),
            ("entity.name.class", "#8BE9FD"),
            ("support.class", "#8BE9FD"),
            ("support.type", "#8BE9FD"),
            ("entity.name.tag", "#FF79C6"),
            ("entity.other.attribute-name", "#50FA7B"),
            ("string.regexp", "#F1FA8C"),
            ("string", "#F1FA8C"),
            ("variable", "#F8F8F2"),
            ("variable.parameter", "#FFB86C"),
            ("punctuation.definition.comment", "#6272A4"),
            ("markup.heading", "#8BE9FD"),
            ("markup.inserted", "#50FA7B"),
            ("markup.deleted", "#FF5555"),
            ("invalid", "#FF5555"),
        ],
    },
}

THEME_ALIASES = {
    "onedark": "one-dark",
    "one_dark": "one-dark",
    "atom-one-dark": "one-dark",
    "dark": "one-dark",
    "light": "github-light",
    "githubdark": "github-dark",
    "githublight": "github-light",
    "default": "test",
}


def theme_from_builtin(key: str) -> Theme:
    spec = BUILTIN_THEMES[key]
    entries = [(scope, color) for scope, color in spec["rules"]]
    # 模板字符串、HTML 内嵌 CSS/JS 等区域会把外层 string/html 作用域
    # 一起带进内容里。显式恢复前景色，避免内嵌代码被整段染成字符串颜色。
    entries.append(("meta.embedded", spec["foreground"]))
    entries.append(("meta.template.expression", spec["foreground"]))
    return _theme_from_parts(
        spec.get("name", key),
        spec["background"],
        spec["foreground"],
        entries,
        source="builtin:" + key,
    )


def _strip_jsonc(text: str) -> str:
    """去掉 JSONC 的注释和尾随逗号。

    VSCode 主题是 JSONC：允许 //、/* */ 注释以及对象/数组末尾的逗号。
    这里按字符扫描，字符串里的 //、/* 和逗号不会被误伤；注释替换成等长
    空白，尽量保留行号，方便报错。
    """

    out: List[str] = []
    i = 0
    in_string = False
    escaped = False
    length = len(text)
    while i < length:
        ch = text[i]
        if in_string:
            out.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            i += 1
            continue

        if ch == '"':
            in_string = True
            out.append(ch)
            i += 1
            continue

        if ch == "/" and i + 1 < length:
            nxt = text[i + 1]
            if nxt == "/":
                end = text.find("\n", i)
                if end < 0:
                    out.append(" " * (length - i))
                    break
                out.append(" " * (end - i))
                i = end
                continue
            if nxt == "*":
                end = text.find("*/", i + 2)
                if end < 0:
                    raise ValueError("未闭合的块注释")
                segment = text[i : end + 2]
                out.append("".join("\n" if c == "\n" else " " for c in segment))
                i = end + 2
                continue

        out.append(ch)
        i += 1

    without_comments = "".join(out)
    out = []
    i = 0
    in_string = False
    escaped = False
    length = len(without_comments)
    while i < length:
        ch = without_comments[i]
        if in_string:
            out.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            i += 1
            continue

        if ch == '"':
            in_string = True
            out.append(ch)
            i += 1
            continue

        if ch == ",":
            j = i + 1
            while j < length and without_comments[j].isspace():
                j += 1
            if j < length and without_comments[j] in "}]":
                # 用一个空格代替逗号，保持字符位置不变。
                out.append(" ")
                i += 1
                continue

        out.append(ch)
        i += 1

    return "".join(out)


def _parse_theme_text(text: str, path: str) -> Dict[str, Any]:
    """解析 VSCode 主题；严格 JSON 失败时按 JSONC 再试一次。"""
    try:
        data = json.loads(text)
    except ValueError:
        try:
            data = json.loads(_strip_jsonc(text))
        except (ValueError, TypeError) as exc:
            raise AppError("无法解析主题 JSON/JSONC：%s（%s）" % (path, exc))
    if not isinstance(data, dict):
        raise AppError("主题 JSON 根节点必须是对象：%s" % path)
    return data


def _resolve_color_reference(value: Any, colors: Dict[str, Any], depth: int = 0) -> Any:
    """解析 VSCode 颜色引用，例如 "editor.foreground": "foreground"。"""
    if not isinstance(value, str) or depth > 16:
        return value
    text = value.strip()
    if not text or text.startswith("#"):
        return text
    if text in colors:
        return _resolve_color_reference(colors[text], colors, depth + 1)
    return text


def _tmtheme_to_theme_data(raw: bytes, path: str) -> Dict[str, Any]:
    """把 tmTheme 转成与 VSCode 主题相同的中间结构，供 include 合并。"""
    try:
        data = plistlib.loads(raw)
    except Exception as exc:
        raise AppError("无法解析 tmTheme 主题：%s（%s）" % (path, exc))
    if not isinstance(data, dict):
        raise AppError("tmTheme 主题格式错误：%s" % path)

    settings = data.get("settings")
    if not isinstance(settings, list):
        raise AppError("tmTheme 主题缺少 settings：%s" % path)

    colors: Dict[str, str] = {}
    token_colors: List[Dict[str, Any]] = []
    global_font_style: Optional[str] = None
    for entry in settings:
        if not isinstance(entry, dict):
            continue
        values = entry.get("settings")
        if not isinstance(values, dict):
            continue
        scope = entry.get("scope")
        font_style = values.get("fontStyle")
        if not scope:
            if isinstance(values.get("foreground"), str):
                colors["editor.foreground"] = values["foreground"]
            if isinstance(values.get("background"), str):
                colors["editor.background"] = values["background"]
            if isinstance(font_style, str):
                global_font_style = font_style
            continue
        if not isinstance(values.get("foreground"), str) and not isinstance(font_style, str):
            continue
        settings_values: Dict[str, Any] = {}
        if isinstance(values.get("foreground"), str):
            settings_values["foreground"] = values["foreground"]
        if isinstance(font_style, str):
            settings_values["fontStyle"] = font_style
        token_colors.append({"scope": scope, "settings": settings_values})

    result: Dict[str, Any] = {
        "name": str(data.get("name") or os.path.splitext(os.path.basename(path))[0]),
        "colors": colors,
        "tokenColors": token_colors,
    }
    if global_font_style is not None:
        result["fontStyle"] = global_font_style
    return result


def _merge_theme_data(base: Dict[str, Any], child: Dict[str, Any]) -> Dict[str, Any]:
    """VSCode 主题 include 语义：base 在前，child 覆盖/追加。"""
    merged: Dict[str, Any] = dict(base)
    for key, value in child.items():
        if key in ("colors", "tokenColors", "include"):
            continue
        merged[key] = value

    base_colors = base.get("colors") if isinstance(base.get("colors"), dict) else {}
    child_colors = child.get("colors") if isinstance(child.get("colors"), dict) else {}
    if base_colors or child_colors:
        merged_colors = dict(base_colors)
        merged_colors.update(child_colors)
        merged["colors"] = merged_colors

    base_token_colors = base.get("tokenColors")
    child_token_colors = child.get("tokenColors")
    if isinstance(base_token_colors, list) and isinstance(child_token_colors, list):
        merged["tokenColors"] = base_token_colors + child_token_colors
    elif child_token_colors is not None:
        merged["tokenColors"] = child_token_colors
    elif base_token_colors is not None:
        merged["tokenColors"] = base_token_colors

    merged["name"] = child.get("name") or base.get("name")
    merged.pop("include", None)
    return merged


def _load_vscode_theme_data(
    path: str, seen: Optional[set] = None
) -> Dict[str, Any]:
    """读取 VSCode 主题 JSON/JSONC，并递归处理 include。"""
    path = os.path.abspath(os.path.expanduser(path))
    if seen is None:
        seen = set()
    real = os.path.realpath(path)
    if real in seen:
        _eprint("警告: 主题 include 出现循环，已忽略：%s" % path)
        return {}
    seen.add(real)

    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise AppError("无法读取主题文件：%s（%s）" % (path, exc))

    stripped = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
    stripped = stripped.lstrip()
    if path.lower().endswith((".tmtheme", ".plist")) or stripped.startswith(b"<"):
        return _tmtheme_to_theme_data(raw, path)

    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise AppError("主题文件不是合法 UTF-8：%s（%s）" % (path, exc))

    data = _parse_theme_text(text, path)

    include = data.get("include")
    if isinstance(include, str) and include.strip():
        target = os.path.expanduser(include.strip())
        if not os.path.isabs(target):
            target = os.path.join(os.path.dirname(path), target)
        target = os.path.normpath(target)
        if not os.path.isfile(target):
            for suffix in (".json", ".jsonc", ".tmTheme", ".tmtheme", ".plist"):
                candidate = target + suffix
                if os.path.isfile(candidate):
                    target = candidate
                    break
        if os.path.isfile(target):
            try:
                base = _load_vscode_theme_data(target, seen)
                data = _merge_theme_data(base, data)
            except AppError as exc:
                _eprint(
                    "警告: 无法加载主题 include，已忽略：%s（%s）" % (target, exc)
                )
        else:
            _eprint(
                "警告: 主题 include 文件不存在，已忽略：%s（继续使用当前主题自身的 colors/tokenColors）"
                % target
            )

    return data


def theme_from_tmtheme(raw: bytes, path: str) -> Theme:
    try:
        data = plistlib.loads(raw)
    except Exception as exc:
        raise AppError("无法解析 tmTheme 主题：%s（%s）" % (path, exc))
    if not isinstance(data, dict):
        raise AppError("tmTheme 主题格式错误：%s" % path)

    name = data.get("name") or os.path.splitext(os.path.basename(path))[0]
    background = "#2b2b2b"
    foreground = "#ABB7C6"
    default_style: Tuple[str, ...] = ()
    entries: List[Tuple[str, Optional[str], Optional[Tuple[str, ...]]]] = []

    settings = data.get("settings")
    if not isinstance(settings, list):
        raise AppError("tmTheme 主题缺少 settings：%s" % path)

    for entry in settings:
        if not isinstance(entry, dict):
            continue
        values = entry.get("settings")
        if not isinstance(values, dict):
            continue
        color = _normalize_color(values.get("foreground"), background)
        font_style = parse_font_style(values.get("fontStyle"))
        scope = entry.get("scope")
        if not scope:
            if color:
                foreground = color
            if font_style is not None:
                default_style = font_style
            bg = _normalize_color(values.get("background"), background)
            if bg:
                background = bg
            continue
        if color is None and font_style is None:
            continue
        if isinstance(scope, list):
            scopes = [str(x) for x in scope]
        else:
            scopes = str(scope).split(",")
        for item in scopes:
            item = item.strip()
            if item:
                entries.append((item, color, font_style))

    return _theme_from_parts(
        str(name),
        background,
        foreground,
        entries,
        source=path,
        default_style=default_style,
    )


def theme_from_vscode_json(data: Dict[str, Any], path: str) -> Theme:
    name = str(data.get("name") or os.path.splitext(os.path.basename(path))[0])
    background = "#2b2b2b"
    foreground = "#ABB7C6"

    colors = data.get("colors") if isinstance(data.get("colors"), dict) else {}

    def resolve(value: Any) -> Any:
        return _resolve_color_reference(value, colors)

    def normalize(value: Any) -> Optional[str]:
        return _normalize_color(resolve(value), background)

    # VSCode 主题一般用 editor.background/foreground；也兼容更通用的
    # background/foreground 键，以及简单主题格式的顶层字段。
    bg_value = colors.get("editor.background")
    if bg_value is None:
        bg_value = colors.get("background")
    if bg_value is None:
        bg_value = data.get("background")
    bg = normalize(bg_value)
    if bg:
        background = bg

    fg_value = colors.get("editor.foreground")
    if fg_value is None:
        fg_value = colors.get("foreground")
    if fg_value is None:
        fg_value = data.get("foreground")
    fg = normalize(fg_value)
    if fg:
        foreground = fg

    default_style: Tuple[str, ...] = ()
    entries: List[Tuple[str, Optional[str], Optional[Tuple[str, ...]]]] = []

    token_colors = data.get("tokenColors")
    if isinstance(token_colors, str):
        # tokenColors 也可能指向一个 tmTheme 文件。把 tmTheme 当作 token
        # 颜色来源，外层 VSCode 主题的 colors/背景前景仍然优先。
        target = os.path.join(os.path.dirname(path), os.path.expanduser(token_colors))
        if os.path.isfile(target):
            try:
                with open(target, "rb") as handle:
                    raw = handle.read()
                tm_data = _tmtheme_to_theme_data(raw, target)
            except (OSError, AppError) as exc:
                _eprint("警告: 无法读取 tokenColors 引用的 tmTheme，已忽略：%s（%s）" % (target, exc))
            else:
                tm_colors = tm_data.get("colors")
                if isinstance(tm_colors, dict):
                    merged_colors = dict(tm_colors)
                    if isinstance(data.get("colors"), dict):
                        merged_colors.update(data["colors"])
                    data["colors"] = merged_colors
                    colors = merged_colors

                    # tmTheme 可能补上外层主题没有的前景/背景。
                    bg_value = merged_colors.get("editor.background")
                    if bg_value is None:
                        bg_value = merged_colors.get("background")
                    if bg_value is None:
                        bg_value = data.get("background")
                    bg = _normalize_color(resolve(bg_value), background)
                    if bg:
                        background = bg

                    fg_value = merged_colors.get("editor.foreground")
                    if fg_value is None:
                        fg_value = merged_colors.get("foreground")
                    if fg_value is None:
                        fg_value = data.get("foreground")
                    fg = _normalize_color(resolve(fg_value), background)
                    if fg:
                        foreground = fg
                data["tokenColors"] = tm_data.get("tokenColors") or []
                if not data.get("name"):
                    data["name"] = tm_data.get("name")
                if "fontStyle" not in data and "fontStyle" in tm_data:
                    data["fontStyle"] = tm_data["fontStyle"]
                token_colors = data["tokenColors"]

    settings_entries = token_colors if isinstance(token_colors, list) else None
    if settings_entries is None and isinstance(data.get("settings"), list):
        # 兼容“tmTheme 转成 JSON”的写法。
        settings_entries = data["settings"]

    if isinstance(settings_entries, list):
        for entry in settings_entries:
            if not isinstance(entry, dict):
                continue
            values = entry.get("settings")
            if not isinstance(values, dict):
                continue
            color = normalize(values.get("foreground"))
            font_style = parse_font_style(values.get("fontStyle"))
            scopes = entry.get("scope")
            if not scopes:
                if color:
                    foreground = color
                if font_style is not None:
                    default_style = font_style
                bg = normalize(values.get("background"))
                if bg:
                    background = bg
                continue
            if color is None and font_style is None:
                continue
            if isinstance(scopes, list):
                scope_list = [str(x) for x in scopes]
            else:
                scope_list = str(scopes).split(",")
            for scope in scope_list:
                scope = scope.strip()
                if scope:
                    entries.append((scope, color, font_style))

    # 兼容本脚本自己的简单格式：
    # {"foreground": "...", "background": "...", "rules": [["scope", "#color"]]}
    if not entries and isinstance(data.get("rules"), list):
        for item in data["rules"]:
            font_style = None
            if isinstance(item, dict):
                scope = item.get("scope") or item.get("selectors")
                color = normalize(item.get("color") or item.get("foreground"))
                font_style = parse_font_style(
                    item.get("fontStyle", item.get("style"))
                )
            elif isinstance(item, (list, tuple)) and len(item) >= 2:
                scope = item[0]
                color = normalize(item[1])
                if len(item) > 2:
                    font_style = parse_font_style(item[2])
            else:
                continue
            if not scope or (color is None and font_style is None):
                continue
            if isinstance(scope, list):
                for part in scope:
                    entries.append((str(part), color, font_style))
            else:
                entries.append((str(scope), color, font_style))

    if isinstance(data.get("scopes"), dict):
        for scope, color_value in data["scopes"].items():
            color = normalize(color_value)
            if color:
                entries.append((str(scope), color, None))

    fg = normalize(data.get("foreground"))
    if fg:
        foreground = fg
    bg = normalize(data.get("background"))
    if bg:
        background = bg
    top_style = parse_font_style(data.get("fontStyle"))
    if top_style is not None:
        default_style = top_style

    return _theme_from_parts(
        name,
        background,
        foreground,
        entries,
        source=path,
        default_style=default_style,
    )


def load_theme(spec: str) -> Theme:
    spec = spec.strip()
    key = spec.lower()
    if key in THEME_ALIASES:
        key = THEME_ALIASES[key]
    if key in BUILTIN_THEMES:
        return theme_from_builtin(key)

    path = None
    for candidate in _theme_candidate_paths(spec):
        if os.path.isfile(candidate):
            path = candidate
            break

    if path is None:
        raise AppError(
            "找不到主题 %r。内置主题：%s；也可以传入 .tmTheme 或 VSCode 主题 "
            "JSON/JSONC 路径。主题目录：%s"
            % (
                spec,
                "、".join(sorted(BUILTIN_THEMES)),
                "、".join(theme_search_dirs()),
            )
        )

    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise AppError("无法读取主题文件：%s（%s）" % (path, exc))

    stripped = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
    stripped = stripped.lstrip()
    if path.lower().endswith((".tmtheme", ".plist")) or stripped.startswith(b"<"):
        return theme_from_tmtheme(raw, path)

    data = _load_vscode_theme_data(path)
    return theme_from_vscode_json(data, path)


def theme_search_dirs() -> List[str]:
    """主题搜索目录：当前目录/主题目录、脚本目录/主题目录。"""
    cwd = os.getcwd()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        cwd,
        os.path.join(cwd, "themes"),
        script_dir,
        os.path.join(script_dir, "themes"),
    ]
    result: List[str] = []
    seen = set()
    for item in candidates:
        real = os.path.realpath(item)
        if real not in seen:
            seen.add(real)
            result.append(item)
    return result


def _theme_candidate_paths(spec: str) -> List[str]:
    raw = os.path.expanduser(spec)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    raw_paths: List[str] = []
    if os.path.isabs(raw):
        raw_paths.append(raw)
    else:
        raw_paths.append(os.path.abspath(raw))
        raw_paths.append(os.path.join(script_dir, raw))
        for base in (os.getcwd(), script_dir):
            raw_paths.append(os.path.join(base, "themes", raw))

    result: List[str] = []
    seen = set()
    for path in raw_paths:
        for candidate in (path,):
            if candidate not in seen:
                seen.add(candidate)
                result.append(candidate)
        for suffix in (".json", ".jsonc", ".tmTheme", ".tmtheme", ".plist"):
            candidate = path + suffix
            if candidate not in seen:
                seen.add(candidate)
                result.append(candidate)
    return result


def find_default_theme(code_path: Optional[str] = None) -> Optional[str]:
    """查找用户主题，优先主题目录。"""
    directories = theme_search_dirs()
    if code_path and code_path != "-":
        code_dir = os.path.dirname(os.path.abspath(code_path))
        if code_dir not in directories:
            directories.append(code_dir)
    for directory in directories:
        for name in DEFAULT_THEME_NAMES:
            candidate = os.path.join(directory, name)
            if os.path.isfile(candidate):
                return candidate
    return None


def load_theme_auto(spec: str, code_path: Optional[str] = None) -> Theme:
    """默认主题 auto：有 2026-dark 就用，否则回退到内置 test。"""
    if spec.strip().lower() != "auto":
        return load_theme(spec)
    candidate = find_default_theme(code_path)
    if candidate:
        try:
            return load_theme(candidate)
        except AppError as exc:
            _eprint("提示: 默认主题 %s 加载失败，改用 test：%s" % (candidate, exc))
    return load_theme("test")


# ---------------------------------------------------------------------------
# KaTeX 渲染
# ---------------------------------------------------------------------------


_LATEX_ESCAPES = {
    "\\": "\\textbackslash{}",
    "{": "\\{",
    "}": "\\}",
    "_": "\\_",
    "^": "\\textasciicircum{}",
    "~": "\\textasciitilde{}",
    "&": "\\&",
    "%": "\\%",
    "#": "\\#",
    "$": "\\$",
}


def _format_em(value: float) -> str:
    text = ("%.2f" % value).rstrip("0").rstrip(".")
    return text or "0"


def escape_text(text: str, space_width: float) -> str:
    """转义成 KaTeX 文本模式下的安全内容。"""
    out: List[str] = []
    i = 0
    length = len(text)
    while i < length:
        ch = text[i]
        if ch == " ":
            j = i
            while j < length and text[j] == " ":
                j += 1
            count = j - i
            if count == 1:
                out.append(" ")
            else:
                out.append("\\hspace{%sem}" % _format_em(count * space_width))
            i = j
            continue
        if ch == "\t":
            out.append(" ")
            i += 1
            continue
        if ch == "\u00a0":
            out.append(" ")
            i += 1
            continue
        if ord(ch) < 32 or ord(ch) == 127:
            i += 1
            continue
        out.append(_LATEX_ESCAPES.get(ch, ch))
        i += 1
    return "".join(out)


def _apply_font_style(text: str, style: Tuple[str, ...]) -> str:
    """把 bold/italic/underline/strikethrough 转成 KaTeX 文本命令。

    KaTeX 的 Typewriter 字体只有 Regular，没有 Bold/Italic 字形；
    \\textbf{\\texttt{...}} 会报 “Font metrics not found”。
    因此粗体/斜体使用 \\textnormal 切换到正文衬线体（它有完整的
    Bold/Italic/BoldItalic），下划线/删除线则保留在等宽文本上。
    """
    if not style:
        return text

    bold = "bold" in style
    italic = "italic" in style
    if bold and italic:
        text = "\\textnormal{\\textbf{\\textit{%s}}}" % text
    elif bold:
        text = "\\textnormal{\\textbf{%s}}" % text
    elif italic:
        text = "\\textnormal{\\textit{%s}}" % text
    if "underline" in style:
        text = "\\underline{%s}" % text
    if "strikethrough" in style:
        text = "\\sout{%s}" % text
    return text


def _render_segment(
    color: str,
    font_style: Tuple[str, ...],
    text: str,
    foreground: str,
    space_width: float,
    use_font_style: bool = True,
) -> str:
    escaped = escape_text(text, space_width)
    if not escaped:
        return ""
    body = _apply_font_style(escaped, font_style) if use_font_style else escaped
    if color == foreground:
        return body
    return "\\textcolor{%s}{%s}" % (color, body)


def render_line(
    line: str,
    tokens: Sequence[Token],
    theme: Theme,
    indent_unit: int,
    space_width: float,
    add_line_break: bool = True,
    use_font_style: bool = True,
) -> str:
    foreground = theme.foreground

    # 前导缩进统一换算成 \hspace。
    indent_chars = 0
    while indent_chars < len(line) and line[indent_chars] == " ":
        indent_chars += 1
    indent_tex = ""
    if indent_chars:
        indent_tex = "\\hspace{%sem}" % _format_em(indent_chars / indent_unit)

    suffix = " \\\\" if add_line_break else ""
    end = len(line.rstrip(" \t"))
    if end <= indent_chars:
        content = indent_tex + "\\ "
        return "\\texttt{\\textcolor{%s}{%s}}%s" % (foreground, content, suffix)

    segments: List[Tuple[str, Tuple[str, ...], str]] = []
    cursor = indent_chars
    for token in tokens:
        if token.end <= indent_chars:
            continue
        if token.start >= end:
            break
        left = max(token.start, indent_chars)
        right = min(token.end, end)
        if right <= left:
            continue
        if left > cursor:
            segments.append((foreground, (), line[cursor:left]))
        color, font_style = theme.resolve(token.scopes)
        if not use_font_style:
            font_style = ()
        if (
            segments
            and segments[-1][0] == color
            and segments[-1][1] == font_style
        ):
            segments[-1] = (color, font_style, segments[-1][2] + line[left:right])
        else:
            segments.append((color, font_style, line[left:right]))
        cursor = right

    if cursor < end:
        segments.append((foreground, (), line[cursor:end]))

    # 合并相邻同色、同样式的片段。
    merged: List[Tuple[str, Tuple[str, ...], str]] = []
    for color, font_style, text in segments:
        if not text:
            continue
        if (
            merged
            and merged[-1][0] == color
            and merged[-1][1] == font_style
        ):
            merged[-1] = (color, font_style, merged[-1][2] + text)
        else:
            merged.append((color, font_style, text))

    body_parts = [indent_tex] if indent_tex else []
    for color, font_style, text in merged:
        rendered = _render_segment(
            color, font_style, text, foreground, space_width, use_font_style
        )
        if rendered:
            body_parts.append(rendered)
    body = "".join(body_parts)
    if not body:
        body = "\\ "
    return "\\texttt{\\textcolor{%s}{%s}}%s" % (foreground, body, suffix)


def render_katex(
    all_tokens: Sequence[Sequence[Token]],
    lines: Sequence[str],
    theme: Theme,
    indent_unit: int = 2,
    space_width: float = 0.5,
    chunk_size: int = 0,
    use_font_style: bool = True,
) -> str:
    pairs = list(zip(lines, all_tokens))
    if chunk_size and chunk_size > 0:
        chunks = [
            pairs[index : index + chunk_size]
            for index in range(0, len(pairs), chunk_size)
        ]
    else:
        chunks = [pairs]

    blocks: List[str] = []
    for chunk in chunks:
        out: List[str] = [
            "$$",
            "\\colorbox{%s}{$\\begin{array}{l}" % theme.background,
        ]
        last_index = len(chunk) - 1
        for index, (line, tokens) in enumerate(chunk):
            out.append(
                render_line(
                    line,
                    tokens,
                    theme,
                    indent_unit,
                    space_width,
                    add_line_break=index != last_index,
                    use_font_style=use_font_style,
                )
            )
        out.append("\\end{array}$}")
        out.append("$$")
        blocks.append("\n".join(out))

    return "\n\n".join(blocks) + "\n"


# ---------------------------------------------------------------------------
# 语法文件发现与选择
# ---------------------------------------------------------------------------


_GRAMMAR_FILE_SUFFIXES = (".tmlanguage.json", ".tmlanguage", ".plist")

SCOPE_EXTENSIONS = {
    "text.plain": ["txt", "text", "log"],
    "source.js": ["js", "jsx", "mjs", "cjs"],
    "source.ts": ["ts", "mts", "cts"],
    "source.tsx": ["tsx"],
    "source.css": ["css"],
    "source.scss": ["scss"],
    "source.less": ["less"],
    "text.html.basic": ["html", "htm"],
    "text.html.markdown": ["md", "markdown"],
    "source.json": ["json", "jsonc"],
    "source.python": ["py", "pyw"],
    "source.c": ["c", "h"],
    "source.cpp": ["cpp", "cc", "cxx", "hpp", "hh", "hxx", "h"],
    "source.java": ["java"],
    "source.go": ["go"],
    "source.rust": ["rs"],
    "source.php": ["php"],
    "source.ruby": ["rb"],
    "source.shell": ["sh", "bash", "zsh"],
    "source.yaml": ["yaml", "yml"],
    "source.toml": ["toml"],
    "source.sql": ["sql"],
    "source.swift": ["swift"],
    "source.cs": ["cs"],
    "source.lua": ["lua"],
    "source.vue": ["vue"],
    "source.svelte": ["svelte"],
    "source.dart": ["dart"],
    "source.kotlin": ["kt", "kts"],
    "source.scala": ["scala"],
    "source.perl": ["pl", "pm"],
    "source.r": ["r"],
    "source.xml": ["xml", "svg"],
    "source.latex": ["tex"],
    "source.makefile": ["mk"],
    "source.diff": ["diff", "patch"],
}

NAME_EXTENSIONS = (
    ("javascript", ["js", "jsx"]),
    ("typescript", ["ts", "tsx"]),
    ("python", ["py"]),
    ("html", ["html"]),
    ("css", ["css"]),
    ("markdown", ["md"]),
    ("json", ["json"]),
    ("java", ["java"]),
    ("c++", ["cpp"]),
    ("cpp", ["cpp"]),
    ("c#", ["cs"]),
    ("csharp", ["cs"]),
    ("go", ["go"]),
    ("rust", ["rs"]),
    ("php", ["php"]),
    ("ruby", ["rb"]),
    ("shell", ["sh"]),
    ("bash", ["sh"]),
    ("yaml", ["yaml"]),
    ("toml", ["toml"]),
    ("sql", ["sql"]),
    ("swift", ["swift"]),
    ("lua", ["lua"]),
    ("vue", ["vue"]),
    ("svelte", ["svelte"]),
    ("dart", ["dart"]),
    ("kotlin", ["kt"]),
    ("scala", ["scala"]),
    ("perl", ["pl"]),
    ("xml", ["xml"]),
    ("latex", ["tex"]),
)


def infer_file_types(grammar: Grammar) -> List[str]:
    if grammar.file_types:
        return grammar.file_types
    scope = grammar.scope_name or ""
    result: List[str] = []
    for key, exts in SCOPE_EXTENSIONS.items():
        if scope == key or scope.startswith(key + ".") or key.startswith(scope + "."):
            result.extend(exts)
    if not result:
        name = grammar.display_name.lower()
        for keyword, exts in NAME_EXTENSIONS:
            if keyword in name:
                result.extend(exts)
                break
    seen = set()
    unique: List[str] = []
    for ext in result:
        ext = ext.lower().lstrip(".")
        if ext and ext not in seen:
            seen.add(ext)
            unique.append(ext)
    return unique


def _looks_like_grammar_file(name: str) -> bool:
    lower = name.lower()
    return lower.endswith(_GRAMMAR_FILE_SUFFIXES) or (
        lower.endswith(".json") and "tmlanguage" in lower
    )


def discover_grammars(directories: Sequence[str], verbose: bool = False) -> List[Grammar]:
    """扫描目录，返回可以读取的语法文件列表。"""
    candidates: List[str] = []
    seen_paths = set()

    for directory in directories:
        if not directory:
            continue
        directory = os.path.abspath(os.path.expanduser(directory))
        if not os.path.isdir(directory):
            continue
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name.lower())
        except OSError:
            continue
        for entry in entries:
            if not entry.is_file():
                continue
            if not _looks_like_grammar_file(entry.name):
                continue
            real = os.path.realpath(entry.path)
            if real in seen_paths:
                continue
            seen_paths.add(real)
            candidates.append(entry.path)

    grammars: List[Grammar] = []
    for path in candidates:
        try:
            grammars.append(load_grammar_file(path))
        except AppError as exc:
            if verbose:
                _eprint("提示: 跳过无法读取的语法文件 %s（%s）" % (path, exc))
    grammars.sort(key=lambda g: (g.display_name.lower(), g.path.lower()))
    return grammars


def default_grammar_dirs(code_path: Optional[str]) -> List[str]:
    cwd = os.getcwd()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dirs: List[str] = [cwd]

    if code_path and code_path != "-":
        code_dir = os.path.dirname(os.path.abspath(code_path))
        if code_dir and code_dir != cwd:
            dirs.append(code_dir)

    bases = [cwd, script_dir]
    if code_path and code_path != "-":
        code_dir = os.path.dirname(os.path.abspath(code_path))
        if code_dir not in bases:
            bases.append(code_dir)
    for base in bases:
        for sub in ("grammars", "syntaxes", "syntax", "tmLanguage", "tmlanguage"):
            dirs.append(os.path.join(base, sub))

    home = os.path.expanduser("~")
    for root in (".vscode/extensions", ".vscode-insiders/extensions"):
        base = os.path.join(home, root)
        if not os.path.isdir(base):
            continue
        try:
            for entry in os.scandir(base):
                if not entry.is_dir():
                    continue
                for sub in ("syntaxes", os.path.join("syntaxes", "..")):
                    candidate = os.path.normpath(os.path.join(entry.path, sub))
                    if os.path.isdir(candidate):
                        dirs.append(candidate)
        except OSError:
            continue

    # 去重，保持顺序。
    result: List[str] = []
    seen = set()
    for item in dirs:
        real = os.path.realpath(item)
        if real not in seen:
            seen.add(real)
            result.append(item)
    return result


def extension_matches(grammar: Grammar, extension: str) -> bool:
    extension = extension.lower().lstrip(".")
    return extension in infer_file_types(grammar)


def _format_grammar_line(index: int, grammar: Grammar) -> str:
    file_types = infer_file_types(grammar)
    ext_text = ("  [%s]" % ", ".join(file_types)) if file_types else ""
    scope_text = grammar.scope_name or "无 scopeName"
    return "  %2d. %s  (%s)%s\n      %s" % (
        index,
        grammar.display_name,
        scope_text,
        ext_text,
        grammar.path,
    )


def print_grammar_list(grammars: Sequence[Grammar], stream: Any = None) -> None:
    out = stream if stream is not None else sys.stderr
    if not grammars:
        print("没有找到语法文件。", file=out)
        return
    print("找到 %d 个语法文件：" % len(grammars), file=out)
    for index, grammar in enumerate(grammars, 1):
        print(_format_grammar_line(index, grammar), file=out)


def _prompt(text: str) -> str:
    # 提示写到 stderr，避免使用 -o - 时把交互文字混进 Markdown。
    _eprint(text, end="", flush=True)
    try:
        line = sys.stdin.readline()
    except EOFError:
        raise AppError("输入已结束。")
    if line == "":
        raise AppError("输入已结束。")
    return line.rstrip("\r\n")


def choose_grammar_interactive(
    grammars: List[Grammar], extension: str
) -> Grammar:
    matching = [g for g in grammars if extension and extension_matches(g, extension)]
    pool = matching or grammars

    if matching:
        _eprint("根据扩展名 .%s 找到 %d 个候选语法。" % (extension, len(matching)))
    else:
        _eprint("没有根据扩展名找到候选语法，显示全部候选。")

    if not pool:
        manual = _prompt("请输入 .tmLanguage.json / .tmLanguage 的路径：").strip()
        if not manual:
            raise AppError("未提供语法文件。")
        return load_grammar_file(manual)

    shown = pool[:30]
    for index, grammar in enumerate(shown, 1):
        _eprint(_format_grammar_line(index, grammar))
    if len(pool) > len(shown):
        _eprint("  …… 还有 %d 个未显示，可直接输入路径。" % (len(pool) - len(shown)))

    while True:
        answer = _prompt("请选择语法文件 [1-%d，回车=1，也可输入路径]：" % len(shown)).strip()
        if not answer:
            return shown[0]
        if answer.isdigit():
            index = int(answer)
            if 1 <= index <= len(shown):
                return shown[index - 1]
            _eprint("序号超出范围。")
            continue
        try:
            return load_grammar_file(answer)
        except AppError as exc:
            _eprint(str(exc))


PLAIN_TEXT_SCOPE = "text.plain"
PLAIN_TEXT_FILE_TYPES = ("txt", "text", "log")


def make_plaintext_grammar() -> Grammar:
    data = {
        "name": "Plain Text",
        "scopeName": PLAIN_TEXT_SCOPE,
        "fileTypes": list(PLAIN_TEXT_FILE_TYPES),
        "patterns": [],
    }
    return Grammar(
        path="<plaintext>",
        data=data,
        scope_name=PLAIN_TEXT_SCOPE,
        name="Plain Text",
        file_types=list(PLAIN_TEXT_FILE_TYPES),
    )


def find_plaintext_grammar(candidates: Sequence[Grammar]) -> Grammar:
    for grammar in candidates:
        if grammar.scope_name == PLAIN_TEXT_SCOPE:
            return grammar
    script_dir = os.path.dirname(os.path.abspath(__file__))
    for directory in (os.path.join(script_dir, "grammars"), os.path.join(os.getcwd(), "grammars")):
        path = os.path.join(directory, "plaintext.tmLanguage.json")
        if os.path.isfile(path):
            try:
                return load_grammar_file(path)
            except AppError:
                break
    return make_plaintext_grammar()


def resolve_grammar(
    spec: Optional[str],
    code_path: Optional[str],
    grammar_dirs: Sequence[str],
    verbose: bool = False,
) -> Grammar:
    candidates: List[Grammar] = []

    if spec:
        path = os.path.abspath(os.path.expanduser(spec))
        if os.path.isfile(path):
            return load_grammar_file(path)

        # 允许用 --list-grammars 里的序号/名称/scopeName 指定。
        candidates = discover_grammars(
            list(grammar_dirs) + default_grammar_dirs(code_path), verbose
        )
        if spec.isdigit():
            index = int(spec)
            if 1 <= index <= len(candidates):
                return candidates[index - 1]
            raise AppError("语法序号超出范围：%s（共 %d 个）" % (spec, len(candidates)))

        lower = spec.lower()
        if lower in ("txt", "text", "plain", "plaintext"):
            return find_plaintext_grammar(candidates)

        exact: List[Grammar] = []
        for grammar in candidates:
            names = {
                grammar.display_name.lower(),
                grammar.scope_name.lower(),
                os.path.basename(grammar.path).lower(),
                os.path.splitext(os.path.basename(grammar.path))[0].lower(),
            }
            if lower in names:
                exact.append(grammar)
        if len(exact) == 1:
            return exact[0]
        if len(exact) > 1:
            raise AppError("语法名称 %r 对应多个文件，请改用完整路径。" % spec)

        fuzzy = [
            g
            for g in candidates
            if lower in g.display_name.lower() or lower in g.scope_name.lower()
        ]
        if len(fuzzy) == 1:
            return fuzzy[0]
        raise AppError(
            "找不到语法文件 %r。可用 --list-grammars 查看候选，或直接传入文件路径。"
            % spec
        )

    candidates = discover_grammars(
        list(grammar_dirs) + default_grammar_dirs(code_path), verbose
    )
    extension = ""
    if code_path and code_path != "-":
        extension = os.path.splitext(code_path)[1].lstrip(".").lower()

    matching = [g for g in candidates if extension and extension_matches(g, extension)]
    if len(matching) == 1:
        _eprint("自动选择语法：%s（%s）" % (matching[0].display_name, matching[0].path))
        return matching[0]
    if len(matching) > 1:
        if sys.stdin.isatty():
            return choose_grammar_interactive(candidates, extension)
        print_grammar_list(matching)
        raise AppError("存在多个匹配语法，请用 -g 指定其中一个。")

    # 没有匹配到语言语法时回退纯文本高亮（text.plain，空规则）。
    plain = find_plaintext_grammar(candidates)
    if extension:
        _eprint("没有找到 .%s 对应的语法，使用纯文本高亮。" % extension)
    else:
        _eprint("没有推断出语法，使用纯文本高亮。")
    return plain


# ---------------------------------------------------------------------------
# 命令行接口
# ---------------------------------------------------------------------------


def read_code(path: Optional[str]) -> Tuple[str, Optional[str]]:
    if path and path != "-":
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
        except OSError as exc:
            raise AppError("无法读取代码文件：%s（%s）" % (path, exc))
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = raw.decode("utf-8", errors="replace")
            _eprint("警告: 代码文件不是合法 UTF-8，已用替换字符处理。")
        return text, path

    raw = sys.stdin.buffer.read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("utf-8", errors="replace")
        _eprint("警告: 标准输入不是合法 UTF-8，已用替换字符处理。")
    return text, None


def default_output_path(code_path: Optional[str]) -> Optional[str]:
    if not code_path or code_path == "-":
        return None
    absolute = os.path.abspath(code_path)
    base, extension = os.path.splitext(absolute)
    name = os.path.basename(base) + (".katex.md" if extension.lower() == ".md" else ".md")
    parent = os.path.dirname(absolute)
    # 项目结构：input/ 与 output/ 分开；输入来自 input/ 时默认写到同级 output/。
    if os.path.basename(parent).lower() == "input":
        output_dir = os.path.join(os.path.dirname(parent), "output")
        return os.path.join(output_dir, name)
    return os.path.join(parent, name)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=APP_NAME + ".py",
        description="用 VSCode/TextMate 语法高亮文件给代码上色，并导出为 KaTeX 代码的 Markdown。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""示例:
  python3 code2katex.py input/factorial_go.go
      最简用法：自动选语法/主题/分词后端，输出 output/factorial_go.md

  python3 code2katex.py input/sample.txt
      没有对应语言语法时，自动回退到纯文本高亮

  python3 code2katex.py input/demo.jsx -g grammars/JavaScript.tmLanguage.json \
      -t one-dark -o output/demo.md
      指定语法与主题

  python3 code2katex.py --list-grammars
  python3 code2katex.py --list-themes
""",
    )
    parser.add_argument("code", nargs="?", help="代码文件路径；用 - 表示从标准输入读取")
    parser.add_argument(
        "-g",
        "--grammar",
        help="VSCode/TextMate 语法文件路径、名称、scopeName，或 --list-grammars 中的序号",
    )
    parser.add_argument("-o", "--out", help="输出 Markdown 路径；用 - 表示写到标准输出")
    parser.add_argument(
        "-t",
        "--theme",
        default="2026-dark",
        help="主题：2026-dark（默认）/ auto / test / one-dark / monokai / "
        "github-dark / github-light / dracula，或主题文件路径",
    )
    parser.add_argument(
        "--list-grammars",
        action="store_true",
        help="列出扫描到的语法文件后退出",
    )
    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="列出内置主题和 themes/ 下的主题文件后退出",
    )
    parser.add_argument(
        "--grammar-dir",
        action="append",
        default=[],
        metavar="DIR",
        help="额外扫描的语法目录，可重复",
    )
    parser.add_argument(
        "--tab-size",
        type=int,
        default=4,
        metavar="N",
        help="Tab 展开宽度（默认 4）",
    )
    parser.add_argument(
        "--indent-unit",
        type=int,
        default=2,
        metavar="N",
        help="多少个空格为一层缩进，即 1em（默认 2）",
    )
    parser.add_argument(
        "--space-width",
        type=float,
        default=0.5,
        metavar="EM",
        help="连续空格每个占多少 em（默认 0.5）",
    )
    parser.add_argument(
        "--max-lines",
        type=int,
        default=0,
        metavar="N",
        help="最多处理前 N 行（0 表示不限）",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=-1,
        metavar="N",
        help="每 N 行拆成一个独立的 KaTeX 公式块；-1=自动（超过 250 行按 100 行拆），"
        "0=不拆分",
    )
    parser.add_argument(
        "--no-font-style",
        action="store_true",
        help="忽略主题的 fontStyle（粗体/斜体/下划线/删除线）",
    )
    parser.add_argument(
        "--tokenizer",
        choices=("auto", "node", "python"),
        default="auto",
        help="分词后端：auto（优先 Node，失败回退 Python）/ node / python（默认 auto）",
    )
    parser.add_argument(
        "--node-tokenizer",
        dest="tokenizer",
        action="store_const",
        const="node",
        help="等价于 --tokenizer node（需在 node/ 目录 npm install）",
    )
    parser.add_argument(
        "--python-tokenizer",
        dest="tokenizer",
        action="store_const",
        const="python",
        help="等价于 --tokenizer python（纯 Python，无 Node 依赖）",
    )
    parser.add_argument(
        "--dump-scopes",
        action="store_true",
        help="把每个 token 的作用域输出到 stderr，便于调试语法文件",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="输出详细信息与规则转换警告",
    )
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    return parser


def discover_theme_files() -> List[str]:
    suffixes = (".json", ".jsonc", ".tmtheme", ".plist")
    result: List[str] = []
    seen = set()
    for directory in theme_search_dirs():
        if not os.path.isdir(directory):
            continue
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name.lower())
        except OSError:
            continue
        for entry in entries:
            if not entry.is_file():
                continue
            lower = entry.name.lower()
            if not lower.endswith(suffixes):
                continue
            real = os.path.realpath(entry.path)
            if real in seen:
                continue
            seen.add(real)
            result.append(entry.path)
    return result


def list_themes(stream: Any = None) -> None:
    out = stream if stream is not None else sys.stderr
    print("内置主题：", file=out)
    for key in BUILTIN_THEMES:
        theme = theme_from_builtin(key)
        print(
            "  %-13s %-22s 背景 %s  前景 %s"
            % (key, theme.name, theme.background, theme.foreground),
            file=out,
        )
    print("", file=out)
    theme_files = discover_theme_files()
    if theme_files:
        print("主题文件（用 -t <路径> 选择）：", file=out)
        for path in theme_files:
            print("  %s" % path, file=out)
    else:
        print("没有在 themes/ 目录找到主题文件。", file=out)
    print("", file=out)
    print(
        "示例：python3 code2katex.py input/factorial_go.go -t themes/2026-dark.json",
        file=out,
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_grammars:
        dirs = list(args.grammar_dir) + default_grammar_dirs(args.code)
        grammars = discover_grammars(dirs, verbose=args.verbose)
        print_grammar_list(grammars, sys.stdout)
        if args.list_themes:
            print("", file=sys.stdout)
            list_themes(sys.stdout)
        return 0

    if args.list_themes:
        list_themes(sys.stdout)
        return 0

    if args.indent_unit <= 0:
        raise AppError("--indent-unit 必须大于 0。")
    if args.tab_size <= 0:
        raise AppError("--tab-size 必须大于 0。")
    if args.space_width <= 0:
        raise AppError("--space-width 必须大于 0。")
    if args.chunk_size < -1:
        raise AppError("--chunk-size 必须为 -1（自动）、0（不拆）或正整数。")

    code_path = args.code
    if not code_path:
        if sys.stdin.isatty():
            code_path = _prompt("代码文件路径：").strip()
            if not code_path:
                raise AppError("未提供代码文件。")
        else:
            code_path = "-"

    code_text, real_code_path = read_code(code_path)
    code_text = code_text.replace("\r\n", "\n").replace("\r", "\n")

    # 先展开 tab，使缩进与渲染列一致；大多数语法规则不依赖 tab 字符本身。
    code_text = "\n".join(
        line.expandtabs(args.tab_size) for line in code_text.split("\n")
    )

    if args.max_lines and args.max_lines > 0:
        raw_lines = code_text.split("\n")
        if len(raw_lines) > args.max_lines:
            code_text = "\n".join(raw_lines[: args.max_lines])
            _eprint("提示: 只处理前 %d 行。" % args.max_lines)

    grammar = resolve_grammar(
        args.grammar, real_code_path, args.grammar_dir, args.verbose
    )
    theme = load_theme_auto(args.theme, real_code_path)

    if args.verbose:
        _eprint("语法: %s" % grammar.display_name)
        _eprint("scopeName: %s" % (grammar.scope_name or "（无）"))
        _eprint("语法文件: %s" % grammar.path)
        _eprint(
            "主题: %s（%s，背景 %s，前景 %s）"
            % (theme.name, theme.source or "内置", theme.background, theme.foreground)
        )

    compiler = None
    tokenizer = None
    tokenizer_mode = args.tokenizer
    if grammar.scope_name == PLAIN_TEXT_SCOPE:
        # 空规则纯文本不需要 Node/Oniguruma，直接走 Python 更快。
        tokenizer_mode = "python"
    node_available, node_reason = node_backend_status()
    if tokenizer_mode == "auto":
        tokenizer_mode = "node" if node_available else "python"
        if (
            not node_available
            and grammar.scope_name in {"source.cpp", "source.go"}
        ):
            _eprint(
                "提示: Node/Oniguruma 后端不可用（%s），%s 已回退纯 Python；"
                "C++/Go 效果会变差。在 node/ 目录执行 npm install 后可恢复。"
                % (node_reason, grammar.scope_name)
            )

    if tokenizer_mode == "node":
        if args.verbose:
            _eprint("分词后端: Node + vscode-textmate/Oniguruma")
        all_tokens = tokenize_with_node(grammar, code_text, verbose=args.verbose)
    else:
        if (
            args.tokenizer == "python"
            and grammar.scope_name in {"source.cpp", "source.go"}
        ):
            _eprint(
                "提示: %s 在纯 Python 后端下只能近似分词；"
                "可加 --tokenizer node 使用 Oniguruma 精确匹配。"
                % grammar.scope_name
            )
        if args.verbose:
            _eprint("分词后端: 纯 Python")
        compiler = GrammarCompiler(grammar, verbose=args.verbose)
        tokenizer = Tokenizer(compiler, grammar, verbose=args.verbose)
        all_tokens = tokenizer.tokenize(code_text)

    lines = code_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines:
        lines = [""]
    if len(lines) != len(all_tokens):
        # 正常情况下两者一致；保护性截断。
        length = min(len(lines), len(all_tokens))
        lines = lines[:length]
        all_tokens = all_tokens[:length]

    if args.dump_scopes:
        for line_no, (line, tokens) in enumerate(zip(lines, all_tokens), 1):
            _eprint("第 %d 行: %r" % (line_no, line))
            for token in tokens:
                _eprint(
                    "  [%d,%d] %r :: %s"
                    % (
                        token.start,
                        token.end,
                        line[token.start : token.end],
                        " > ".join(token.scopes),
                    )
                )

    effective_chunk_size = args.chunk_size
    if effective_chunk_size == -1:
        effective_chunk_size = (
            AUTO_CHUNK_SIZE if len(lines) > AUTO_CHUNK_THRESHOLD else 0
        )
        if effective_chunk_size and args.verbose:
            _eprint(
                "行数 %d 超过 %d，自动按 %d 行分块。"
                % (len(lines), AUTO_CHUNK_THRESHOLD, AUTO_CHUNK_SIZE)
            )

    if len(lines) >= 300 and effective_chunk_size == 0:
        _eprint(
            "提示: 共 %d 行，单个 KaTeX 公式块可能触发宏展开/调用栈限制；"
            "可加 --chunk-size 150 分块。" % len(lines)
        )

    markdown = render_katex(
        all_tokens,
        lines,
        theme,
        indent_unit=args.indent_unit,
        space_width=args.space_width,
        chunk_size=effective_chunk_size,
        use_font_style=not args.no_font_style,
    )

    output_path = args.out
    if output_path is None:
        output_path = default_output_path(real_code_path)
    if output_path in (None, "-"):
        sys.stdout.write(markdown)
        output_path = "-"
    else:
        output_path = os.path.abspath(os.path.expanduser(output_path))
        if os.path.isdir(output_path):
            stem = os.path.splitext(os.path.basename(real_code_path or "code"))[0]
            output_path = os.path.join(output_path, stem + ".md")
        if real_code_path and os.path.abspath(real_code_path) == output_path:
            raise AppError("输出路径不能与代码文件相同，请用 -o 指定其它路径。")
        try:
            output_dir = os.path.dirname(output_path)
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
            with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(markdown)
        except OSError as exc:
            raise AppError("无法写入输出文件：%s（%s）" % (output_path, exc))

    token_count = sum(len(item) for item in all_tokens)
    if args.verbose:
        if tokenizer is not None:
            _eprint(
                "完成：%d 行，%d 个 token，%d 个分词事件。"
                % (len(lines), token_count, tokenizer.event_count)
            )
        else:
            _eprint(
                "完成：%d 行，%d 个 token（Node 后端）。"
                % (len(lines), token_count)
            )
        if compiler is not None:
            failures = compiler.regex_failures
            if failures:
                _eprint("有 %d 条正则无法转换或编译：" % len(failures))
                for source, error in failures[:10]:
                    snippet = source.replace("\n", "\\n")
                    if len(snippet) > 120:
                        snippet = snippet[:117] + "..."
                    _eprint("  - %s\n    %s" % (error, snippet))
            for warning in compiler.warnings[:20]:
                _eprint("  警告: %s" % warning)
            if len(compiler.warnings) > 20:
                _eprint("  ……还有 %d 条警告。" % (len(compiler.warnings) - 20))
    if output_path != "-":
        _eprint("已导出: %s（%d 行）" % (output_path, len(lines)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AppError as error:
        _eprint("错误: %s" % error)
        sys.exit(1)
    except KeyboardInterrupt:
        _eprint("已取消。")
        sys.exit(130)
