#(By AcookieG / AKayoCookie, 2026)
#A collection of my loading bars

assert __name__ != '__main__'

### --- Def ---

def snakeBar(percent, length, text, space, apple, mouth, frequency): #Slow but cute
	bar = ""
	progress = round(percent*length)

	for i in range(progress): bar += text

	if progress%frequency == 0: bar+=mouth.upper()
	else: bar += mouth.lower()

	for i in range(length-progress):
		if (i+progress)%frequency == 0: bar += apple
		else: bar += space

	return f"[{bar}]"

def slideBar(percent, length, text, text2):
	bar = ""
	progress = round(percent*length)

	for i in range(progress): bar += text
	for i in range(length-progress): bar += text2

	return f"[{bar}]"
