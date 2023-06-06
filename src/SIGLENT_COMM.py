# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 08:09:35 2023

@author: RyanCalderon
"""

class SIGLENT_COMM():
    def __init__(self,instrument_resource):
        '''
        Parameters
        ----------
        instrument_resource : PyVisa Resource Manager
            DESCRIPTION.

        Returns
        -------
        None.

        '''
        self.instr = instrument_resource
        self.id = None
        self.vendorID = None
        self.productID = None
        self.serialNumber = None
        self.firmware = None
        self.version = None

    def spd_set_voltage(self,channel: int, value):
        '''
        Set output voltage 

        Parameters
        ----------
        channel : int
            Specfic channel to control..
        value : TYPE
            value to set.

        Returns
        -------
        None.

        '''
        self.instr.write('CH' + str(channel) + ':' + 'VOLTage ' + str(value))
        
    def spd_set_current(self,channel: int, value):
        '''
        Set current limit for specific channel

        Parameters
        ----------
        channel : int
            Specfic channel to control.
        value : TYPE
            value to set..

        Returns
        -------
        None.

        '''
        self.instr.write('CH' + str(channel) + ':' + 'CURRent ' + str(value))
        
    def spd_measure_voltage(self, channel: int):
        '''
        Measure channel voltage

        Parameters
        ----------
        channel : int
            Specfic channel to control.

        Returns
        -------
        float
            measured value

        '''
        return float(self.instr.query('MEASure:VOLTage? CH' + str(channel)))
    
    def spd_measure_current(self, channel: int):
        '''
        Measure channel current

        Parameters
        ----------
        channel : int
            Specfic channel to control.

        Returns
        -------
        float
            measured value

        '''
        return float(self.instr.query('MEASure:CURRent? CH' + str(channel)))
    
    def spd_measure_power(self,channel: int):
        '''
        Measure power of specfic channel

        Parameters
        ----------
        channel : int
            Specfic channel to control.

        Returns
        -------
        float
            measured value

        '''
        return float(self.instr.query('MEASure:POWEr? CH' + str(channel)))
        
    def spd_set_output(self,channel: int, output: str ):
        '''
        Set output of power supply channel, ON or OFF
        
        Parameters
        ----------
        channel : int
            Specfic channel to control.
        output : str
            ON or OFF.

        Returns
        -------
        TYPE
            DESCRIPTION.

        '''
        
        assert (output == 'ON' | output == 'OFF'), 'output must be ON or OFF'
        # add assertion for ON and OFF
        return self.instr.write('OUTput CH' + str(channel) + ',' + output)

    def format_resource_id(self,resource_string):
        '''
        ‘Communication/Board Type (USB, GPIB, etc.)::Resource Information (Vendor ID, Product ID, Serial Number, IP address, etc..)::Resource Type’

        Parameters
        ----------
        resource_string : STR 
            VALUE from *IDN?

        Returns
        -------
        None.

        '''
        params = resource_string.split(',')
        self.vendorID = params[0]
        self.productID = params[1]
        self.serialNumber = params[2]
        self.firmware = params[3]
        self.version = params[4]
        
    def get_indentification(self):
        '''
        Query instrument Identification

        Returns
        -------
        TYPE
            DESCRIPTION.

        '''
        self.id = self.instr.query('*IDN?')
        self.format_resource_id(self.id)
        return self.id
    
    def close(self):
        '''
        Close PyVisa resource

        Returns
        -------
        None.

        '''
        self.instr.clear()
        self.instr.close()
        