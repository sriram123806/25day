with open ("weather_data.csv") as data_file:
    data = data_file.readlines()
    print(data)

import csv
with open ("weather_data.csv") as data_file:
    dat =  csv.reader(data_file)
    tempo = []
    for ro in dat:
        print(ro)
        if ro[1] != "temp":
            tempo.append(int(ro[1]))
    print(tempo)

import pandas

data = pandas.read_csv("weather_data.csv")

dict = data.to_dict()
print(dict)

list = data["temp"].to_list()
print(len(list))

avg = sum(list)/len(list)
print(f"{avg.__round__(0)}^C")

print(data["temp"].mean())
print(data["temp"].max())

print(data["condition"])
print(data.condition)

print(data[data.day == "Saturday"])
print(data[data.temp == data["temp"].max()])

dict = {
    "Name" : ["sriram","navin","santhosh"],
    "Score" : [100,80,90]
}

data_dict = pandas.DataFrame(dict)
data_dict.to_csv("student.csv")

