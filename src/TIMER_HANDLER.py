# -*- coding: utf-8 -*-
"""
Created on Wed May 31 12:51:32 2023

@author: RyanCalderon
"""

# -*- coding: utf-8 -*-
"""
Created on Tue May 30 15:57:11 2023

@author: RyanCalderon
"""

import threading, time, signal

from datetime import timedelta

import file_handler

from msgQueue import msgQueue



# WAIT_TIME_SECONDS = 1

class ProgramKilled(Exception):
    pass

# def foo():
#     print(time.ctime())
    

        
    
class TIMER_HANDLER(threading.Thread):
    def __init__(self, interval, execute, *args, **kwargs):
        threading.Thread.__init__(self)
        self.daemon = False
        self.stopped = threading.Event()
        self.interval = interval
        self.execute = execute
        self.args = args
        self.kwargs = kwargs
        # self._stop_event = threading.Event()
        
    def stop(self):
        self.stopped.set()
        # self.join()
        
    def run(self):
        while not self.stopped.wait(self.interval.total_seconds()):
            self.execute(*self.args, **self.kwargs)
    # def run(self):
    #     self.reset_stop_flag()
    #     while True:
            
    #         # check for threading flag
    #         if self._stop_event.is_set():
    #             return
            
    #         self.execute(*self.args, **self.kwargs)
    #         time.sleep(self.interval.total_seconds())


        
            
# if __name__ == "__main__":
    # signal.signal(signal.SIGTERM, signal_handler)
    # signal.signal(signal.SIGINT, signal_handler)
    # job = INTERVAL_HANDLER(interval=timedelta(seconds=WAIT_TIME_SECONDS), execute=foo)
#     job.start()
    
#     while True:
#           try:
#               time.sleep(1)
#           except ProgramKilled:
#               print "Program killed: running cleanup code"
#               job.stop()
#               break
          