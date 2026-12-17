#(By AcookieG / AKayoCookie, 2026)
#All of the 'tuple -> str' methods needed

assert __name__ != '__main__'

### --- Def ---

def tupleToASCIIstring(pixel): return convertToASCII(pixel[0])+convertToASCII(pixel[1])+convertToASCII(pixel[2])

def tupleToASCIIlist(pixel): return [convertToASCII(pixel[0]), convertToASCII(pixel[1]), convertToASCII(pixel[2])]

def convertToASCII(color):
	colorUnicode = round(color*colorRange+colorOffset)
	if colorUnicode == 34 or colorUnicode == 39 or colorUnicode == 92: colorUnicode += 1
	return chr(colorUnicode)

def matchToPal(pixel):
	shortest = 197000
	pickedColor = count = 0
	r = pixel[0]; g = pixel[1]; b = pixel[2];

	for (rPal, gPal, bPal) in intPal:
		distance = (r-rPal)**2+(g-gPal)**2+(b-bPal)**2
		if distance < shortest:
			shortest = distance
			pickedColor = chr(count+60)
		count += 1

	return pickedColor

colorRange = (126-32)/256; colorOffset = 32
strPal = ["d99d73","8c7fa9","ebeef5","b2c6d2","f7cba4","272727","8da1e3","f9a3c7","777777","53565c","cbd97f","f4ba6e","f3e979","7457ce","ff795e","ffaa5f","3a8f64","768a9a","e4ffd6","89769a"] #,"5e988d","df824d"
intPal = [(int(elem[0:2], 16), int(elem[2:4], 16), int(elem[4:6], 16)) for elem in strPal]
