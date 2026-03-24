import math
import random

abovecrit = 0

for n in range (0, 100):
    
    sequence = 393
    critval = 191
    critconserved = 191
    totconserved = 393
    
    for m in range(0,120):
        #print (sequence)
        mutant=random.randint(1,sequence) #inclusive brackets

        if mutant<=critval:
            critconserved-=1
            critval-=1
        
        totconserved-=1    
        sequence-=1

    print ("critconserved:"+str(critconserved)+"totconserved: "+str(totconserved))
    if (critconserved >= 161):
        abovecrit+=1

print ("trials where conservation>161: "+str(abovecrit))
