# -*- coding: utf-8 -*-
"""
Created on Thu Feb 25 09:31:57 2021

@author: RyanCalderon
"""


import json
import csv

def to_csv(data,filepath='data_file.csv'):      
      
    with open(filepath, 'a') as file:
        w = csv.DictWriter(file, data.keys(),lineterminator='\n')

        if file.tell() == 0:
            w.writeheader()

        w.writerow(data)
        
def write_bytes(data,filepath='data_file.bin'):
    
#    with open(filepath, 'a') as file:
#        w = csv.DictWriter(file,['microphone'],lineterminator='\n')
#
#

#    # Open file in binary write mode 
    binary_file = open(filepath, "ab") 
      
    # Write bytes to file 
    binary_file.write(bytearray(data)) 
      
    # Close file 
    binary_file.close()