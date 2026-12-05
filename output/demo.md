$$
\colorbox{#121314}{$\begin{array}{l}
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{// line comment}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#C586C0}{import} \textcolor{#c9d1d9}{React}, \textcolor{#c9d1d9}{\{ useState \}} \textcolor{#C586C0}{from} \textcolor{#a5d6ff}{"react"};}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#8b949e}{/**}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* A greeter.}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{* }\textcolor{#ff7b72}{@param}\textcolor{#8b949e}{ }\textcolor{#4EC9B0}{\{string\}}\textcolor{#8b949e}{ }\textcolor{#c9d1d9}{name}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{0.5em}\textcolor{#8b949e}{*/}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#C586C0}{export}\textcolor{#ffa657}{ }\textcolor{#C586C0}{default}\textcolor{#ffa657}{ }\textcolor{#ff7b72}{class}\textcolor{#ffa657}{ }\textcolor{#4EC9B0}{Greeter}\textcolor{#ffa657}{ }\textcolor{#569cd6}{extends}\textcolor{#ffa657}{ }\textcolor{#4EC9B0}{React}\textcolor{#ffa657}{.}\textcolor{#4EC9B0}{Component}\textcolor{#ffa657}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#ff7b72}{constructor}\textcolor{#ffa657}{(props) }\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#79c0ff}{super}\textcolor{#c9d1d9}{(props);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.state }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ \{ }\textcolor{#9CDCFE}{count:}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{, }\textcolor{#9CDCFE}{items:}\textcolor{#c9d1d9}{ [}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{, }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{, }\textcolor{#b5cea8}{3}\textcolor{#c9d1d9}{], }\textcolor{#9CDCFE}{ok:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{true}\textcolor{#c9d1d9}{, }\textcolor{#9CDCFE}{nil:}\textcolor{#c9d1d9}{ }\textcolor{#569cd6}{null}\textcolor{#c9d1d9}{ \};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{re}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#a5d6ff}{ /ab}\textcolor{#d7ba7d}{+}\textcolor{#a5d6ff}{c/}\textcolor{#ff7b72}{gi}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{tpl}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{`hello }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{props}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{name}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{ }\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{count}\textcolor{#D4D4D4}{ }\textcolor{#d4d4d4}{+}\textcolor{#D4D4D4}{ }\textcolor{#b5cea8}{1}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#569cd6}{async}\textcolor{#ffa657}{ }\textcolor{#d2a8ff}{load}\textcolor{#ffa657}{() }\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{res}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{fetch}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`/api/}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{this}\textcolor{#D4D4D4}{.}\textcolor{#79c0ff}{id}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{?x=1`}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ res?.}\textcolor{#d2a8ff}{json}\textcolor{#c9d1d9}{() }\textcolor{#d4d4d4}{??}\textcolor{#c9d1d9}{ \{\};}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#d2a8ff}{render}\textcolor{#ffa657}{() }\textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ \{ }\textcolor{#79c0ff}{count}\textcolor{#c9d1d9}{ \} }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.state;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#ff7b72}{const}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{fn}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ (}\textcolor{#ffa657}{x}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ x }\textcolor{#d4d4d4}{*}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{return}\textcolor{#c9d1d9}{ (}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#808080}{<}\textcolor{#7ee787}{div}\textcolor{#c9d1d9}{ }\textcolor{#9cdcfe}{className}\textcolor{#d4d4d4}{=}\textcolor{#a5d6ff}{"greeter"}\textcolor{#c9d1d9}{ }\textcolor{#9cdcfe}{onClick}\textcolor{#d4d4d4}{=}\textcolor{#ff7b72}{\{}\textcolor{#c9d1d9}{() }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ }\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{setState}\textcolor{#c9d1d9}{(\{ }\textcolor{#9CDCFE}{count:}\textcolor{#c9d1d9}{ count }\textcolor{#d4d4d4}{+}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{ \})}\textcolor{#ff7b72}{\}}\textcolor{#808080}{>}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{4em}\textcolor{#c9d1d9}{Hello }\textcolor{#ff7b72}{\{}\textcolor{#79c0ff}{this}\textcolor{#c9d1d9}{.props.name }\textcolor{#d4d4d4}{||}\textcolor{#c9d1d9}{ }\textcolor{#a5d6ff}{"world"}\textcolor{#ff7b72}{\}}\textcolor{#c9d1d9}{: }\textcolor{#ff7b72}{\{}\textcolor{#d2a8ff}{fn}\textcolor{#c9d1d9}{(count)}\textcolor{#ff7b72}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{3em}\textcolor{#808080}{</}\textcolor{#7ee787}{div}\textcolor{#808080}{>}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ffa657}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#d2a8ff}{arrow} \textcolor{#d4d4d4}{=} \textcolor{#569cd6}{async} (\textcolor{#ffa657}{a}, \textcolor{#ffa657}{b} \textcolor{#d4d4d4}{=} \textcolor{#b5cea8}{2}) \textcolor{#ff7b72}{=>} \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{for}\textcolor{#c9d1d9}{ (}\textcolor{#ff7b72}{let}\textcolor{#c9d1d9}{ i }\textcolor{#d4d4d4}{=}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{; i }\textcolor{#d4d4d4}{<}\textcolor{#c9d1d9}{ a; i}\textcolor{#d4d4d4}{++}\textcolor{#c9d1d9}{) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{if}\textcolor{#c9d1d9}{ (i }\textcolor{#d4d4d4}{\%}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{ }\textcolor{#d4d4d4}{===}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{0}\textcolor{#c9d1d9}{) }\textcolor{#C586C0}{continue}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{log}\textcolor{#c9d1d9}{(}\textcolor{#a5d6ff}{`i=}\textcolor{#569cd6}{\$\{}\textcolor{#79c0ff}{i}\textcolor{#569cd6}{\}}\textcolor{#a5d6ff}{`}\textcolor{#c9d1d9}{, b);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{try}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#C586C0}{await}\textcolor{#c9d1d9}{ }\textcolor{#4EC9B0}{Promise}\textcolor{#c9d1d9}{.}\textcolor{#d2a8ff}{all}\textcolor{#c9d1d9}{([}\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{, }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{].}\textcolor{#d2a8ff}{map}\textcolor{#c9d1d9}{((}\textcolor{#ffa657}{n}\textcolor{#c9d1d9}{) }\textcolor{#ff7b72}{=>}\textcolor{#c9d1d9}{ n }\textcolor{#d4d4d4}{*}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{2}\textcolor{#c9d1d9}{));}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{catch}\textcolor{#c9d1d9}{ (err) \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#c9d1d9}{console.}\textcolor{#d2a8ff}{error}\textcolor{#c9d1d9}{(err);}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\} }\textcolor{#C586C0}{finally}\textcolor{#c9d1d9}{ \{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{2em}\textcolor{#8b949e}{// done}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}};}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{function*} \textcolor{#d2a8ff}{gen}() \textcolor{#c9d1d9}{\{}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{yield}\textcolor{#c9d1d9}{ }\textcolor{#b5cea8}{1}\textcolor{#c9d1d9}{;}}} \\
\texttt{\textcolor{#BBBEBF}{\hspace{1em}\textcolor{#C586C0}{yield}\textcolor{#ff7b72}{*}\textcolor{#c9d1d9}{ }\textcolor{#d2a8ff}{other}\textcolor{#c9d1d9}{();}}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{\}}}} \\
\texttt{\textcolor{#BBBEBF}{\ }} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \{ \textcolor{#79c0ff}{a}, \textcolor{#ffa657}{b}: \textcolor{#79c0ff}{alias}, \textcolor{#d4d4d4}{...}\textcolor{#79c0ff}{rest} \} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{obj};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} [\textcolor{#79c0ff}{first}, \textcolor{#d4d4d4}{...}\textcolor{#79c0ff}{others}] \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{arr};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{opt} \textcolor{#d4d4d4}{=} \textcolor{#c9d1d9}{obj}?.\textcolor{#c9d1d9}{a}?.[\textcolor{#b5cea8}{0}] \textcolor{#d4d4d4}{??} \textcolor{#c9d1d9}{defaultValue};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{regex} \textcolor{#d4d4d4}{=}\textcolor{#a5d6ff}{ /}\textcolor{#CE9178}{[}\textcolor{#79c0ff}{a-z}\textcolor{#CE9178}{]}\textcolor{#d7ba7d}{+}\textcolor{#a5d6ff}{/}\textcolor{#ff7b72}{g};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{const} \textcolor{#79c0ff}{flag} \textcolor{#d4d4d4}{=} \textcolor{#d4d4d4}{!}\textcolor{#c9d1d9}{opt} \textcolor{#d4d4d4}{\&\&} \textcolor{#569cd6}{true} \textcolor{#d4d4d4}{||} \textcolor{#569cd6}{false};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#ff7b72}{let} \textcolor{#c9d1d9}{total} \textcolor{#d4d4d4}{=} \textcolor{#b5cea8}{0x1F} \textcolor{#d4d4d4}{+} \textcolor{#b5cea8}{1e3} \textcolor{#d4d4d4}{+} \textcolor{#b5cea8}{.5};}} \\
\texttt{\textcolor{#BBBEBF}{\textcolor{#c9d1d9}{total} \textcolor{#d4d4d4}{+=} \textcolor{#c9d1d9}{users}.\textcolor{#d2a8ff}{filter}((\textcolor{#ffa657}{u}) \textcolor{#ff7b72}{=>} \textcolor{#c9d1d9}{u}.\textcolor{#c9d1d9}{active}).\textcolor{#79c0ff}{length};}}
\end{array}$}
$$
