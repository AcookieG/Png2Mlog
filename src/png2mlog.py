#(By AcookieG / AKayoCookie, 2026)
#Frames should be named frame1, frame2 ...
#please have widths and heights be divisible by X,Y :3
#Please have X,Y be multiples of 2

from PIL import Image
from timeit import default_timer
from pymsch import Block, Content, Schematic, ProcessorLink
import argparse
import Mlog
import Mcolor
import LoadingBars

assert __name__ == '__main__'

### --- Def ---

def attention(issue, text):
	if issue and not str(input(f'''\033[38;2;255;144;12mWARNING!\033[0m
 | An issue with your parameters has been found: {text}
 | This may lead to an error.
 | Proceed? (Y/n)''')).upper() == "Y": assert False, text #Deltarune funny proceed

def loadFrames(frames, frame):
	for i in range(frames):
		with Image.open(images[i]) as frame[i]:
			frame[i] = frame[i].resize((width,height))
		print(f" {LoadingBars.slideBar(i/frames, 10, "--", "..")} frame {i} / {frames}", end = "\r")
	return frame

def procPlacePaletteMode(X,Y, text):
	#ProcLinks, Proc position
	procLinks = []
	procX, procY = X*blockWidth, divisionsY-Y*2-1
	if Y >= divisionsY//2: procY += -height
	for y in range(blockHeight):
		for x in range(blockWidth):
			procLinks.append(
				ProcessorLink(
					x,
					-y-Y*blockHeight-procY,
					f"sorter{x+y*blockWidth}"
			))
	procLinks.append(ProcessorLink(blockWidth, 0, "processor1"))

	schem.add_block(Block(
		Content.LOGIC_PROCESSOR, procX, procY, Mlog.palette(X, Y, text, procLinks), 0
		))

