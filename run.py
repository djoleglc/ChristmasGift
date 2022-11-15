# -*- coding: utf-8 -*-
"""
Created on Tue Nov 15 23:02:21 2022

@author: giova
"""

from utils import *
import pandas as pd
from time import sleep 

""" reading the csv """ 
csv = pd.read_csv("BabboNataleSegreto  - Foglio1.csv")
name = csv.iloc[:,0].to_list()
adress_book = dict(zip(csv.iloc[:,0].to_list(), csv.iloc[:,1].to_list()))
seed = np.random.randint(0, 99999)
print(seed)


""" create the match graph """ 
decision = decide_name(name, seed)
l = []
for k,v in decision.items():
    print(f"From {k} to {v}\n")
    l.append((k,v))


def send_emails():
    """ sending the emails """ 
    for sender, receiver in decision.items():
        sleep(5)
        text = write_message(sender, receiver, padd = 70)
        send_email(adress_book[sender], "BABBO NATALE SEGRETO", text)
        print(f"Sent the email to {sender}, {adress_book[sender]}")
        
 """ send the emails """       
#send_emails() 

 """ plotting the graph """ 
#plot_net(l)


""" visualize distribution longest ring """
#get_distribution()
