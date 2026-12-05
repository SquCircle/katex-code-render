$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{\#!/usr/bin/env node}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{/**}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* pickCat 个人主页头图上传器 —— 本地服务器}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*\hspace{1.5em}node server.js\hspace{6em}\# 默认 http://localhost:8787}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*\hspace{1.5em}PORT=9000 node server.js}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*\hspace{1.5em}UPSTREAM=https://pickcat.dao3.fun node server.js}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* 为什么需要这个服务器：}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*\hspace{1.5em}1) 后端会校验 Origin，浏览器从 localhost 直连会被 403（CORS/CSRF 拦截）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*\hspace{1.5em}2) 会话 Cookie 是 HttpOnly + Secure，必须同源代理才能带上}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* 所以本服务器把 /api/* 反向代理到上游，页面本身与 API 同源。}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* 零依赖，只用 Node 内置模块（Node >= 18）。}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*/}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{http} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'http'});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{https} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'https'});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{zlib} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'zlib'});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{fs} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'fs'});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{path} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'path'});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \{ \textcolor{#79c0ff}{URL} \} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{require}(\textcolor{#a5d6ff}{'url'});}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{PORT} \textcolor{#d4d4d4}{=} \textcolor{#d2a8ff}{Number}(\textcolor{#c9d1d9}{process}.\textcolor{#c9d1d9}{env}.\textcolor{#79c0ff}{PORT} \textcolor{#d4d4d4}{||} \textcolor{#b5cea8}{8787});}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{HOST} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{process}.\textcolor{#c9d1d9}{env}.\textcolor{#79c0ff}{HOST} \textcolor{#d4d4d4}{||} \textcolor{#a5d6ff}{'127.0.0.1'};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{UPSTREAM} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{process}.\textcolor{#c9d1d9}{env}.\textcolor{#79c0ff}{UPSTREAM} \textcolor{#d4d4d4}{||} \textcolor{#a5d6ff}{'https://pickcat.dao3.fun'};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{PUBDIR} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{path}.\textcolor{#d2a8ff}{join}(\textcolor{#c9d1d9}{\_\_dirname}, \textcolor{#a5d6ff}{'public'});}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{MIME} \textcolor{#d4d4d4}{=} \{}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.html'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'text/html; charset=utf-8'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.js'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'text/javascript; charset=utf-8'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.css'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'text/css; charset=utf-8'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.json'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'application/json; charset=utf-8'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.svg'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'image/svg+xml'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.png'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'image/png'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.webp'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'image/webp'},}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#a5d6ff}{'.ico'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'image/x-icon'},}} \\
\texttt{\textcolor{#BBBEBF}{\};}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{function} \textcolor{#d2a8ff}{serveStatic}(\textcolor{#ffa657}{req}, \textcolor{#ffa657}{res}, \textcolor{#ffa657}{pathname}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ rel }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{decodeURIComponent}\textcolor{#c9d1d9}{(pathname);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (rel }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'/'}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ rel }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{''}\textcolor{#c9d1d9}{) rel }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'/index.html'}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{file}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ path.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{PUBDIR}\textcolor{#c9d1d9}{, path.}\textcolor{#d2a8ff}{normalize}\textcolor{#c9d1d9}{(rel).}\textcolor{#d2a8ff}{replace}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{/}\textcolor{#DCDCAA}{\textasciicircum{}}\textcolor{#CE9178}{([}\textcolor{#d16969}{/}\textcolor{#7ee787}{\textnormal{\textbf{\textbackslash{}\textbackslash{}}}}\textcolor{#CE9178}{])}\textcolor{#d7ba7d}{+}\textcolor{#a5d6ff}{/}\textcolor{#c9d1d9}{, }\textcolor{#a5d6ff}{''}\textcolor{#c9d1d9}{));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{file.}\textcolor{#d2a8ff}{startsWith}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{PUBDIR}\textcolor{#c9d1d9}{)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{403}\textcolor{#c9d1d9}{).}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'forbidden'}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{fs.}\textcolor{#d2a8ff}{readFile}\textcolor{#c9d1d9}{(file, (}\textcolor{#ffa657}{err}\textcolor{#c9d1d9}{, }\textcolor{#ffa657}{buf}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (err) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{404}\textcolor{#c9d1d9}{, \{ }\textcolor{#a5d6ff}{'content-type'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'text/plain; charset=utf-8'}\textcolor{#c9d1d9}{ \}).}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'404 not found'}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{200}\textcolor{#c9d1d9}{, \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#a5d6ff}{'content-type'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{MIME}\textcolor{#c9d1d9}{[path.}\textcolor{#d2a8ff}{extname}\textcolor{#c9d1d9}{(file).}\textcolor{#d2a8ff}{toLowerCase}\textcolor{#c9d1d9}{()] }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'application/octet-stream'}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#a5d6ff}{'cache-control'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'no-store'}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(buf);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{/** 读取请求体（图片最大 \textasciitilde{}20MiB，直接缓冲即可） */}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{function} \textcolor{#d2a8ff}{readBody}(\textcolor{#ffa657}{req}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Promise}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{resolve}\textcolor{#c9d1d9}{, }\textcolor{#ffa657}{reject}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{chunks}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ size }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{req.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'data'}\textcolor{#c9d1d9}{, (}\textcolor{#ffa657}{c}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{size }\textcolor{#d4d4d4}{+=}\textcolor{#c9d1d9}{ c.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (size }\textcolor{#d4d4d4}{>}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{32}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{*}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1024}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{*}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1024}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#d2a8ff}{reject}\textcolor{#c9d1d9}{(}\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{Error}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'request body too large'}\textcolor{#c9d1d9}{));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{req.}\textcolor{#d2a8ff}{destroy}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{chunks.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(c);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{req.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'end'}\textcolor{#c9d1d9}{, () }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{resolve}\textcolor{#c9d1d9}{(Buffer.}\textcolor{#d2a8ff}{concat}\textcolor{#c9d1d9}{(chunks)));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{req.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'error'}\textcolor{#c9d1d9}{, reject);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{/** 改写上游 Set-Cookie：去掉 Domain / Secure，本地 http 才能存下并发送 */}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{function} \textcolor{#d2a8ff}{rewriteCookies}(\textcolor{#ffa657}{setCookie}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (}\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{setCookie) }\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{list}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Array.}\textcolor{#d2a8ff}{isArray}\textcolor{#c9d1d9}{(setCookie) }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ setCookie }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ [setCookie];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ list.}\textcolor{#d2a8ff}{map}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{c}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{c}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{split}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{';'}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{filter}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{p}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{k}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ p.}\textcolor{#d2a8ff}{trim}\textcolor{#c9d1d9}{().}\textcolor{#d2a8ff}{toLowerCase}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{k.}\textcolor{#d2a8ff}{startsWith}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'domain='}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ k }\textcolor{#d4d4d4}{!==}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'secure'}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{\})}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{join}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{';'}\textcolor{#c9d1d9}{)}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#569cd6}{async} \textcolor{#ff7b72}{function} \textcolor{#d2a8ff}{proxy}(\textcolor{#ffa657}{req}, \textcolor{#ffa657}{res}) \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{body}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [}\textcolor{#a5d6ff}{'GET'}\textcolor{#c9d1d9}{, }\textcolor{#a5d6ff}{'HEAD'}\textcolor{#c9d1d9}{].}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(req.method) }\textcolor{#d4d4d4}{?}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{:}\textcolor{#c9d1d9}{ }\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{readBody}\textcolor{#c9d1d9}{(req);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{target}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{URL}\textcolor{#c9d1d9}{(req.url, }\textcolor{#79c0ff}{UPSTREAM}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#8b949e}{// 关键：剥掉浏览器带来的 Origin / Referer，否则上游按跨域拒绝（403）}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{headers}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{ }\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{req.headers \};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ headers.origin;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ headers.referer;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ headers.host;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ headers[}\textcolor{#a5d6ff}{'content-length'}\textcolor{#c9d1d9}{];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ headers[}\textcolor{#a5d6ff}{'transfer-encoding'}\textcolor{#c9d1d9}{];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{headers.host }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ target.host;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{headers[}\textcolor{#a5d6ff}{'accept-encoding'}\textcolor{#c9d1d9}{] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'identity'}\textcolor{#c9d1d9}{; }\textcolor{#8b949e}{// 关键：拿未压缩响应，避免二次解压问题}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (body) headers[}\textcolor{#a5d6ff}{'content-length'}\textcolor{#c9d1d9}{] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{String}\textcolor{#c9d1d9}{(body.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{upstreamRes}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Promise}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{resolve}\textcolor{#c9d1d9}{, }\textcolor{#ffa657}{reject}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{r}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ https.}\textcolor{#d2a8ff}{request}\textcolor{#c9d1d9}{(}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{protocol:}\textcolor{#c9d1d9}{ target.protocol,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{hostname:}\textcolor{#c9d1d9}{ target.hostname,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{port:}\textcolor{#c9d1d9}{ target.port }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{443}\textcolor{#c9d1d9}{,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{path:}\textcolor{#c9d1d9}{ target.pathname }\textcolor{#d4d4d4}{+}\textcolor{#c9d1d9}{ target.search,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#9CDCFE}{method:}\textcolor{#c9d1d9}{ req.method,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{headers,}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{\},}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{resolve}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{r.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'error'}\textcolor{#c9d1d9}{, reject);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (body) r.}\textcolor{#d2a8ff}{write}\textcolor{#c9d1d9}{(body);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{r.}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{out}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{ }\textcolor{#d4d4d4}{...}\textcolor{#c9d1d9}{upstreamRes.headers \};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ out[}\textcolor{#a5d6ff}{'content-length'}\textcolor{#c9d1d9}{];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ out[}\textcolor{#a5d6ff}{'transfer-encoding'}\textcolor{#c9d1d9}{];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{sc}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{rewriteCookies}\textcolor{#c9d1d9}{(upstreamRes.headers[}\textcolor{#a5d6ff}{'set-cookie'}\textcolor{#c9d1d9}{]);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (sc.}\textcolor{#79c0ff}{length}\textcolor{#c9d1d9}{) out[}\textcolor{#a5d6ff}{'set-cookie'}\textcolor{#c9d1d9}{] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ sc;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{out[}\textcolor{#a5d6ff}{'cache-control'}\textcolor{#c9d1d9}{] }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'no-store'}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{chunks}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ [];}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Promise}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{resolve}\textcolor{#c9d1d9}{, }\textcolor{#ffa657}{reject}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{upstreamRes.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'data'}\textcolor{#c9d1d9}{, (}\textcolor{#ffa657}{c}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ chunks.}\textcolor{#d2a8ff}{push}\textcolor{#c9d1d9}{(c));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{upstreamRes.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'end'}\textcolor{#c9d1d9}{, resolve);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{upstreamRes.}\textcolor{#d2a8ff}{on}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'error'}\textcolor{#c9d1d9}{, reject);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ buf }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ Buffer.}\textcolor{#d2a8ff}{concat}\textcolor{#c9d1d9}{(chunks);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#8b949e}{// 上游（nginx）经常无视 accept-encoding: identity 仍然 gzip，这里统一解压}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{enc}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{String}\textcolor{#c9d1d9}{(upstreamRes.headers[}\textcolor{#a5d6ff}{'content-encoding'}\textcolor{#c9d1d9}{] }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{''}\textcolor{#c9d1d9}{).}\textcolor{#d2a8ff}{toLowerCase}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (enc.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'br'}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ enc.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'brotli'}\textcolor{#c9d1d9}{)) buf }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ zlib.}\textcolor{#d2a8ff}{brotliDecompressSync}\textcolor{#c9d1d9}{(buf);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ }\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (enc.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'gzip'}\textcolor{#c9d1d9}{)) buf }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ zlib.}\textcolor{#d2a8ff}{gunzipSync}\textcolor{#c9d1d9}{(buf);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{else}\textcolor{#c9d1d9}{ }\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (enc.}\textcolor{#d2a8ff}{includes}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'deflate'}\textcolor{#c9d1d9}{)) buf }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ zlib.}\textcolor{#d2a8ff}{inflateSync}\textcolor{#c9d1d9}{(buf);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{delete}\textcolor{#c9d1d9}{ out[}\textcolor{#a5d6ff}{'content-encoding'}\textcolor{#c9d1d9}{];}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(upstreamRes.statusCode }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{502}\textcolor{#c9d1d9}{, out);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(buf);}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{server} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{http}.\textcolor{#d2a8ff}{createServer}(\textcolor{#569cd6}{async} (\textcolor{#ffa657}{req}, \textcolor{#ffa657}{res}) \textcolor{#ff7b72}{=>} \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{try}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ \{ }\textcolor{#79c0ff}{pathname}\textcolor{#c9d1d9}{ \} }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{new}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{URL}\textcolor{#c9d1d9}{(req.url, }\textcolor{#a5d6ff}{`http://}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{req}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{headers}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{host}\textcolor{#D4D4D4}{ }\textcolor{#d4d4d4}{||}\textcolor{#D4D4D4}{ }\textcolor{#a5d6ff}{'localhost'}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// /api/* 走接口；/images/* 是默认头图、头像等静态资源，也一起代理保证同源}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (pathname.}\textcolor{#d2a8ff}{startsWith}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'/api/'}\textcolor{#c9d1d9}{) }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ pathname.}\textcolor{#d2a8ff}{startsWith}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{'/images/'}\textcolor{#c9d1d9}{)) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{proxy}\textcolor{#c9d1d9}{(req, res);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (pathname }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'/\_\_info'}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{200}\textcolor{#c9d1d9}{, \{ }\textcolor{#a5d6ff}{'content-type'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'application/json; charset=utf-8'}\textcolor{#c9d1d9}{ \});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{JSON}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{stringify}\textcolor{#c9d1d9}{(\{ }\textcolor{#9CDCFE}{upstream:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{UPSTREAM}\textcolor{#c9d1d9}{, }\textcolor{#9CDCFE}{port:}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{PORT}\textcolor{#c9d1d9}{ \}));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#d2a8ff}{serveStatic}\textcolor{#c9d1d9}{(req, res, pathname);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{catch}\textcolor{#c9d1d9}{ (err) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{writeHead}\textcolor{#c9d1d9}{(}\textcolor{#b5cea8}{502}\textcolor{#c9d1d9}{, \{ }\textcolor{#a5d6ff}{'content-type'}\textcolor{#9CDCFE}{:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'application/json; charset=utf-8'}\textcolor{#c9d1d9}{ \});}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{res.}\textcolor{#d2a8ff}{end}\textcolor{#c9d1d9}{(}\textcolor{#79c0ff}{JSON}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{stringify}\textcolor{#c9d1d9}{(\{ }\textcolor{#9CDCFE}{error:}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{'proxy\_failed'}\textcolor{#c9d1d9}{, }\textcolor{#9CDCFE}{detail:}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{String}\textcolor{#c9d1d9}{(err }\textcolor{#d4d4d4}{\&\&}\textcolor{#c9d1d9}{ err.message) \}));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}});}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{server}.\textcolor{#d2a8ff}{listen}(\textcolor{#79c0ff}{PORT}, \textcolor{#79c0ff}{HOST}, () \textcolor{#ff7b72}{=>} \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{\hspace{1em}pickCat 主页头图上传器`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`\hspace{1em}本地地址 : http://localhost:}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{PORT}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`\hspace{1em}上游 API : }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{UPSTREAM}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{/api/v1`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`\hspace{1em}停止\hspace{2.5em}: Ctrl+C}\textcolor{#d7ba7d}{\textbackslash{}n}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}});}}
\end{array}$}
$$