def procPlaceCanvasMode(X,Y, text, size):
	#ProcLinks, Proc position
	procLinks = []
	trueSize = size
	if size == 0:
		procType = Content.WORLD_PROCESSOR
		trueSize = 1
	elif size == 1:
		procType = Content.MICRO_PROCESSOR
	elif size == 2:
		procType = Content.LOGIC_PROCESSOR
	else:
		procType = Content.HYPER_PROCESSOR

	procX, procY = (X-divisionsX//2)*trueSize, (Y-divisionsY//2)*trueSize
	if X >= divisionsX//2: procX += 3
	procLinks.append(ProcessorLink(-procX,-procY, "display1"))

	if type(text) == tuple:
		R, G, B = text
		codeConf = Mlog.RGB(
			X, Y, divisionsX, divisionsY, blockWidth, blockHeight, R, G, B, procLinks
		)
	else:
		codeConf = Mlog.canvas(
			X, Y, divisionsX, divisionsY, blockWidth, blockHeight, text, procLinks
		)
	if size == 3:
		schem.add_block(Block(Content.LIQUID_SOURCE, procX, procY+2, Content.CRYOFLUID, 0))
	schem.add_block(Block(
		procType, procX, procY, codeConf, 0
		))


### --- Variables ---

#schem
schem = Schematic()
schem.set_tag('description', 'By [pink]A[salmon]K[orange]a[gold]y[yellow]oC[]o[]o[]k[]ie[]')

#Parse
parser = argparse.ArgumentParser(prog = "Png to MLog", description = "Play mp4 videos with Mindustry's processors")

parser.add_argument("--xy", nargs=2, help="Width, Height. int int", dest="xy", default=(64,36), type=str)
parser.add_argument("--XY", nargs=2, help="Length-wise divisions, Cross-wise divisions. int int", dest="XY", default=(32,6), type=str)
parser.add_argument("-f", "--frames", nargs="?", help="Amount of frames. int", dest="frames", default=250, type=int)
parser.add_argument("-j", "--jump", nargs="?", help="Frame jump size. int", dest="jumpedFrames", default=1, type=int)
parser.add_argument("-o", "--output", "--filename", nargs="?", dest="filename", default="!name", type=str)

parser.add_argument("-c", "--channels", nargs="?", help="Split R, G and B color channels in three strings. bool", dest="tag_splitChannels", default=False, type=bool)
parser.add_argument("-p", "--palette", nargs="?", help="Do not apply Mindustry's 22 sorter colors. bool", dest="tag_applyPalette", default=False, type=bool)
parser.add_argument("--bottom", nargs="?", help="Have all the processors sit at the bottom. Ignore height > 20. bool", dest="tag_bottomProcs", default=False, type=bool)
parser.add_argument("--cinema", nargs="?", help="Replace sorters with screens. Caps at 16x16. bool", dest="tag_cinema", default=False, type=bool)

parameters=parser.parse_args()
[width, height] = parameters.xy
[divisionsX, divisionsY] = parameters.XY
width, height, divisionsX, divisionsY = int(width), int(height), int(divisionsX), int(divisionsY)
frames, jumpedFrames = parameters.frames, parameters.jumpedFrames
filename = parameters.filename

#Tags Parse
if parameters.tag_splitChannels != False: tag_splitChannels = True
else: tag_splitChannels = False

if parameters.tag_applyPalette != False: tag_applyPalette = True
else: tag_applyPalette = False

if parameters.tag_bottomProcs != False: tag_bottomProcs = True
else: tag_bottomProcs = False

if parameters.tag_cinema != False: tag_cinema = True
else: tag_cinema = False

#Tags
filenameTags = ""
tags = {
	"screen": False,
	"splitChannels": tag_splitChannels,
	"applyPalette": tag_applyPalette,
	"bottomProcs": tag_bottomProcs,
	"cinema": tag_cinema,
	"basic": True,
	}

for elem in tags:
	if tags[elem]:
		filenameTags += f"--{elem}"
		attention(not tags["basic"], "Multiple tags")
		tags["basic"] = False

#Pixels
allPixelsPercent = []
pixelsR = pixelsG = pixelsB = allPixel = pixelBlock = ""
allPixelsR = pixelsR; allPixelsG = pixelsG; allPixelsB = pixelsB;

#Channels
blockWidth, blockHeight = int(width/divisionsX), int(height/divisionsY)

#Pixels and Frames
if jumpedFrames <= 1: jumpedFrames=1
frames = frames//jumpedFrames
totalPixels = width*height*frames
amountOfPixelsPerBlock = blockWidth*blockHeight*frames
amountOfprocessedPixels = 0

#Warnings
attention(height%2 == 1, "Odd height")
attention(divisionsY%2 == 1, "Odd divisionsY")
attention(divisionsX%2 == 1, "Odd divisionsX")

attention(width/divisionsX%1 != 0, f"Block width of {width/divisionsX} tiles")
attention(height/divisionsY%1 != 0, f"Block width of {height/divisionsY} tiles")

attention(divisionsX == width, "Width / Xdivisions = 1")
attention(tag_bottomProcs and height > 18, "Bottom and height > 18")
attention(amountOfPixelsPerBlock > 16000, "Memory cap exceeded (16Kib Uncompressed)")

#Images
images = ["frame"+str(i*jumpedFrames+1)+".png" for i in range(0, frames)]
frame = [None for i in range(0, frames)]

#Procs
procsPlaced = 0

#Filename
schem.set_tag('name', "!"+filename)
print(f" |\n | selected parameters: {filename}: {width}x{height}, {divisionsX}x{divisionsY}, @{frames},{filenameTags.replace("--", " --")}")
print(" | Results will be saved in the same directory as frames. (Usually \033[38;2;144;164;255m~/home\033[0m or the \033[38;2;144;164;255mpng2mlog.py\033[0m directory)\n")
filename += f"-{amountOfPixelsPerBlock}pxpb-{divisionsY*divisionsX}blocks{filenameTags}"


### --- Main ---

t1 = default_timer()
print("Loading...")
frame=loadFrames(frames, frame)
t2=default_timer()
print(f"Loaded {frames}/{frames}, {round(t2-t1, 2)}s                                               \n")

#applyPalette extras
if tags["applyPalette"]:
	for x in range(width):
		for y in range(height):
			schem.add_block(Block(Content.SORTER, x, -y, None, 0)) #sorters
	for i in range(divisionsY):
		schem.add_block(Block(Content.ROUTER, width, i+1, None, 0))
		schem.add_block(Block(Content.ROUTER, width, -i-height, None, 0)) #routers

#cinema extras
if tags["cinema"]:
	for x in range(width//2):
		for y in range(height//2):
			schem.add_block(Block(Content.TILED_LOGIC_DISPLAY, x, -y, None, 0)) #sorters
	for i in range(divisionsY):
		schem.add_block(Block(Content.ROUTER, width, i+1, None, 0))
		schem.add_block(Block(Content.ROUTER, width, -i-height, None, 0)) #routers

#Canvas extras
if tags["splitChannels"] or tags["basic"]:
	schem.add_block(Block(Content.LOGIC_DISPLAY, 1, 1, None, 0))
	schem.add_block(Block(Content.ROUTER, 0, -1, None, 0))
	schem.add_block(Block(Content.ROUTER, 1, -1, None, 0))
	schem.add_block(Block(Content.ROUTER, 2, -1, None, 0))
	schem.add_block(Block(Content.OVERDRIVE_DOME, 1, -3, None, 0))
	schem.add_block(Block(Content.POWER_SOURCE, 0, -5, None, 0))
	schem.add_block(Block(Content.ITEM_SOURCE, 1, -5, Content.SILICON, 0))
	schem.add_block(Block(Content.ITEM_SOURCE, 2, -5, Content.PHASE_FABRIC, 0))

#Loop
#Render X -> Y -> i -> y -> x -> pixel
for X in range(divisionsX):
	for Y in range(divisionsY):
		for i in range(frames):
			currentFrame = frame[i]
			for y in range(blockHeight):
				for x in range(blockWidth):
					pixel=currentFrame.getpixel((x+X*blockWidth,y+Y*blockHeight)) #returns (r, g, b, a), values are 0 to 255.

					if tags["applyPalette"]: pixelBlock += Mcolor.matchToPal(pixel)
					if tags["splitChannels"]:
						pixelsR += Mcolor.convertToASCII(pixel[0])
						pixelsG += Mcolor.convertToASCII(pixel[1])
						pixelsB += Mcolor.convertToASCII(pixel[2])
					if tags["basic"]:
						pixelBlock += Mcolor.tupleToASCIIstring(pixel)

		amountOfprocessedPixels += amountOfPixelsPerBlock
		t2 = default_timer()
		print(f" {LoadingBars.slideBar(amountOfprocessedPixels/totalPixels, 30, "|", ".")}  {amountOfprocessedPixels} / {totalPixels} - {round(t2-t1, 2)}s", end="\r")

		#Add and reset at block
		allPixel += pixelBlock+"\n\n"

		#MLog Palette + Schematic
		if tags["applyPalette"]: procPlacePaletteMode(X, Y, pixelBlock)

		#Mlog
		if tags["basic"]: procPlaceCanvasMode(X, Y, pixelBlock, 2)

		#Mlog RGB
		if tags["splitChannels"]:
			procPlaceCanvasMode(X, Y, (pixelsR, pixelsG, pixelsB), 2)
			procsPlaced += 1
			allPixelsR += pixelsR; allPixelsG += pixelsG; allPixelsB += pixelsB;
			pixelsR = pixelsG = pixelsB = ""

		pixelBlock = ""

if tags["splitChannels"]: allPixel = allPixelsR+"\n\n"+allPixelsG+"\n\n"+allPixelsB

print(f"All done! - {round(t2-t1, 2)}s OwO                                               ")

#Load msch file
with open(filename+".msch", "wb") as m:
	m.write(schem._write())
	print(f"Schematic saved under",f"\033[38;2;144;164;255m{filename}.msch\033[0m")

#Load txt file
with open(filename+".txt", "w") as f:
	f.write(allPixel)
	print(f"Colors saved under",f"\033[38;2;144;164;255m{filename}.txt\033[0m")
