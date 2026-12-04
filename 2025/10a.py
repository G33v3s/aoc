#!/usr/bin/env python3
import os, math, re
from pprint import pprint

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}.txt']

REGEX0=r"^\[([.#]+)\].*\{([\d,]+)\}$"
REGEX1="([\d,]+)"
debug = False
def readdata (file_in):
   in_file = open(file_in,'r')
   data = []
   for line in in_file.readlines():
      datum = re.findall(REGEX0,line.strip())[0]
      leds  = [1 if x == '#' else 0 for x in datum[0]]
      bits  = len(leds)
      led_req = sum([(x*2**(bits-i-1)) for i,x in enumerate(leds)])%(2**bits)
      jolts = [int(x) for x in datum[1].split(",")]
      temp = [x.split(",") for x in re.findall(REGEX1,line.strip())[:-1]]
      butts = {}
      for i in temp:
         butt = sum([2**(len(leds)-int(x)-1) for x in i])
         raw = [int(x) for x in i]
         butts[butt]=raw
      data.append({'leds': {'val': led_req, 'bitwise': leds}, 'jolts': jolts, 'butts': butts})
   return data

def button_mash(value,buttons):
   for i in buttons:
      if i == value:
        if debug: print ("{:010b}\n===========\n{:010b}\n------------\n".format(i,value) )
        return 1
   for i in buttons:
      for j in buttons:
         if i^j == value:
            if debug: print ("{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,value) )
            return 2
   for i in buttons:
      for j in buttons:
         for k in buttons:
            if i^j^k == value:
               if debug: print ("{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,value) )
               return 3
   for i in buttons:
      for j in buttons:
         for k in buttons:
            for l in buttons:
               if i^j^k^l == value:
                  if debug: print ("{:010b}\n{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,l,value) )
                  return 4
   for i in buttons:
      for j in buttons:
         for k in buttons:
            for l in buttons:
               for m in buttons:
                  if i^j^k^l^m == value:
                     if debug: print ("{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,l,m,value) )
                     return 5
   for i in buttons:
      for j in buttons:
         for k in buttons:
            for l in buttons:
               for m in buttons:
                  for n in buttons:
                     if i^j^k^l^m^n == value:
                        if debug: print ("{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,l,m,n,value) )
                        return 6
   for i in buttons:
      for j in buttons:
         for k in buttons:
            for l in buttons:
               for m in buttons:
                  for n in buttons:
                     for o in buttons:
                        if i^j^k^l^m^n^o == value:
                           if debug: print ("{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,l,m,n,o,value) )
                           return 7
   for i in buttons:
      for j in buttons:
         for k in buttons:
            for l in buttons:
               for m in buttons:
                  for n in buttons:
                     for o in buttons:
                        for p in buttons:
                           if i^j^k^l^m^n^o^p == value:
                              if debug: print ("{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n{:010b}\n===========\n{:010b}\n------------\n".format(i,j,k,l,m,n,o,p,value) )
                              return 8
   print("oooh kak")
   return 99
   
for data_file in data_in:
   data = readdata(data_file)
   value = 0
#   for datum in [data[0]]:
   for datum in data:
      #pprint(datum)
      led_state = 0
      #print(led_state, butts)
      presses = button_mash(datum['leds']['val'], datum['butts'])
      if presses > 4:
         pass
         #print("presses", presses)
         #continue
      value += presses
   print('Total Presses: ', value)