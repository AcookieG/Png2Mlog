#(By AcookieG / AKayoCookie, 2026)
#A collection of my loading bars

assert __name__ != '__main__'

### --- Def ---

def snakeBar(percent, length): #Slow but cute
	bar=""
	progress=round(percent*length)
	for i in range(progress): bar += "~"
	if progress%4 == 0: bar+="C"
	else: bar += "c"
	for i in range(length-progress):
		if (i+progress)%4 == 0: bar += "¤"
		else: bar += " "
	return f"[{bar}]"

def slideBar(percent, length, text, text2):
	bar = ""
	progress=round(percent*length)
	for i in range(progress): bar += text
	for i in range(length-progress): bar += text2
	return f"[{bar}]"
