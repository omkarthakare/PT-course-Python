import json
json_var ="""
{
    "country":{
        "name":"India",
        "languages spoken":[
            {
                "names":["Marathi","Hindi","Bhojpuri","Telugu"]
            }
        ]
    }
}
"""

var=json.loads(json_var)
print(var)


