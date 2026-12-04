#!/usr/bin/env python3
import os, math
from pprint import pprint

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}top.txt', f'{basename}bot.txt']


def readdata (file_in):
   in_file = open(file_in,'r')
   data = []
   for line in in_file.readlines():
      data.append([int(x) for x in line.strip().split(",")])
   return data

def isPointInsidePolygon(point, polygon):
    x, y = point
    inside = False  # Assume point is outside initially
    n = len(polygon)
    
    for i in range(n):
        # Get current and next vertex (wrap around for the last vertex)
        j = (i + 1) % n
        [xi, yi] = polygon[i]
        [xj, yj] = polygon[j]
        
        # Check if the point lies exactly on the edge (optional but important)
        if isPointOnLine(point, [polygon[i], polygon[j]]):
            return True  # Or False, depending on your definition of "inside"
        
        # Check if the edge crosses the horizontal ray (y = point.y)
        # First, ensure the edge straddles the ray's y-coordinate
        if (yi > y) != (yj > y):
            # Compute x-intersection of the edge with the ray
            x_intersect = ( (y - yi) * (xj - xi) ) / (yj - yi) + xi
            # If the intersection is to the right of the point, flip "inside"
            if x < x_intersect:
                inside = not inside
    return inside

def isPointOnLine(point,line):
   if point[0] == line[0][0] == line[1][0]:
      if min(line[0][1],line[1][1]) <= point[1] <= max(line[0][1],line[1][1]):
         return True
   if point[1] == line[0][1] == line[1][1]:
      if min(line[0][0],line[1][0]) <= point[1] <= max(line[0][0],line[1][0]):
         return True
   return False
   
def isRectangleInsidePolygon(rect, polygon):
      n = len(polygon)
      minx = min(rect[0][0],rect[1][0])
      maxx = max(rect[0][0],rect[1][0])
      miny = min(rect[0][1],rect[1][1])
      maxy = max(rect[0][1],rect[1][1])
      for i in range(n):
         j = (i + 1) % n
         if polygon[i][0] == polygon[j][0]:
            if doSegmentsIntersect(polygon[i], polygon[j], [minx,miny],[minx,maxy]):
               return False
         if polygon[i][1] == polygon[j][1]:
            if doSegmentsIntersect(polygon[i], polygon[j], [minx,maxy],[maxx,maxy]):
               return False
      return True

def doSegmentsIntersect(A, B, C, D):
   if A != B != C != D:
      for i in [0,1]:
         j = (i+1)%2
         if A[i] == B[i] and C[j] == D[j]:
            if min(C[i],D[i]) < A[i] < max(C[i],D[i]) and min(C[j],D[j]) < A[j] < max(C[j],D[j]):
               #print(A,B,C,D, i)
               return True
   return False
 
for data_file in data_in:
   data = readdata(data_file)
   max_rect = 0
   test_rect = [[7, 1], [9, 5]]
   #print(test_rect, isRectangleInsidePolygon(test_rect,data))
   #exit()
#   lens = {}
#   for i, dat in enumerate(data):
#      j = (i+1)%len(data)
#      lens[abs(dat[0]-data[j][0])] = [data[i],data[j]]
#   pprint (lens)
   for i in data:
      for j in data:
         if i != j:
            rectangle = [i,j]
            if isRectangleInsidePolygon(rectangle,data) == True:
               rect=(abs(i[0]-j[0])+1)*(abs(i[1]-j[1])+1)
               if rect > max_rect:
                  print (rectangle,rect)
                  max_rect = rect
   print (max_rect)

#498543195 to low
#2043501690
#2319059160 to high
#3022039425
#4690139840
#4744899849 unrestricted
#2855684700
#3022039425