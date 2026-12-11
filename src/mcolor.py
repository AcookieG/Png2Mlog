#(By AcookieG / AKayoCookie, 2026)
#All of the tuple -> str methods needed

assert __name__ != '__main__'

### --- Def ---

def pixelToASCII(pixel):
	return convertToASCII(pixel[0]), convertToASCII(pixel[1]), convertToASCII(pixel[2])

def convertToASCII(color):
	colorUnicode=round(color*colorRange+colorOffset)
	if colorUnicode==34 or colorUnicode==39 or colorUnicode==92: colorUnicode+=1
	return chr(colorUnicode)

def matchToPal(pixel,pal):
	shortest=2**40
	pickedColor=0
	count=0
	r=pixel[0]; g=pixel[1]; b=pixel[2];
	for elem in pal:
		rPal=int(elem[0:2], 16); gPal=int(elem[2:4], 16); bPal=int(elem[4:6], 16);
		distance=(r-rPal)**2+(g-gPal)**2+(b-bPal)**2
		if distance<shortest:
			shortest=distance
			pickedColor=chr(count+60)
		count+=1
	return pickedColor
