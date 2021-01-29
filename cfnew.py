import requests
import re
import threading
import time
import sys
import os
import telegram



# spider function
# I decided to put circulation outside the function
# this function return result ip address
def spider(url,port):
    url = 'http://'+str(url)+':'+str(port)
    try:
        r = requests.get(url,timeout=2)
        if r.status_code == 400:
            if 'cloudflare' in r.text:
                print (url)
                bot.send_message(chat_id='@Hermes_messager', text=url)
                control.release()
            else:
                control.release()
                pass
        else:
            control.release()
            pass
    except:
        control.release()
        pass


# create threadings
if __name__ == "__main__":
    bot = telegram.Bot(token='1412550215:AAE8cXKFaEPXTnsrXltWtA9tn0clF5grwl8') 
    start_time = time.time()
    start_port = 10000
    end_port = 65535
    num = 100
    with open('to_scan.txt','r') as f:
        ipverified = [ip for ip in f]
    f.close()
    control = threading.Semaphore(num)
    for ip_pass in ipverified:
        for ports in range(start_port,end_port+1):
            control.acquire()
            t = threading.Thread(target=spider,args=(ip_pass,ports,))
            t.start()
    time.sleep(2)
    end_time = time.time()
    print (str(end_time - start_time))
    final = 'Over!!!'
    bot.send_message(chat_id='@Hermes_messager', text=final)
