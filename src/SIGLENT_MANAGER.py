# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 08:30:40 2023

@author: RyanCalderon

NI VISA
http://www.ni.com/download/ni-visa-5.4.1/4626/en/

"""

import pyvisa
import datetime
from pytz import timezone

from SIGLENT_COMM import SIGLENT_COMM

class SIGLENT_MANAGER():
    def __init__(self,):
        
        # PyVisa resource identification
        self.resource_ids = None
        
        # PyVisa object
        self.rm = pyvisa.ResourceManager()
        print (self.rm.list_resources())
        
        '''
        # resource handler, creates array of dicts
        # dict format uses deviceID as KEY
        # {<deviceID> :
        #   "deviceID": value,
        #   "spd" : SIGLENT_COMM() object
        # }
        '''
        self.siglent_devices = {}
        
    def reset_library(self):
        self.siglent_devices = {}
        self.resource_ids = None
        
    def close(self):
        try:
            dd = self.siglent_devies.items()
            for key,value in dd:
                value['spd'].close()
                
            self.rm.visalib._registry.clear()
            self.rm.close()
            
            
        except:
            pass
        
    def filter_connected_instruments(self,resource_manager,search_string='SPD'):
        '''
        Search ResourceManager RESOURCES list for insturment substring Identification
        Resource ID format
        ‘Communication/Board Type (USB, GPIB, etc.)::Resource Information (Vendor ID, Product ID, Serial Number, IP address, etc..)::Resource Type’
        
        Parameters
        ----------
        resource_manager : TYPE : pyvisa Resource Manager
            pyvisa handler
            
        search_string : TYPE : String
            search identifiers to look for in connected resource string list
            
        Returns
        -------
        list
            FOUND instruments with matching search_string in identifier

        '''

        return [s for s in resource_manager.list_resources() if search_string in s]
    
    
    def spd_manager(self,device_id,spd):
        match = (x for x in self.siglent_devices if x['device_id']==device_id)
        if match:
            self.siglent_devies[match] = {}
        
        
    def find_connected_instruments(self):
        '''
        find and return instrument resources in PyVisa matching Siglent SPD criteria

        Returns
        -------
        TYPE
            PyVisa resource identifier containing Siglent strings

        '''
        self.resource_ids = self.filter_connected_instruments(self.rm)
        return self.resource_ids
    
    def initalize_siglent(self,device_id: str):
        '''
        OPEN PyVisa resource. Setup communication protocol

        Parameters
        ----------
        device_id : str
            DESCRIPTION.

        Returns
        -------
        TYPE
            DESCRIPTION.

        '''
        try:
            instr = self.rm.open_resource(device_id)
            instr.query_delay = 0.01
            instr.read_termination = '\n'
            instr.write_termination = '\n'
            spd = SIGLENT_COMM(instr)
            device_id = spd.get_indentification()
            
            self.siglent_devices[device_id] = {'device_id':device_id,'spd':spd}
            
            # return self.siglent_devices[device_id]
        except (pyvisa.VisaIOError):
            return ('VISA VI ERROR: {}'.format(device_id))
    
    def initalize_all_connected_siglent(self):
        '''
        Open PyVisa resources for all connected siglent instruments

        Returns
        -------
        None.

        '''
        err_catch = []
        for ids in self.resource_ids:
            err = self.initalize_siglent(ids)
            if err:
                err_catch.append(err)
        return err_catch
                

            
        
    def measure_power_all(self):
        '''
        Measure power of all Siglent open resources

        Returns
        -------
        val : Array of dicts: dict data structure -->
            ['timestamp'] = string timestamp (isoformat)
            ['ts'] = Epoch timestamp
            ['serialNumber'] = instrument serial number
            ['channel'] = instrument channel
            ['power'] = instrument power
            ['voltage'] = instrument voltage

        '''
        val = []
        dd = self.siglent_devices.items()
        for key,value in dd:
            for channel in [1,2]:
                tmp = {}
                timestamp = datetime.datetime.now(timezone('US/Pacific')).isoformat(sep=' ')
                ts = int(datetime.datetime.now(timezone('US/Pacific')).timestamp()*1000)
                power = value['spd'].spd_measure_power(channel)
                voltage = value['spd'].spd_measure_voltage(channel)
                
                tmp['timestamp'] = timestamp
                tmp['ts'] = ts
                tmp['serialNumber'] = '{}'.format(value['spd'].serialNumber)
                tmp['channel'] = 'CH{}'.format(str(channel))
                tmp['power'] = power
                tmp['voltage'] = voltage
                         
                val.append(tmp)                 
                
        return val
    
    def measure_all(self,channels=[1],parameters=['power']):
        '''
        Measure power of all Siglent open resources

        Returns
        -------
        val : Array of dicts: dict data structure -->
            ['timestamp'] = string timestamp (isoformat)
            ['ts'] = Epoch timestamp
            ['serialNumber'] = instrument serial number
            ['channel'] = instrument channel
            ['power'] = instrument power
            ['voltage'] = instrument voltage
            ['current'] = instrument current

        '''
        val = []
        dd = self.siglent_devices.items()
        for key,value in dd:
            for channel in channels:
                tmp = {}
                timestamp = datetime.datetime.now(timezone('US/Pacific')).isoformat(sep=' ')
                ts = int(datetime.datetime.now(timezone('US/Pacific')).timestamp()*1000)
                tmp['timestamp'] = timestamp
                tmp['ts'] = ts
                tmp['serialNumber'] = '{}'.format(value['spd'].serialNumber)
                tmp['channel'] = 'CH{}'.format(str(channel))
                
                if 'power' in parameters:
                    power = value['spd'].spd_measure_power(channel)
                    tmp['power'] = power
                if 'voltage' in parameters:
                    voltage = value['spd'].spd_measure_voltage(channel)
                    tmp['voltage'] = voltage
                if 'current' in parameters:
                    current = value['spd'].spd_measure_current(channel)
                    tmp['current'] = current
                
                val.append(tmp)                 
                
        return val
            
        
        