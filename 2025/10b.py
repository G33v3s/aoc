#!/usr/bin/env python3
import os, math, re
from pprint import pprint

basename = os.path.basename(__file__).split(".")[0][:-1]
data_in = [f'{basename}x.txt', f'{basename}.txt']
data_in = [f'{basename}.txt']

REGEX0=r"^\[([.#]+)\].*\{([\d,]+)\}$"
REGEX1=r"([\d,]+)"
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

class Battery:
   def __init__ (self,jolts,buttons):
      self.jolts = jolts
      self.pressed = 0
      self.buttons = buttons
      self.bits = [[] for x in self.jolts]
      for butt in self.buttons:
         for b in self.buttons[butt]:
            self.bits[b].append(butt)
      return
   def reorder_bits(self):
      self.bits = [[] for x in self.jolts]
      for butt in self.buttons:
         for b in self.buttons[butt]:
            self.bits[b].append(butt)

   def press_button(self, button, reverse=True):
      dir = -1 if reverse else 1
      #print(button,self.buttons)
      if button not in self.buttons:
         return False
      for i in self.buttons[button]:
         self.jolts[i]+=dir
      self.pressed += 1
      for i,val in enumerate(self.jolts):
         if val == 0:
            for b in self.bits[i]:
               self.buttons.pop(b)
               self.reorder_bits()
      return True

   def calc_presses(self):
      presses = max(self.jolts)
      bit_count = len(self.jolts)
      b = self.jolts.index(presses)
      a=0
      while 1:
         for i in self.bits[b]:
            a |= i
         if a == int('{:b}'.format(0xffffffff)[-bit_count:],2):
            self.presses += presses
            return presses
         print('{:012b}'.format(a)[-bit_count:])
         remaining = []
         for i,char in enumerate('{:012b}'.format(a)[-bit_count:]):
            if char == '0':
               remaining.append(self.jolts[i])
#         print(remaining)
         presses += max(remaining)
         b = self.jolts.index(max(remaining))

   def print_values(self):
      print("Jolts:  ", self.jolts)
      print("Pressed:", self.pressed)
      print("Buttons:")
      for b in self.buttons:
         print ('{: 4} : '.format(b),'{:010b}'.format(b)[-len(self.jolts):])
#      pprint(self.buttons)
      print("Bits:", self.bits)
      return

for data_file in data_in:
   data = readdata(data_file)
   value = 0
   presses = 0
   rev = True
#   for datum in [data[2]]:
   for i, datum in enumerate(data):
      batt = Battery(datum['jolts'],datum['butts'])
      print("")
      presses=batt.calc_presses()
      print('{: 4}'.format(i), '{: 5}'.format(presses), '{: 5}'.format(max(datum['jolts'])), datum['jolts'])
      batt.print_values()
      value += presses
      
   print('Total Presses: ', value)
   
#19418 too low