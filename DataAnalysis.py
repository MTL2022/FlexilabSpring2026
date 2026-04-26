import matplotlib.pyplot as plt
import csv
import numpy as np

if __name__ == "__main__":

    cdata = np.array([])
    sdata = np.array([])

    with open('TestResults/ContinuousResults.csv', newline='') as f:
        reader = csv.reader(f, delimiter=',')
        i = 0
        for row in reader:
            if (i == 0):
                cdata = np.zeros((0, len(row)))
            elif(len(row) != 0 and i > 0):
                dataRow = np.array(row).astype("float")
                cdata = np.vstack((cdata, dataRow))
            i = i + 1

    with open('TestResults/SimResults.csv', newline='') as f:
        reader = csv.reader(f, delimiter=',')
        i = 0
        for row in reader:
            if (i == 0):
                sdata = np.zeros((0, len(row)))
            elif(len(row) != 0 and i > 0):
                if row[2] == "true":
                    row[2] = "1"
                else:
                    row[2] = "0"
                dataRow = np.array(row).astype("float")
                sdata = np.vstack((sdata, dataRow))
            i = i + 1

    guessedHori = np.zeros(len(cdata))
    actualHori = np.zeros(len(cdata))
    guessedVert = np.zeros(len(cdata))
    actualVert = np.zeros(len(cdata))
    i = 0
    for c in cdata:
        if int(c[3] / 90) % 4 == 0:
            guessedHori[i] = (c[3] % 360)
            guessedVert[i] = (c[3] % 360) - 90
        elif int(c[3] / 90) % 4 == 1:
            guessedHori[i] = 180 - (c[3] % 360)
            guessedVert[i] = (c[3] % 360) - 90
        elif int(c[3] / 90) % 4 == 2:
            guessedHori[i] = 180 - (c[3] % 360)
            guessedVert[i] = 270 - (c[3] % 360)
        elif int(c[3] / 90) % 4 == 3:
            guessedHori[i] = (c[3] % 360) - 360
            guessedVert[i] = 270 - (c[3] % 360)
    for c in cdata:
        if int(c[4] / 90) % 4 == 0:
            actualHori[i] = (c[4] % 360)
            actualVert[i] = (c[4] % 360) - 90
        elif int(c[4] / 90) % 4 == 1:
            actualHori[i] = 180 - (c[4] % 360)
            actualVert[i] = (c[4] % 360) - 90
        elif int(c[4] / 90) % 4 == 2:
            actualHori[i] = 180 - (c[4] % 360)
            actualVert[i] = 270 - (c[4] % 360)
        elif int(c[4] / 90) % 4 == 3:
            actualVert[i] = (c[4] % 360) - 360
            actualHori[i] = 270 - (c[4] % 360)
    
    
    HoriAccuracy = guessedHori - actualHori
    VertAccuracy = guessedVert - actualVert

    #HoriGroup = int((actualHori + 22.5) / 45) * 45

    #print(HoriGroup)