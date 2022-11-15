import numpy as np 
# Import smtplib for the actual sending function
import os
import smtplib
from email.message import EmailMessage
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="whitegrid")
from scipy import stats
import scipy 

def send_email(to, subject, message):

    email_address = "YOUR EMAIL"
    email_password = "GMAIL APP PASSWORD"

    # create email
    msg = EmailMessage()
    print(msg)
    msg['Subject'] = subject
    msg['From'] = email_address
    msg['To'] = to
    msg.set_content(message)

    # send email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(email_address, email_password)
        smtp.send_message(msg)

        
        
def decide_name(listofNames_, seed = 10):
    np.random.seed(seed)
    match = {}
    listofNames = np.array(listofNames_)
    np.random.shuffle(listofNames)
    for j,name in enumerate(listofNames_):
        missingcouple = len(listofNames)/2
        if missingcouple>0:
            c = 0
            while True:
                c += 1
                random_index = np.random.randint(0,2*missingcouple)
                random_person = listofNames[random_index]
                if random_person != name:
                        break 
                if c >= 10:
                    return  decide_name(listofNames_)
            
        match[name] = random_person 
        listofNames = np.delete(listofNames, random_index)
        

    return match 


def write_message(towho, choice, padd = 70):
    space = "\n"
    first_line = "BABBO NATALE SEGRETO 2023"
    second_line = f"Caro/a {towho} la sorte ha scelto per te:        {(choice).upper()}"
    last_line = "--"*int(((padd + len("BABBO NATALE SEGRETO 2023")) / 2))
    return f"{last_line}{space}{first_line}{space}{last_line}{space*3}{second_line}{space*3}{last_line}"
    

def plot_net(l):
    

    plt.rcParams["figure.figsize"] = (13,10)
    G = nx.DiGraph()
    G.add_edges_from(l)

    options = {
        'node_color': 'red',
        'node_size': 900,
        'width': 0.4,
        'arrowstyle': '-|>',
        'arrowsize': 25,
        "font_size" : 16
    }


    nx.draw_networkx(G, arrows=True, **options)
    plt.show()

    
    
    def get_longest(decision):
    values = []
    for name in decision.keys():
        c = 0
        n = name
        while True:
            c  += 1
            val = decision[n]
            n = val
            if n == name:
                break 
        values.append(c)
    
    return np.max(values)        
            
def get_distribution(n = 1000):
    dist = []
    for j in range(n):
        seed = np.random.randint(0, 99999)
        decision = decide_name(name, seed)
        dist.append(get_longest(decision))

    plt.hist(dist, 20)
    plt.title("Distribution largest ring")
    plt.show()

