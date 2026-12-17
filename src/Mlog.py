#(By AcookieG / AKayoCookie, 2026)
#Convert mlog code to proc config using SkyeTheFoxyFox's method

from pymsch import ProcessorConfig

assert __name__ != '__main__'

### --- Def ---

rate = 40

def palette( X, Y, text, procLinks):
	return ProcessorConfig(f'''print "LINE {Y} COLUMN {X}"; setrate {rate}; set n 0; set li 0; set VAR "{text}"; sensor blockSize VAR @size; op sub array @links 1; read pixel VAR n; getlink link li; op add li li 1; op add n n 1; op sub pixel pixel 60; lookup item pixel pixel; control config link pixel 0 0 0; jump 7 lessThan li array; write STOP processor1 "STOP"; jump 19 equal STOP 1; set li 0; jump 7 lessThan n blockSize; write STOP processor1 "STOP"''', procLinks)

def canvas(X, Y, XDivisions, YDivisions, blockWidth, blockHeight, text, procLinks):
	return ProcessorConfig(f'''print "LINE {YDivisions-Y} COLUMN {X}"; set n 0; setrate {rate}; set VAR "{text}"; sensor blockSize VAR @size; set xmin {X*blockWidth}; set ymin {(YDivisions-Y)*blockHeight}; op add xmax xmin {blockWidth}; op add ymax ymin {blockHeight}; set x xmin; set y ymax; read R VAR n; op add n n 1; read G VAR n; op add n n 1; read B VAR n; op add n n 1; op add R R -32; op add G G -32; op add B B -32; op mul R R 2.7234; op mul G G 2.7234; op mul B B 2.7234; draw color R G B 255 0 0; draw rect x y -1 1 0 0; op add x x 1; jump 11 lessThan x xmax; set x xmin; op sub y y 1; select y equal y ymin ymax y; drawflush display1; jump 11 lessThan n blockSize''', procLinks)

def RGB(X, Y, XDivisions, YDivisions, blockWidth, blockHeight, R, G, B, procLinks):
	return ProcessorConfig(f'''print "LINE {YDivisions-Y} COLUMN {X}"; setrate {rate}; set n 0; set Rp "{R}"; set Gp "{G}"; set Bp "{B}"; sensor blockSize Rp @size; set xmin {X*blockWidth}; set ymin {(YDivisions-Y)*blockHeight}; op add xmax xmin {blockWidth}; op add ymax ymin {blockHeight}; set x xmin; set y ymax; read R Rp n; read G Gp n; read B Bp n; op add n n 1; op add R R -32; op add G G -32; op add B B -32; op mul R R 2.7234; op mul G G 2.7234; op mul B B 2.7234; draw color R G B 255 0 0; draw rect x y -1 1 0 0; op add x x 1; jump 13 lessThan x xmax; set x xmin; op sub y y 1; select y equal y ymin ymax y; drawflush display1; jump 13 lessThan n blockSize''', procLinks)
