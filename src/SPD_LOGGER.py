# -*- coding: utf-8 -*-
"""
Created on Thu May 25 14:11:01 2023

@author: RyanCalderon
"""

import sys, os
import datetime
import threading, time

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QFileDialog,
)

from PyQt5 import QtWidgets, QtCore, uic


from SIGLENT_MANAGER import SIGLENT_MANAGER
from msgQueue import msgQueue
import file_handler


class ProgramKilled(Exception):
    pass

def signal_handler(signum, frame):
    raise ProgramKilled
    
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def print_file(file_path):
    file_path = resource_path(file_path)
    with open(file_path) as fp:
        for line in fp:
            print(line)

class fileHandler(threading.Thread):
    def __init__(self,
                 filePath = 'test_dev.csv'):
        
        threading.Thread.__init__(self)
        #overwrite ARGS passed at command line,
        self.printDebug = False
        self._stop_event = threading.Event()
        self.filePath = filePath
        
    
    # starting point for THREADING
    def run(self):
        self.reset_stop_flag()
        while True:
            
            # check for threading flag
            if self._stop_event.is_set():
                return
            
            if not msgQueue.empty():
                try:
                    # get message queue
                    data = msgQueue.get()
                    
                    # write to CSV
                    file_handler.to_csv(data,filepath= self.filePath)

                    if self.printDebug:
                        print(data)
                except: 
                    if self.printDebug:
                        print('error: {}'.format(data))
                            
            else:
                # sleep when there is nothing to do
                time.sleep(2)

    def stop(self):
        # set threading flag
        self._stop_event.set() 
        self.close()
    
    def reset_stop_flag(self):
        self._stop_event.clear()
    
    def close(self):
        pass

class SPD_LOGGER(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # global variables
        self.loggingDirectory = 'C:/downloads'
        self.loggingInterval = 1
        self.job = None
        self.notification_msg = {}
        
        
        #load UI file
        uic.loadUi(resource_path('main_window_ui.ui'),self)
        
        self.setWindowTitle('SPD logger')
        
        # connections
        self.scanInstruments.clicked.connect(self.scanForInstruments)
        self.button_setLoggingDirectory.clicked.connect(self.setLoggingDirectory)
        self.button_startLogging.clicked.connect(self.startLogging)
        self.button_stopLogging.clicked.connect(self.stopLogging)
        
        # startup tasks
        self.printToMessages('default logging directory: {}'.format(self.loggingDirectory))
        
        # Logging interval TIMER
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.logIntervalTasks)
        
        # GUI display TIMER (Heartbeat)
        self.heartbeatTimer = QtCore.QTimer()
        self.heartbeatTimer.timeout.connect(self.showTime)
        self.heartbeatTimer.start(1000)
        # objects

        # thread to handle writing to CSV file
        self.csvJob = fileHandler()
        
        # power supply instrument manager object
        self.siglent_manager = SIGLENT_MANAGER()

        
    def showTime(self):
        dateTimeNow= QtCore.QDateTime.currentDateTime()
        timeDisplay=dateTimeNow.toString('yyyy-MM-dd hh:mm:ss dddd')
        self.text_heartbeat.setText(timeDisplay)
    
    def append_message(self, message):
        # this "instance" method is very useful!
        app_thread = QtWidgets.QApplication.instance().thread()
        curr_thread = QtCore.QThread.currentThread()
        if app_thread != curr_thread:
            raise Exception('attempt to call MainWindow.append_message from non-app thread')
        ms_now = datetime.datetime.now().isoformat(sep=' ', timespec='milliseconds')
        self.messageOutput.insertPlainText(f'{ms_now}: {message}\n')
        # scroll to bottom
        # self.messages_text_box.moveCursor(QtGui.QTextCursor.End)
    
    def scanForInstruments(self):
        self.printToMessages('instruments scanned')
        
        # scan for instruments
        found_instr = self.siglent_manager.find_connected_instruments()
        
        # print out on GUI
        self.addItemsToInstrumentList(found_instr)
        
    def printToMessages(self,message):
        self.messageOutput.append('{} ; {}'.format(datetime.datetime.now().isoformat(' ','seconds'),message))

    def addItemsToInstrumentList(self,itemList):
        self.instrumentList.clear()
        for i in itemList:
            self.instrumentList.addItem(i)
            
    def startLogging(self):
        
        # GUI indication
        self.printToMessages('logging button pressed')
        self.scanInstruments.setEnabled(False)
        self.button_setLoggingDirectory.setEnabled(False)
        self.button_startLogging.setEnabled(False)
        self.text_fileName.setEnabled(False)
        
        # initialize logging items
        print('{}/{}.csv'.format(self.loggingDirectory, self.text_fileName.text()))
        self.csvJob = fileHandler('{}/{}.csv'.format(self.loggingDirectory, self.text_fileName.text()))
        
        try:
            err = self.siglent_manager.initalize_all_connected_siglent()
            while (err):
                self.printToMessages(err.pop())
            
            # start timers
            self.timer.start(1000)
            self.csvJob.start()
        
        except:
            self.printToMessages('ERROR: unable to communicate with instruments, Logging stopped\n Try re-scanning')
            self.stopLogging()
        
    def stopLogging(self):
        self.timer.stop()
        self.csvJob.stop()
        
        self.scanInstruments.setEnabled(True)
        self.button_setLoggingDirectory.setEnabled(True)
        self.button_startLogging.setEnabled(True)
        self.text_fileName.setEnabled(True)
        
        self.siglent_manager.close()
        self.siglent_manager = SIGLENT_MANAGER()
        # self.job.cancel()
        # self.job.stop()
        
    
    def logDataStructure(self):
        selected_channels = []
        selected_parameters = []
        
        if self.checkBox_channelOneSelected.isChecked():
            selected_channels.append(1)
        if self.checkBox_channelTwoSelected.isChecked():
            selected_channels.append(2)
        if self.checkBox_channelThreeSelected.isChecked():
            selected_channels.append(3)
        
        if self.checkBox_voltageSelected.isChecked():
            selected_parameters.append('voltage')
        if self.checkBox_currentSelected.isChecked():
            selected_parameters.append('current')
        if self.checkBox_powerSelected.isChecked():
            selected_parameters.append('power')
        
        # print('channels: {} \n params: {}'.format(selected_channels,selected_parameters))
        notification_msg = self.siglent_manager.measure_all(channels=selected_channels, parameters=selected_parameters)
        # notification_msg = self.siglent_manager.measure_power_all()
        
        # PUT each array value in notification
        for msg in notification_msg:
            msgQueue.put(msg)
        
    def logIntervalTasks(self):
        # self.append_message('log')
        self.logDataStructure()
    
    def setLoggingDirectory(self):
        self.loggingDirectory = QFileDialog.getExistingDirectory(self, 'Select Folder')
        
        self.printToMessages(self.loggingDirectory)
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = SPD_LOGGER()
    win.show()

    try:
        sys.exit(app.exec())
    except SystemExit:
        win.csvJob.stop()
        win.siglent_manager.close()
        print('Closing Window')
    
    
    