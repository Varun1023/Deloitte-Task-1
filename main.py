#importing all libraries

import json , unittest , datetime

#opening all the json files

with open("./data-1.json",'r',encoding = "utf-8") as f:
    jsonData1 = json.load(f)

with open("./data-2.json",'r',encoding = "utf-8") as f:
    jsonData2 = json.load(f)

with open("./data-result.json",'r',encoding = "utf-8") as f:
    jsonExpectedResult = json.load(f)


#converting first datatype into standard format

def ConvertfromData1(jsonObject):
    locationpart = jsonObject["location"].split("/")

    #creating a new dic for new result

    result = {
                "deviceID" : jsonObject['deviceID'],
                "deviceType":jsonObject['deviceType'],
                "timestamp":jsonObject['timestamp'],
                "location":{
                        "country": locationpart[0],
                        "city":locationpart[1],
                        "area":locationpart[2],
                        "factory":locationpart[3],
                        "section":locationpart[4],
                    },

                "data": {
                        "status": jsonObject['operationStatus'],
                        "temperature": jsonObject['temp']
                }

                
                
        }

    return result


#converting from datatype2 into standard format

def Convertingfromdata2(jsonObject):
    data= datetime.datetime.strptime(jsonObject['timestamp'], '%Y-%m-%dT%H:%M:%S.%fZ') 
    timestamp = round((data - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)

    result = {
            "deviceID":jsonObject['device']['id'],
            "deviceType":jsonObject['device']['type'],
            "timestamp":timestamp,
            "location":{
                        "country":jsonObject['country'],
                        "city":jsonObject['city'],
                        "area":jsonObject['area'],
                        "factory":jsonObject['factory'],
                        "section":jsonObject['section']
                },

                "data": jsonObject['data']
        
        }

    return result


#main funtion

def main(jsonObject):
    
    result = {}

    if(jsonObject.get("device")== None):
        result = ConvertfromData1(jsonObject)

    else:
        result = Convertingfromdata2(jsonObject)

    
    return result



#unit testing creating testing class

class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(
            result,
            jsonExpectedResult
        )

    def test_datatype1(self):
        result = main(jsonData1)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'converting from type 1 failed'
        )

    def test_datatype2(self):
        result = main(jsonData2)
        self.assertEqual(
            result,
            jsonExpectedResult,
            "Converting from Type 2 Failed"
        )

            
    
if __name__ == '__main__':
    unittest.main()







    
