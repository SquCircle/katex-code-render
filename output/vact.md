$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{// 词法器}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{class} \textcolor{#4EC9B0}{Lexer} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{constructor}(\textcolor{#ffa657}{input}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.code }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ input;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ input.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.line }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.windowLeft }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.windowRight }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 数字}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NUMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NUMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 字符串}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DOUBLE\_STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DOUBLE\_STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{SINGLE\_STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"SINGLE\_STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 标识符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IDENTIFIER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IDENTIFIER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 标签}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LABEL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LABEL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 单字符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{PLUS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"PLUS"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// +}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MINUS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MINUS"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// -}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DIVIS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DIVIS"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// /}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MULTI:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MULTI"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// *}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{POWER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"POWER"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// \textasciicircum{}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{COMMA:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"COMMA"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DOT"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// .}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{SEMICOLON:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"SEMICOLON"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_PAREN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_PAREN"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// (}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_PAREN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_PAREN"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// )}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_BRACE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_BRACE"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_BRACE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_BRACE"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// \}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_SQUARE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_SQUARE"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// [}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_SQUARE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_SQUARE"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ]}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{QUESTION:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"QUESTION"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ?}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{COLON:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"COLON"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// :}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{AND:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"AND"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// \&}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OR:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OR"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// |}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 前瞻字符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !=}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_TRIPLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_TRIPLE\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !==}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// =}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DOUBLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DOUBLE\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ==}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{TRIPLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"TRIPLE\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ===}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// <}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// <=}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// >}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// >=}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 关键字}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ELSE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ELSE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LOOP:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LOOP"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RETURN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RETURN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_ARROW:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_ARROW"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ->}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 结束符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EOF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EOF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#a5d6ff}{"if"}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#a5d6ff}{"else"}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{ELSE}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#a5d6ff}{"loop"}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#a5d6ff}{"return"}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RETURN}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NULL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NULL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LINE\_COMMENT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LINE\_COMMENT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MORE\_COMMENT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MORE\_COMMENT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LABEL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LABEL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NUMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NUMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NAME:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NAME"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// 工具函数}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{peek}(\textcolor{#ffa657}{n} \textcolor{#d4d4d4}{=} \textcolor{#b5cea8}{0}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{char}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.code[}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{+}\textcolor{#c9d1d9}{ n];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (char) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ char}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}0}\textcolor{#a5d6ff}{"}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{advance}(\textcolor{#ffa657}{n} \textcolor{#d4d4d4}{=} \textcolor{#b5cea8}{1}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ i }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{; i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ n; i}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{>=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.code[}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos] }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.line}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// 状态机}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{tokenize}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.line }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tokens}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{startLine}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.line;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{startColumn}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{//console.log(`\$\{startLine\}, \$\{startColumn\}`)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (status }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{) \{ }\textcolor{#8b949e}{// 状态入口}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 注释}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"/"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"/"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{LINE\_COMMENT}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{":"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{MORE\_COMMENT}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 数字}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{0-9}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 双引号字符串}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{DOUBLE\_STRING}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 单引号字符串}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{SINGLE\_STRING}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 标签}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"@"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 名字}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{a-zA-Z}\textcolor{#d16969}{\_}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NAME}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 运算符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{()) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 多字符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"!"}\textcolor{#c9d1d9}{: }\textcolor{#8b949e}{// 感叹号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 严格不等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_TRIPLE\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"!=="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{3}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 不等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"!="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 逻辑非}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"!"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{: }\textcolor{#8b949e}{// 等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 严格等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{TRIPLE\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"==="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{3}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 双等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOUBLE\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"=="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 赋值等号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"<"}\textcolor{#c9d1d9}{: }\textcolor{#8b949e}{// 小于号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 小于等于}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"<="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 小于}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"<"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{">"}\textcolor{#c9d1d9}{: }\textcolor{#8b949e}{// 大于号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"="}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 大于等于}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER\_EQUAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{">="}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 大于}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{">"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"-"}\textcolor{#c9d1d9}{: }\textcolor{#8b949e}{// 减号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{">"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 右箭头}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_ARROW}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"->"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 减号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MINUS}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"-"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 单字符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"+"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{PLUS}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"+"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"/"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DIVIS}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"/"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"*"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MULTI}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"*"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\textasciicircum{}"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{POWER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\textasciicircum{}"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{","}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COMMA}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{","}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"."}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOT}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"."}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{";"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{SEMICOLON}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{";"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"("}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"("}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{")"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{")"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\{"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_BRACE}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\{"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\}"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\}"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"["}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_SQUARE}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"["}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"]"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_SQUARE}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"]"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{/*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{case "?":}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{tokens.push(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{type: this.tokenType.QUESTION,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{value: "?",}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{line: startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{column: startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{this.advance();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{continue;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{*/}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{":"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COLON}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{":"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\&"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{AND}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"\&"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"|"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{OR}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"|"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 空白字符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#d16969}{\textbackslash{}s}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知的符号"}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#d2a8ff}{peek}\textcolor{#D4D4D4}{()}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{" 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (status) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 注释}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{LINE\_COMMENT}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{MORE\_COMMENT}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{":"}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"/"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 双引号字符串}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{DOUBLE\_STRING}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的双引号字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{escape}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (escape }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}0}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (escape) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"n"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"r"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}r}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"t"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}t}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知的转义字符"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{escape}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{"`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{!=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 单引号字符串}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{SINGLE\_STRING}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的单引号字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{escape}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (escape }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}0}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (escape) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}"}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"n"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"r"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}r}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"t"}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}t}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{);}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知的转义字符"}\textcolor{#d7ba7d}{\textbackslash{}\textbackslash{}}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{escape}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{"`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{!=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"'"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 数字}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{0-9}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"."}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (buffer.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"."}\textcolor{#c9d1d9}{)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{parseFloat}\textcolor{#c9d1d9}{(buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{)),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{0-9}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{))) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{parseFloat}\textcolor{#c9d1d9}{(buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{)),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{parseFloat}\textcolor{#c9d1d9}{(buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{)),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 标签}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{a-zA-Z0-9}\textcolor{#d16969}{\_}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 标识符}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NAME}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#a5d6ff}{/}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{a-zA-Z0-9}\textcolor{#d16969}{\_}\textcolor{#CE9178}{]}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{test}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{())) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{buffer.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{name}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{type}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{[name] }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{[name] }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ type,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ name,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{buffer }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{status }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (status }\textcolor{#d4d4d4}{!=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NULL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (status) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{SINGLE\_STRING}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的单引号字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{DOUBLE\_STRING}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{SyntaxError}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未闭合的双引号字符串 位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{parseFloat}\textcolor{#c9d1d9}{(buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{)),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.statusType.}\textcolor{#79c0ff}{NAME}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{name}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ buffer.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{""}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{type}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{[name] }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{[name] }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ type,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ name,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ startLine,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ startColumn,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{tokens.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{EOF}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"}\textcolor{#d7ba7d}{\textbackslash{}0}\textcolor{#a5d6ff}{"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ tokens;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{// 语法分析器（修复版）}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{class} \textcolor{#4EC9B0}{Parser} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{constructor}(\textcolor{#ffa657}{input}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokens }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ input;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NUMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NUMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IDENTIFIER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IDENTIFIER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LABEL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LABEL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{PLUS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"PLUS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MINUS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MINUS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DIVIS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DIVIS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MULTI:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MULTI"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{POWER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"POWER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{COMMA:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"COMMA"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DOT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{SEMICOLON:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"SEMICOLON"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_PAREN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_PAREN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_PAREN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_PAREN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_BRACE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_BRACE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_BRACE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_BRACE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LEFT\_SQUARE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LEFT\_SQUARE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_SQUARE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_SQUARE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{QUESTION:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"QUESTION"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{COLON:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"COLON"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{AND:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"AND"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OR:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OR"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_TRIPLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_TRIPLE\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EQUAL"}\textcolor{#c9d1d9}{,}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DOUBLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DOUBLE\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{TRIPLE\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"TRIPLE\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ELSE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ELSE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LOOP:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LOOP"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RETURN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RETURN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RIGHT\_ARROW:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RIGHT\_ARROW"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EOF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EOF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{([}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{ELSE}\textcolor{#c9d1d9}{, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RETURN}\textcolor{#c9d1d9}{, ]);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{PROGRAM:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"PROGRAM"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ASSIGN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ASSIGN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IDENT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IDENT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LABEL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LABEL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{BLOCK:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"BLOCK"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF\_ELSE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF\_ELSE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RETURN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RETURN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LOOP:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LOOP"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LITERAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LITERAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OPERA:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OPERA"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{CALL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"CALL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MEMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MEMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{INDEX:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"INDEX"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ARRAY:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ARRAY"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OBJECT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OBJECT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NULL:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// 保留作为空标记}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.literalType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{NUMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NUMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{STRING:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRING"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{BOOLEAN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"BOOLEAN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ADD:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ADD"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{SUB:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"SUB"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MUL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MUL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DIV:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DIV"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{POW:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"POW"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{AND:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"AND"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OR:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OR"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ==}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !=}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRICT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRICT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ===}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRICT\_NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRICT\_NOT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !==}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 工具方法 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{error}(\textcolor{#ffa657}{msg}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{token}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{msg}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{，位于行 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{peek}(\textcolor{#ffa657}{n} \textcolor{#d4d4d4}{=} \textcolor{#b5cea8}{0}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokens[}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{+}\textcolor{#c9d1d9}{ n] }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{EOF}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'}\textcolor{#d7ba7d}{\textbackslash{}0}\textcolor{#a5d6ff}{'}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{advance}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{token}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ token;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{match}(\textcolor{#ffa657}{expType}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{token}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (token.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ expType) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ token;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`期望 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{expType}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{，实际得到 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ : }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{value}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 解析入口 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parse}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseProgram}\textcolor{#c9d1d9}{();}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseProgram}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{body}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{EOF}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{body.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseStatement}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{PROGRAM}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{body}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 语句解析 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseStatement}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// 块语句（以 \{ 开头）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{/*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{if (tok.type === this.tokenType.LEFT\_BRACE) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{const stmt = this.parseBlock();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{this.consumeSemicolon();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{return stmt;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{*/}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// 关键字语句}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#79c0ff}{KEYWORDS}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(tok.type)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseKeyword}\textcolor{#c9d1d9}{(); }\textcolor{#8b949e}{// 后续实现 if/else/loop/return}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// 标识符开头的语句：赋值、调用、数组/点操作}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{/*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{if (tok.type === this.tokenType.IDENTIFIER) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{const next = this.peek(1);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{if (next.type === this.tokenType.EQUAL) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{const stmt = this.parseAssignOrExpr();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{this.consumeSemicolon();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{return stmt;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{\} else if (next.type === this.tokenType.LEFT\_PAREN) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{const stmt = this.parseCallment();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{this.consumeSemicolon();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{return stmt;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{\} else \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 单纯表达式（如 a + b）或标识符单独一行}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{const stmt = this.parseExpression();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{this.consumeSemicolon();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{return stmt;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{*/}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// 其他表达式（数字、字符串、括号等）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseAssignOrExpr}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{consumeSemicolon}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ stmt;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// 消费可选的分号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{consumeSemicolon}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{SEMICOLON}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 赋值 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseLeftHandSide}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseIdentifier}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`赋值左值期望标识符，实际得到 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{tok}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{next}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (next.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOT}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{propToken}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (propToken.type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`属性访问期望得到标识符，实际得到}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{propToken}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{propToken}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{value}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseMember}\textcolor{#c9d1d9}{(expr);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (next.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_SQUARE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{innerExpr}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseIndex}\textcolor{#c9d1d9}{(expr,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{innerExpr);}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_SQUARE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ expr;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseAssignOrExpr}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{savePos}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{try}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{left}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLeftHandSide}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{EQUAL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(); }\textcolor{#8b949e}{// 消耗 '='}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ right }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{ASSIGN}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{left,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{right}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 不是赋值，回退并解析为普通表达式}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ savePos;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{catch}\textcolor{#c9d1d9}{ (e) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{// 解析左值失败（例如以数字开头），回退到表达式}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.pos }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ savePos;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 标识符 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseIdentifier}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{token}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (token.type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`期望标识符，实际得到 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{IDENT}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ token.value}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 函数调用 ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseCallment}(\textcolor{#ffa657}{func}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// const func = this.parseIdentifier();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{params}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{do}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{params.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COMMA}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{CALL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{func,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{params}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 块 \{ label? (params?) -> body \} ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseBlock}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_BRACE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ label }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{label }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLabel}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ params }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{(); }\textcolor{#8b949e}{// 左括号}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{params }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{do}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{params.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseIdentifier}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COMMA}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_ARROW}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ body }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{) \{}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{body.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseStatement}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{label,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{params,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{body}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseLabel}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{token}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (token.type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`期望标签，实际得到 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{token}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ token.value}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 表达式解析（优先级分层） ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseExpression}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLogicalOr}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseLogicalOr}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLogicalAnd}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{OR}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLogicalAnd}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{OR}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseLogicalAnd}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseComparison}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{AND}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseComparison}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{AND}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseComparison}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseAdditive}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{type}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ tok.type;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS\_EQUAL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER\_EQUAL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOUBLE\_EQUAL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{TRIPLE\_EQUAL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_EQUAL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_TRIPLE\_EQUAL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseAdditive}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ op;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (type) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{LESS}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LESS\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{LESS\_EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{GREATER}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{GREATER\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{GREATER\_EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOUBLE\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{TRIPLE\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{STRICT\_EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{NOT\_EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT\_TRIPLE\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{op }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{STRICT\_NOT\_EQUAL}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, op);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseAdditive}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseMultiplicative}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{PLUS}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MINUS}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{op}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{PLUS}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{ADD}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{SUB}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseMultiplicative}\textcolor{#c9d1d9}{();}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, op);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseMultiplicative}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parsePower}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MULTI}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DIVIS}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{op}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MULTI}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{MUL}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{DIV}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parsePower}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, op);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parsePower}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseUnary}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{POWER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parsePower}\textcolor{#c9d1d9}{(); }\textcolor{#8b949e}{// 右结合}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{left }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(left, right, }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{POW}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseUnary}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{MINUS}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{operand}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseUnary}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{op}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NOT}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{NOT}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{SUB}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{makeOpera}\textcolor{#c9d1d9}{(}\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{, operand, op); }\textcolor{#8b949e}{// 一元运算 left 为 null}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parsePrimary}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parsePrimary}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{NUMBER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LITERAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Number}\textcolor{#c9d1d9}{(tok.value),}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{literalType:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.literalType.}\textcolor{#79c0ff}{NUMBER}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LITERAL}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ tok.value,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{literalType:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.literalType.}\textcolor{#79c0ff}{STRING}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseIdentifier}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseKeyword}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseKeyword}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_BRACE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ ((}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{).type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{).type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{).type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COLON}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseObject}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseBlock}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_PAREN}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (tok.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_SQUARE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseArray}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`无法解析的 primary: }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{tok}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ (}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{tok}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{value}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{)`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{next}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (next.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_PAREN}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseCallment}\textcolor{#c9d1d9}{(expr);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (next.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{DOT}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{propToken}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (propToken.type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`属性访问期望得到标识符，实际得到}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{propToken}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{propToken}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{value}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseMember}\textcolor{#c9d1d9}{(expr);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (next.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_SQUARE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{innerExpr}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{expr }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseIndex}\textcolor{#c9d1d9}{(expr,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{innerExpr);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_SQUARE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ expr}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseArray}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{node}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{ARRAY}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{member:}\textcolor{#c9d1d9}{[]}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_SQUARE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_SQUARE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{do}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{node.attr.member.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COMMA}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_SQUARE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ node;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseObject}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{node}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{OBJECT}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{object:}\textcolor{#c9d1d9}{ \{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LEFT\_BRACE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{do}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ key;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{key }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{STRING}\textcolor{#c9d1d9}{).value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{key }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IDENTIFIER}\textcolor{#c9d1d9}{).value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`对象键必须是字符串或标识符`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COLON}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{value}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{node.attr.object[key] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{COMMA}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{());}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{match}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ node;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseMember}(\textcolor{#ffa657}{obj}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{MEMBER}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{object:}\textcolor{#c9d1d9}{ obj,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{property:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().value,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseIndex}(\textcolor{#ffa657}{obj}, \textcolor{#ffa657}{inner}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{INDEX}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{object:}\textcolor{#c9d1d9}{ obj,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{index:}\textcolor{#c9d1d9}{ inner,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// 辅助生成运算节点}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{makeOpera}(\textcolor{#ffa657}{left}, \textcolor{#ffa657}{right}, \textcolor{#ffa657}{operator}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{OPERA}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{operator,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{left,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{right}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// ---------- 关键字语句（骨架，可扩展） ----------}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{parseKeyword}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tok}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (tok.type) \{}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// 简单实现：if (cond) stmt else stmt}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{cond}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{thenStmt}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseBlock}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ elseStmt }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{ELSE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{advance}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{elseStmt }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseKeyword}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{elseStmt }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseBlock}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{consumeSemicolon}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{cond,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{thenBlock:}\textcolor{#c9d1d9}{ thenStmt,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{elseBlock:}\textcolor{#c9d1d9}{ elseStmt}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#8b949e}{// loop stmt}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{loopBody}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseStatement}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{consumeSemicolon}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{body:}\textcolor{#c9d1d9}{ loopBody}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RETURN}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ label }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{LABEL}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{label }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseLabel}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ retVal }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{SEMICOLON}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.tokenType.}\textcolor{#79c0ff}{RIGHT\_BRACE}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{retVal }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{parseExpression}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{consumeSemicolon}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{RETURN}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{label,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#9CDCFE}{value:}\textcolor{#c9d1d9}{ retVal}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{peek}\textcolor{#c9d1d9}{().column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知关键字: }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{tok}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{// 递归下降解释器}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{// 环境}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{class} \textcolor{#4EC9B0}{Enviroment} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{constructor}(\textcolor{#ffa657}{parent} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{null}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.parent }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ parent;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.logs }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{assign}(\textcolor{#ffa657}{name}, \textcolor{#ffa657}{value}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (name }\textcolor{#569cd6}{in}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars[name] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.parent) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#8b949e}{// 尝试在父环境链中查找并赋值}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.parent.}\textcolor{#d2a8ff}{assign}\textcolor{#c9d1d9}{(name, value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#8b949e}{// 若没有父环境，则直接在当前环境定义（隐式创建）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars[name] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{get}(\textcolor{#ffa657}{name}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (name }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"true"}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (name }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"false"}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{false}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (name }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"null"}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (name }\textcolor{#569cd6}{in}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars[name];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.parent)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.parent.}\textcolor{#d2a8ff}{get}\textcolor{#c9d1d9}{(name);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未定义的变量}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{name}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{def}(\textcolor{#ffa657}{name},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ffa657}{value}) \textcolor{#c9d1d9}{\{}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.vars[name] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{class} \textcolor{#4EC9B0}{Return} \textcolor{#569cd6}{extends} \textcolor{#4EC9B0}{Error} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{constructor}(\textcolor{#ffa657}{label} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{null}, \textcolor{#ffa657}{value}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{super}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{"Return"}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.label }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ label;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.value }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{class} \textcolor{#4EC9B0}{Interpreter} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{constructor}(\textcolor{#ffa657}{lib} \textcolor{#d4d4d4}{=} \{\}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.globalEnv }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Enviroment}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.logs }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{PROGRAM:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"PROGRAM"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ASSIGN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ASSIGN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IDENT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IDENT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LABEL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LABEL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{BLOCK:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"BLOCK"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{IF\_ELSE:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"IF\_ELSE"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{RETURN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"RETURN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LOOP:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LOOP"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LITERAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LITERAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OPERA:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OPERA"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{CALL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"CALL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MEMBER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MEMBER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{INDEX:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"INDEX"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ARRAY:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ARRAY"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OBJECT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OBJECT"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NULL:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// 保留作为空标记}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{ADD:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ADD"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{SUB:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"SUB"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{MUL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"MUL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{DIV:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"DIV"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{POW:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"POW"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{AND:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"AND"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{OR:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"OR"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ==}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !=}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{NOT:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"NOT"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRICT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRICT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// ===}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{STRICT\_NOT\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"STRICT\_NOT\_EQUAL"}\textcolor{#c9d1d9}{, }\textcolor{#8b949e}{// !==}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{LESS\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LESS\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#9CDCFE}{GREATER\_EQUAL:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"GREATER\_EQUAL"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.logType }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{freeze}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{LOG:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"LOG"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{WARN:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"WARN"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{ERROR:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"ERROR"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{[}\textcolor{#79c0ff}{func}\textcolor{#c9d1d9}{, }\textcolor{#79c0ff}{value}\textcolor{#c9d1d9}{]}\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{entries}\textcolor{#c9d1d9}{(lib)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (value.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"js"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.globalEnv.}\textcolor{#d2a8ff}{def}\textcolor{#c9d1d9}{(func, value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (value.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"vact"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{lexer}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Lexer}\textcolor{#c9d1d9}{(value.func);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tokens}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ lexer.}\textcolor{#d2a8ff}{tokenize}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{parser}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Parser}\textcolor{#c9d1d9}{(tokens);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{ast}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ parser.}\textcolor{#d2a8ff}{parse}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(ast);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{bodyStatements}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ ast.attr.body;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (bodyStatements.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ bodyStatements[}\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{].type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`vact 函数定义必须是一个块表达式，但得到了 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{bodyStatements}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{length}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 条语句`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{funcNode}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ bodyStatements[}\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{]; }\textcolor{#8b949e}{// 提取真正的 BLOCK 节点}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.globalEnv.}\textcolor{#d2a8ff}{def}\textcolor{#c9d1d9}{(func,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{funcNode);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{loc}(\textcolor{#ffa657}{node}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{line}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.line }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ node.line }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"?"}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{column}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.column }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ node.column }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"?"}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{`位于行}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{line}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ 列}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{column}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{error}(\textcolor{#ffa657}{msg}, \textcolor{#ffa657}{loc}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.logs.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.logType.}\textcolor{#79c0ff}{ERROR}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{msg:}\textcolor{#c9d1d9}{ msg,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ loc.line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ loc.column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\});}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{evaluate}(\textcolor{#ffa657}{node}, \textcolor{#ffa657}{env} \textcolor{#d4d4d4}{=} \textcolor{#79c0ff}{this}.\textcolor{#c9d1d9}{globalEnv}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{node)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{undefined}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{loc}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{loc}\textcolor{#c9d1d9}{(node);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (node.type) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{PROGRAM}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ result;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ node.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{result }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(stmt, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ result;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{node.attr.env }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ env;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ node;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{ASSIGN}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{left}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.right, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{setValue}\textcolor{#c9d1d9}{(left, right, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ right;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{IDENT}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ env.}\textcolor{#d2a8ff}{get}\textcolor{#c9d1d9}{(node.attr.value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LITERAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ node.attr.value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{OPERA}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{op}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.operator;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{left}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.left;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{right}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.right;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (left }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{operand}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(right, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (op) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{NOT}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{operand;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{SUB}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{-}\textcolor{#c9d1d9}{operand;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知一元运算符}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{op}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{lval}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(left,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{rval}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(right,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (op) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{ADD}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (lval }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"object"}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ lval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{(rval }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ rval }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"object"}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ rval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`非法的加法操作值}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{rval}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{combineBody}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [}\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{lval.attr.body,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{rval.attr.body];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{env:}\textcolor{#c9d1d9}{ lval.env,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{label:}\textcolor{#c9d1d9}{ lval.attr.label,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{params:}\textcolor{#c9d1d9}{ lval.attr.params,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{body:}\textcolor{#c9d1d9}{ combineBody,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ rval.line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ rval.column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{+}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{SUB}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{-}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{MUL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ ((lval }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"object"}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ lval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ (rval }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ rval }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"object"}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ rval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ b;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ n;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (lval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{Number.}\textcolor{#d2a8ff}{isFinite}\textcolor{#c9d1d9}{(rval)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`非法的乘法操作值}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{rval}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{b }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ lval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{n }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (rval.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{Number.}\textcolor{#d2a8ff}{isFinite}\textcolor{#c9d1d9}{(lval)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`非法的乘法操作值}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{lval}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#c9d1d9}{b }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{22em}\textcolor{#c9d1d9}{n }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ lval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{split}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ i }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{; i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ n; i}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{split.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{b.attr.body);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{env:}\textcolor{#c9d1d9}{ b.env,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{attr:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{label:}\textcolor{#c9d1d9}{ b.attr.label,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{params:}\textcolor{#c9d1d9}{ b.attr.params,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#9CDCFE}{body:}\textcolor{#c9d1d9}{ split,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{line:}\textcolor{#c9d1d9}{ b.line,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#9CDCFE}{column:}\textcolor{#c9d1d9}{ b.column,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{*}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{DIV}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{/}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{POW}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{**}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{AND}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{OR}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{==}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{NOT\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{!=}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{STRICT\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{STRICT\_NOT\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{LESS}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{LESS\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{<=}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{GREATER}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{>}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.operaType.}\textcolor{#79c0ff}{GREATER\_EQUAL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ lval }\textcolor{#d4d4d4}{>=}\textcolor{#c9d1d9}{ rval;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知二元运算符}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{op}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{ARRAY}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{arr}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{item}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ node.attr.member) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{arr.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(item, env));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ arr;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{OBJECT}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{obj}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{[}\textcolor{#79c0ff}{key}\textcolor{#c9d1d9}{, }\textcolor{#79c0ff}{valueNode}\textcolor{#c9d1d9}{]}\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ Object.}\textcolor{#d2a8ff}{entries}\textcolor{#c9d1d9}{(node.attr.object)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{obj[key] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(valueNode, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ obj;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{MEMBER}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{INDEX}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{getValue}\textcolor{#c9d1d9}{(node, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{CALL}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{func}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.func, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{args}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.params.}\textcolor{#d2a8ff}{map}\textcolor{#c9d1d9}{(}\textcolor{#ffa657}{p}\textcolor{#c9d1d9}{ }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(p, env));}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ func }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"function"}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{func}\textcolor{#c9d1d9}{(}\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{args);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{func.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`非函数调用 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{node}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{attr}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{func}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{attr}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{value}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{params}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ func.attr.params }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{callEnv}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Enviroment}\textcolor{#c9d1d9}{(env);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 不足参数填充 null，多余实参忽略}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ i }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{; i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ params.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{; i}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{name}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ params[i].attr.value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{value}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ (i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ args.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ args[i] }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{callEnv.}\textcolor{#d2a8ff}{assign}\textcolor{#c9d1d9}{(name,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{blockLabel}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ func.attr.label }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ func.attr.label.attr.value }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{try}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ func.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(stmt, callEnv);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{catch}\textcolor{#c9d1d9}{ (e) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (e }\textcolor{#569cd6}{instanceof}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Return}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (blockLabel }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ e.label }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ e.label }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ blockLabel) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ e.value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ e;}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(e,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{loc);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{false}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{cond}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.cond, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (cond) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{thenBlock}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.thenBlock;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (thenBlock }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ thenBlock.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 创建独立环境执行 then 块}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{blockEnv}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Enviroment}\textcolor{#c9d1d9}{(env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ thenBlock.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(stmt, blockEnv);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{elseBlock}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.elseBlock;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (elseBlock) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (elseBlock.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{IF}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// else if：递归执行，条件判断在外层环境，分支内部会再建环境}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(elseBlock, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (elseBlock.type }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{blockEnv}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Enviroment}\textcolor{#c9d1d9}{(env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ elseBlock.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(stmt, blockEnv);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{LOOP}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{bodyBlock}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.body;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{bodyBlock }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ bodyBlock.type }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{BLOCK}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`loop 体应为块，实际得到 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{bodyBlock}\textcolor{#D4D4D4}{ }\textcolor{#d4d4d4}{?}\textcolor{#D4D4D4}{ }\textcolor{#79c0ff}{bodyBlock}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#D4D4D4}{ }\textcolor{#d4d4d4}{:}\textcolor{#D4D4D4}{ }\textcolor{#a5d6ff}{'null'}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 获取循环标签（用于匹配 return）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{blockLabel}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ bodyBlock.attr.label }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ bodyBlock.attr.label.attr.value }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 获取形参列表（可为 null）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{params}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ bodyBlock.attr.params }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{// 初始状态：第一次迭代时参数值为 undefined}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ state }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{undefined}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{while}\textcolor{#c9d1d9}{ (}\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 为本次迭代创建新的环境（继承外部环境）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{loopEnv}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Enviroment}\textcolor{#c9d1d9}{(env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 绑定参数：只支持第一个参数传递状态，其余参数默认为 undefined}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#8b949e}{// 在 loop 分支中，将参数绑定部分改为：}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (params.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{>}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{initState}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ (state }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{undefined}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ state; }\textcolor{#8b949e}{// 默认初始值为 0}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{loopEnv.}\textcolor{#d2a8ff}{def}\textcolor{#c9d1d9}{(params[}\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{].attr.value, initState);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ i }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{; i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ params.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{; i}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{loopEnv.}\textcolor{#d2a8ff}{def}\textcolor{#c9d1d9}{(params[i].attr.value, }\textcolor{#569cd6}{undefined}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{try}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 执行循环体中的所有语句}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{stmt}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{of}\textcolor{#c9d1d9}{ bodyBlock.attr.body) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(stmt, loopEnv);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 若循环体正常结束（无 return），保持 state 不变，继续循环}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// （这可能导致无限循环，用户需确保有 return 来改变状态）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{catch}\textcolor{#c9d1d9}{ (e) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (e }\textcolor{#569cd6}{instanceof}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Return}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#8b949e}{// 检查标签是否匹配当前循环}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (e.label }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ blockLabel }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ e.label }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ blockLabel) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#8b949e}{// 匹配：循环的 return}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (e.value }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{false}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{; }\textcolor{#8b949e}{// 退出循环}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#c9d1d9}{state }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ e.value; }\textcolor{#8b949e}{// 更新状态，继续下一次迭代}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{20em}\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#8b949e}{// 标签不匹配，向上传播（可能是函数的 return）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{18em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ e;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{16em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#8b949e}{// 其他错误记录并终止}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(e, loc);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{14em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{false}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.nodeType.}\textcolor{#79c0ff}{RETURN}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{val}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.value }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.value, env) }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{undefined}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{label}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ node.attr.label }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ node.attr.label.attr.value }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{//console.log(`label: \$\{label\}`);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#8b949e}{//console.log(`val: \$\{val\}`);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Return}\textcolor{#c9d1d9}{(label, val);}}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`未知节点类型}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{node}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{type}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{getValue}(\textcolor{#ffa657}{node}, \textcolor{#ffa657}{env}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{loc}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{loc}\textcolor{#c9d1d9}{(node);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (node.type) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'IDENT'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ env.}\textcolor{#d2a8ff}{get}\textcolor{#c9d1d9}{(node.attr.value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'MEMBER'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{obj}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{getValue}\textcolor{#c9d1d9}{(node.attr.object, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (obj }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ obj }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'object'}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`无法访问属性 "}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{node}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{attr}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{property}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{" 于非对象 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ obj[node.attr.property];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'INDEX'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{obj}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{getValue}\textcolor{#c9d1d9}{(node.attr.object,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{index}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.index,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (obj }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ obj }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'object'}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`无法索引非对象 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ obj[index];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`不是有效的左值 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{setValue}(\textcolor{#ffa657}{node}, \textcolor{#ffa657}{value}, \textcolor{#ffa657}{env}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{loc}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{loc}\textcolor{#c9d1d9}{(node);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{switch}\textcolor{#c9d1d9}{ (node.type) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'IDENT'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env.}\textcolor{#d2a8ff}{assign}\textcolor{#c9d1d9}{(node.attr.value, value);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'MEMBER'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{obj}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{getValue}\textcolor{#c9d1d9}{(node.attr.object, env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (obj }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ obj }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'object'}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`无法设置属性 "}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{node}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{attr}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{property}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{" 于非对象 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{obj[node.attr.property] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{case}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'INDEX'}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{obj}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{getValue}\textcolor{#c9d1d9}{(node.attr.object,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{index}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{evaluate}\textcolor{#c9d1d9}{(node.attr.index,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{env);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (obj }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{typeof}\textcolor{#c9d1d9}{ obj }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'object'}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{12em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`无法设置索引于非对象 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#c9d1d9}{obj[index] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ value;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{10em}\textcolor{#C586C0}{break}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{6em}\textcolor{#C586C0}{default}\textcolor{#c9d1d9}{:}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{8em}\textcolor{#C586C0}{throw}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`不是有效的赋值目标 }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{loc}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{code} \textcolor{#d4d4d4}{=} \textcolor{#a5d6ff}{`}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#a5d6ff}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#a5d6ff}{print2("'a'")}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#a5d6ff}{\}();}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#a5d6ff}{`};}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{lexer} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{new} \textcolor{#d2a8ff}{Lexer}(\textcolor{#c9d1d9}{code});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{tokens} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{lexer}.\textcolor{#d2a8ff}{tokenize}();}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{parser} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{new} \textcolor{#d2a8ff}{Parser}(\textcolor{#c9d1d9}{tokens});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{ast} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{parser}.\textcolor{#d2a8ff}{parse}();}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{console}.\textcolor{#d2a8ff}{log}(\textcolor{#a5d6ff}{"源代码:}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{"}, \textcolor{#c9d1d9}{code});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{//console.log(tokens);}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{//console.log(JSON.stringify(ast, null, "\hspace{1em}"));}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{lib} \textcolor{#d4d4d4}{=} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#9CDCFE}{print:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"js"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{func:}\textcolor{#c9d1d9}{ console.log,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#9CDCFE}{print2:}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{type:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"vact"}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{func:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{`\{(str) -> print(str)\}`}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{interpreter} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{new} \textcolor{#d2a8ff}{Interpreter}(\textcolor{#c9d1d9}{lib});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{result} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{interpreter}.\textcolor{#d2a8ff}{evaluate}(\textcolor{#c9d1d9}{ast});}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{console}.\textcolor{#d2a8ff}{log}(\textcolor{#a5d6ff}{"日志:"});}}
\end{array}$}
$$

$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{console}.\textcolor{#d2a8ff}{log}(\textcolor{#c9d1d9}{interpreter}.\textcolor{#c9d1d9}{logs});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{console}.\textcolor{#d2a8ff}{log}(\textcolor{#c9d1d9}{result});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{console}.\textcolor{#d2a8ff}{log}(\textcolor{#a5d6ff}{"程序运行结束"});}}
\end{array}$}
$$
