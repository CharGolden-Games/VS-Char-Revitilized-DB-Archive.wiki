`trace(V, Type)` This allows you to take advantage of the new [Custom Traces!](https://github.com/gameygu-0213/VS-Char-Revitilized-Dev-Branch/blob/master/source/backend/TracePassThrough.hx) which let you add little tags to your traces AND show up in the debugger (if you specify warning, error, or fatal, This is entirely useless if you do not use a version with the Core Debugger enabled (e.g. a release build.)). Works pretty much exactly like the default haxe trace.

but in case you don't know,

V = Any value you wanna track/Any text you would like print out. e.g. `'lmao'` or `"lmao"`

Type = The type of trace it is e.g. `info`, `warn/warning`, `err/error`, `fatal`

TODO: ADD LINE NUMBER OF WHEN TRACE IS CALLED.