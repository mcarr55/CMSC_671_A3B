from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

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


#print label metrics
true_positive = confusion_matrix(actual, predicted, labels=[0, 1])[1, 1]

false_positive = confusion_matrix(actual, predicted, labels=[0, 1])[0, 1]

false_negative = confusion_matrix(actual, predicted, labels=[0, 1])[1, 0]

true_negative = confusion_matrix(actual, predicted, labels=[0, 1])[0, 0]

print("True Positive: ", true_positive) 
print("False Positive: ", false_positive)
print("False Negative: ", false_negative)
print("True Negative: ", true_negative)
print("")

#print metric scores
print("Recall: ", recall_score(actual, predicted))
print("Precision: ", precision_score(actual, predicted))
print("F1: ", f1_score(actual, predicted))
print("Accuracy: ", accuracy_score(actual, predicted))

