import random
import time
def getRandomDate(starDate, endDate):
    print("Printing random dat between", starDate,"and",endDate)
    randomGenerator=random.random()
    dateFormat='%m/%d/%Y'
    startTime=time.mktime(time.strptime(starDate, dateFormat))
    endTime=time.mktime(time.strptime(endDate, dateFormat))
    randomTime=startTime+randomGenerator*(endTime-startTime)
    randomDate=time.strftime(dateFormat,time.localtime(randomTime))
    return randomDate
print("Random Date=", getRandomDate("1/1/2020","12/12/2024"))