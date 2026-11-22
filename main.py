import csv
import sys


#get file from command line argument
filename = sys.argv[1]

predicted = []  
actual = []   

#open file
with open(filename, "r") as file:

    reader = csv.DictReader(file)


    for row in reader:

        predicted.append(int(row["predicted"]))
        
        actual.append(int(row["actual"]))



#assuming 1 is true / the desired class


#get predicted list

#get actual list

#iterate through each pairing of entries


    #count TP

    #count FP

    #count FN

    #count TN


#Calcualte recall


#calcualte precison


#calcuate F1



#calcuate accuracy
