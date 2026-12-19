import json,sys
p='/tmp/claude-0/s/458711524809/scratchpad/stand/home/.config/bioma/override.json'
d=json.load(open(p))
o=[{"type":"clock","col":0,"row":0},{"type":"vitals","col":2,"row":0,"layout":"row"},{"type":"calendar","col":0,"row":1},{"type":"cytoplasm","col":2,"row":1},{"type":"rings","col":4,"row":0}]
for x in o: x["monitor"]="primary"
d['organisms']=o
d['theme']={"source":"matugen","matugen":{"variant":sys.argv[2],"scheme":sys.argv[1],"source_color_index":0}}
json.dump(d,open(p,'w'),indent=1)
