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
true_positive = 0

false_positve = 0

false_negative = 0

true_negative = 0


#iterate through each pairing of entries
for i in range(len(predicted)):

    #count TP
    if( (predicted[i] == 1) and (actual[i] == 1) ):

        true_positive += 1

    #count FP
    if( (predicted[i] == 1) and (actual[i] == 0) ):

        false_positve += 1

    #count FN
    if( (predicted[i] == 0) and (actual[i] == 1) ):
        
        false_negative += 1

    #count TN
    if( (predicted[i] == 0) and (actual[i] == 0) ):
            
        true_negative += 1


#print label metrics

print("True Positive: ", true_negative)
print("False Positive: ", false_positve)
print("False Negative: ", false_negative)
print("True Negative: ", true_negative)
print("")
    

#Calcualte recall
recall = (true_positive / (true_positive + false_negative))

#calcualte precision
precision = (true_positive / (true_positive + false_positve))

#calcuate F1
f1 = ( (2*precision*recall) / (precision + recall))

#calcuate accuracy
accuracy = ((true_positive + true_negative) / (true_positive + true_negative + false_positve + false_negative))


#display results
print("Recall: ", recall)

print("Precision: ", precision)

print("F1: ", f1)

print("Accuracy: ", accuracy)

