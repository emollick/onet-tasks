# stand_acres.py
# Gross acres, stream buffer acres and net acres for every stand.
# Writes GIS_AC, BUF_AC, NET_AC back to STANDS and a csv for Minh.
# DA 2/2012. Needs the Advanced seat because of Erase.

import arcinfo          # grab Advanced before arcpy loads
import arcpy, csv, time

GDB    = r"F:\GIS\Data\Kayuta_Stands.mdb"
STANDS = GDB + r"\STANDS"
STREAM = GDB + r"\STREAMS"
CSVOUT = r"F:\Inventory\stand_acres.csv"

arcpy.env.workspace = GDB
arcpy.env.overwriteOutput = True

start = time.clock()

# 1. gross acres
arcpy.CalculateField_management(STANDS, "GIS_AC", "!shape.area@acres!", "PYTHON_9.3")

# 2. buffer streams (BUF_FT is 50 or 100 by stream class) and take it out
arcpy.Buffer_analysis(STREAM, "in_memory\\buf", "BUF_FT", "FULL", "ROUND", "ALL")
arcpy.Erase_analysis(STANDS, "in_memory\\buf", "in_memory\\net")

# 3. net acres by stand
net = {}
cur = arcpy.da.SearchCursor("in_memory\\net", ["STAND_ID", "SHAPE@"])
for sid, shp in cur:
    a = shp.getArea("PLANAR", "ACRES")
    if net.has_key(sid):
        net[sid] += a
    else:
        net[sid] = a
del cur

# 4. write back
out = open(CSVOUT, "wb")
w = csv.writer(out)
w.writerow(["STAND_ID", "GIS_AC", "BUF_AC", "NET_AC"])
cur = arcpy.da.UpdateCursor(STANDS, ["STAND_ID", "GIS_AC", "BUF_AC", "NET_AC"])
for row in cur:
    n = net.get(row[0], 0.0)
    row[2] = round(row[1] - n, 2)
    row[3] = round(n, 2)
    cur.updateRow(row)
    w.writerow(row)
del cur
out.close()

arcpy.Delete_management("in_memory\\buf")
arcpy.Delete_management("in_memory\\net")
print "Done, %d stands, %.0f sec" % (len(net), time.clock() - start)
