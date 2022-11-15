# -*- coding: utf-8 -*-
"""
Created on Tue Nov 15 23:02:21 2022

@author: giova
"""

#open the csv 
from utils import *
import pandas as pd
from time import sleep 
csv = pd.read_csv("BabboNataleSegreto  - Foglio1.csv")
name = csv.iloc[:,0].to_list()
adress_book = dict(zip(csv.iloc[:,0].to_list(), csv.iloc[:,1].to_list()))
seed = np.random.randint(0, 99999)
print(seed)

#79665

decision = decide_name(name, seed)
l = []
for k,v in decision.items():
    print(f"From {k} to {v}\n")
    l.append((k,v))
    
plot_net(l)