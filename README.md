For the code to work, these files should be in the same directory:
  The python code (NavHRTF), I'm currently running it in Python 3.12.12 (Not using later editions of Python as PyAudio does not seem to work with them)
  360.jpeg
  Audio.png
  Head.png
  The CIPIC Database folder (CIPIC_hrtf_databse), located in OneDrive

The libraries I'm using are documented in requirements.txt

ARDSerialAudio is being run on an ESP32.

The BNO055 is wired to the ESP32 where:
  SDA is wired to GPIO21
  SCL is wired to GPIO22
  Power is 3.3 V 
  A pullup resistor (2.2k Ohms) at 5 V is wired to the SDA pin

With the current hardware, the communication protocol is finnicky and can easily enter an error state where data manages to be sent out of time with the clock, causing data to stop being sent. I believe that using a non ESP32 board could solve this issue, but this has been untested.

Once the ESP32 is connected to your computer through usb, the python code can be run and should work correctly.

Make sure that the python code is connected to the correct serial port ("/dev/cu.usbserial-0001" is the address for my laptop, but may be different for others).

I stop the code through control c in the terminal. Any other method terminates the program incorrectly.

