import json,sys
exp,tech=sys.argv[1],sys.argv[2]
o=[{"type":"clock","col":0,"row":0},{"type":"vitals","col":2,"row":0,"layout":"row"},{"type":"calendar","col":0,"row":1},{"type":"media","col":2,"row":1},{"type":"lava","col":4,"row":0}]
for x in o: x["monitor"]="primary"
d={"setup":{"done":True,"pending":False},"news":{"seen":"1.0.0-beta.103"},"fonts":{"expressive":exp,"technical":tech,"mono":"JetBrains Mono"},"organisms":o}
json.dump(d,open(sys.argv[3],"w"),indent=1)
