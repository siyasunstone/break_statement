import os
import platform

if input("Sleep the laptop? (yes/no): ").lower() == "yes":
    os_name = platform.system()
    if os_name == "Windows":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    elif os_name == "Linux":
        os.system("systemctl suspend")
    elif os_name == "Darwin":
        os.system("pmset sleepnow")
