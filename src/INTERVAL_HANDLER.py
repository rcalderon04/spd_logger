# -*- coding: utf-8 -*-
"""
Created on Tue May 30 15:57:11 2023

@author: RyanCalderon
"""

import threading, time, signal

from datetime import timedelta

# WAIT_TIME_SECONDS = 1

class ProgramKilled(Exception):
    pass

# def foo():
#     print(time.ctime())
    

    
class INTERVAL_HANDLER(threading.Thread):
    def __init__(self, interval, execute, *args, **kwargs):
        threading.Thread.__init__(self)
        self.daemon = False
        # self.stopped = threading.Event()
        self.interval = interval
        self.execute = execute
        self.args = args
        self.kwargs = kwargs
        self._stop_event = threading.Event()
        
    # def stop(self):
    #     self.stopped.set()
    #     self.join()
        
    # def run(self):
    #     while not self.stopped.wait(self.interval.total_seconds()):
    #         self.execute(*self.args, **self.kwargs)
            
    def run(self):
        self.reset_stop_flag()
        while True:
            
            # check for threading flag
            if self._stop_event.is_set():
                return
            
            self.execute(*self.args, **self.kwargs)
            time.sleep(self.interval.total_seconds())
            
            # if not msgQueue.empty():
            #     try:
            #         start_time = time()
                    
            #         # get message queue
            #         [publishTopic,data] = msgQueue.get()
                    
            #         queue_time = time()
                    
            #         #file_handler.to_csv(data,filepath='rawADPCM.csv')
            #         # file_handler.write_bytes(data['microphone'],filepath='adpcm.raw')
                    
            #         pcm,state = audioop.adpcm2lin(ast.literal_eval(data['adpcm']),2)
            #         self.wavefile.writeframes(pcm)
                    
            #         publish_time = time()
                    
            #         print("{}, {} seconds {} size".format(queue_time-start_time,publish_time-start_time,msgQueue.qsize()))
            #         if self.printDebug:
            #             print(data)
            #     except: 
            #         if self.printDebug:
            #             print('error: {}'.format(data))
                        
            # else:
            #     # sleep when there is nothing to do
            #     #sleep(2)
                # pass
        
    def stopped(self):
        return self._stop_event.isSet()
    
    def stop(self):
        # set threading flag
        self._stop_event.set() 
        self.close()
    
    def reset_stop_flag(self):
        self._stop_event.clear()
    
    def close(self):
        pass
        # self.wavefile.close()
        
            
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
          