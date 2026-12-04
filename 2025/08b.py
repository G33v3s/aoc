#!/usr/bin/env python3
import os, math
from pprint import pprint

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}.txt']

test_count = 3
conn_count = 10
conn_count = 1000

def readdata (file_in):
   in_file = open(file_in,'r')
   data = {}
   for i, line in enumerate(in_file.readlines()):
      point = [int(x) for x in line.strip().split(",")]
      data[i] = point
   return data

def distance (point0, point1):
   temp = 0
   if point0 == point1:
      return 1000000.0
   for i in range(len(point0)):
      temp += (point0[i]-point1[i])**2
   return math.sqrt(temp)

#print(readdata(data_in[0]))
for data_file in data_in:
   data = readdata(data_file)
   distances = {}
   closest = {}
   dist_array = []
   for i in data:
      distances[i]={}
      for j in data:
         dist=distance(data[i],data[j])
         if i != j:
            closest[dist] = [min([i,j]),max([i,j])]
            dist_array.append(dist)
   points = set([])
   count=0
   last = []
   for i in sorted(dist_array):
      points.add(closest[i][0])
      points.add(closest[i][1])
      if len(points) == len(data):
         print(count, i, closest[i], last)
         print(data[closest[i][0]][0]*data[last[0]][0])
         exit()
      last = closest[i]
      count+=1

   graph = []
   #pprint(points)
   while len(points)>0:
       first, *rest = points
       first = set(first)

       lf = -1
       while len(first)>lf:
           lf = len(first)

           rest2 = []
           for r in rest:
               if len(first.intersection(set(r)))>0:
                   first |= set(r)
               else:
                   rest2.append(r)     
           rest = rest2

       graph.append(first)
       points = rest

   #pprint(graph)
   lengths = []
   for i in graph:
      lengths.append(len(i))
   #sorted(lengths)
   result = 1
   for i in sorted(lengths)[-1*test_count:]:
      print(i)
      result *= i
      
   print (result)
   
   
   #pprint(connections)
      

'''
         found = False
         for i,net in enumerate(networks):
            if a in net or b in net:
               temp = set([a,b])
               networks[i] = net.union(temp)
               print(a,b, net)
               found = True
         if found != True:
            networks.append(set([a,b]))
'''
   
