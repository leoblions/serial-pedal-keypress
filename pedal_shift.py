#!/usr/bin/env python3
import time
import threading, os

try:
    import pynput 
    from pynput.keyboard import Key, Controller

except:
    print("""
          Missing module: pynput
          install with:
          pip install pynput
          
          """)
    sys.exit(1)
try:
    import serial 


except:
    print("""
          Missing module: serial
          install with:
          pip install serial
          
          """)
    sys.exit(1)
    
# Replace with your actual serial port name
PORT_NAME = 'COM1'  # On Linux/Mac, use '/dev/ttyS0' or similar
CONSOLE_OUTPUT = False
KEYPRESS = Key.shift_l



class Context:
    def __init__(self):
        self.b_running = True
        self.last_state = None
        self.kb_sender = Controller()
        self.pedal_pressed = False
        self.ser = serial.Serial(PORT_NAME)
        print(f"Serial port: {PORT_NAME}")
        self.ser.dtr = True  # Assert DTR to provide voltage
        self.ser.rts = False # Optional: deassert RTS if using pull-down
        self.message = ""



print("Monitoring foot switch... Press Ctrl+C to exit.")




def update(ctx):
    while ctx.b_running:

        #print("running")
        if ctx.ser.is_open == True:
            ctx.pedal_pressed = ctx.ser.cts
        else:
            ctx.message = "ser not open"
            return

        if ctx.pedal_pressed == False:
            ctx.kb_sender.release(KEYPRESS)
            ctx.message = "pedal up"
        else:
            ctx.kb_sender.press(KEYPRESS)
            ctx.message = "pedal down"


        time.sleep(0.05)  







def main()->None:
    ctx = Context()
    global CONSOLE_OUTPUT

    
    match os.name:
        case 'nt':
            pass
        case 'posix':
            pass

   

    t_sender = threading.Thread(target = update, args=(ctx,))
    t_sender.start()



    
    try:
        while ctx.b_running:
            if CONSOLE_OUTPUT:
                print(ctx.message)
                
            
          
            time.sleep(0.15)

    except KeyboardInterrupt:
        print("\nExiting.")
        ctx.ser.close()

    
    t_sender.join()

    

    




if __name__ == "__main__":
    main()
