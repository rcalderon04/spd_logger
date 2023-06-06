# spd_logger
 Siglent SPD data logger

GUI data logger utilizing PyVisa and PyQt to log channel data to CSV. Communications over USB utilizing PyVisa

![kiki](images/Siglent_SPD3303X_Programmable_DC_Power_Supply_Series.jpg)

Logging interval:
- currently fixed at 1 second

Application executable bundling:
- use $<PyInstaller SPD_LOGGER.spec>
- creates single file executable in dist/

Future improvements:
- USER configurable logging interval 
- Communicate with devices over IP

Known bugs:
- PyVisa utilizes computers VISA software. Currently there is not a way to flush the VISA ports automatically in order to detect disconnected instruments. Thus, there are phantom instruments when scanning after a device is disconnected. The GUI handles this by not attempting to log data from that instrument and notifying within the application messages.

#Tools

#Visa required
https://www.ni.com/en-us/support/downloads/drivers/download.ni-visa.html#480875

#Qt Designer
- used to layout GUI elements

GUI Tested against SPD3303
GUI tested up to 4 instruments connected to USB

