from svgwrite.shapes import Rect, Circle


def drawSquare(dwg, left, top, sideLength, color, strokeColor):
    dwg.add(Rect(insert=(left, top), size=(sideLength, sideLength),
                 fill=color, stroke=strokeColor))


def drawCircle(dwg, centerX, centerY, radius, color, stroke):
    dwg.add(Circle(center=(centerX, centerY), r=radius,
                   fill=color, stroke=stroke))


def saveSvg(dwg, filename):
    dwg.saveas(filename, pretty=True, indent=2)
