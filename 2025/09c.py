#!/usr/bin/env python3
import os, math
from pprint import pprint
from matplotlib.path import Path

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}top.txt', f'{basename}bot.txt']
#data_in = [f'{basename}x.txt']


def readdata (file_in):
   in_file = open(file_in,'r')
   data = []
   for line in in_file.readlines():
      data.append([int(x) for x in line.strip().split(",")])
   return data

def isRectangleInsidePolygon(rect,polygon):
   minx = min(rect[0][0],rect[1][0])+0.1
   maxx = max(rect[0][0],rect[1][0])-0.1
   miny = min(rect[0][1],rect[1][1])+0.1
   maxy = max(rect[0][1],rect[1][1])-0.1
   #print('here')
   rectangle = Path([[minx,miny],[minx,maxy],[maxx,maxy],[maxx,miny]])
   #print (rectangle)
   result = polygon.contains_path(rectangle)
   return result
#   if False in result:
#      return False
#   return True

for data_file in data_in:
   data = readdata(data_file)
   max_rect = 0
   polygon = Path(data)
#   i = [94634,50269]
#   i = [94634,48484]
#   i = [3,5]
#   print(polygon.contains_point(i))
#   exit()
   for i in data:
      for j in data:
         if i != j and i[0] != j[0] and i[1] != j[1]:
            rectangle = [i,j]
            #print(rectangle)
            if isRectangleInsidePolygon(rectangle,polygon) == True:
               rect=(abs(i[0]-j[0])+1)*(abs(i[1]-j[1])+1)
               if rect > max_rect:
                  #print (rectangle,rect)
                  max_rect = rect
   print (max_rect)

#498543195 to low

#388257887
#1284294231
#1549981125
#1740694766
#2043501690
#2158617240
#2319059160 to high
#3022039425
#4605625856
#4690139840
#4744899849 unrestricted
#2855684700
#3022039425
