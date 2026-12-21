# export_480a_maps.py
# Exports one PDF per tract from the 480-a map book (Data Driven Pages)
# DA 11/2013, path change 3/2017, georef PDFs for Avenza 5/2019
# Run:  C:\Python27\ArcGIS10.8\python.exe export_480a_maps.py

import arcpy, os, sys, time

MXD    = r"F:\GIS\Maps\480a_book.mxd"
OUTDIR = r"F:\Plans\480a\PDF"

year = raw_input("Plan year (yyyy): ")
pick = raw_input("Tract numbers separated by commas, or ALL: ")

outyr = os.path.join(OUTDIR, year)
if not os.path.exists(outyr):
    os.mkdir(outyr)

mxd = arcpy.mapping.MapDocument(MXD)
df  = arcpy.mapping.ListDataFrames(mxd, "Layers")[0]
ddp = mxd.dataDrivenPages

# ortho off, it makes the PDFs huge
for lyr in arcpy.mapping.ListLayers(mxd, "", df):
    if lyr.name.startswith("Ortho"):
        lyr.visible = False

if pick.upper() == "ALL":
    tracts = None
else:
    tracts = [t.strip() for t in pick.split(",")]

n = 0
for pg in range(1, ddp.pageCount + 1):
    ddp.currentPageID = pg
    row   = ddp.pageRow
    tract = row.getValue("TRACT_NO")
    if tracts is not None and tract not in tracts:
        continue
    owner = row.getValue("OWNER")
    acres = row.getValue("CERT_AC")

    for el in arcpy.mapping.ListLayoutElements(mxd, "TEXT_ELEMENT"):
        if el.name == "txtTitle":
            el.text = "%s\nTract %s" % (owner, tract)
        elif el.name == "txtAcres":
            el.text = "%.1f certified acres" % acres
        elif el.name == "txtYear":
            el.text = "480-a Management Plan " + year

    # scale: round up to the next 100
    df.scale = (int(df.scale / 100) + 1) * 100
    arcpy.RefreshActiveView()

    pdf = os.path.join(outyr, "480a_%s_%s.pdf" % (tract, year))
    try:
        arcpy.mapping.ExportToPDF(mxd, pdf, "PAGE_LAYOUT", resolution=300,
                                  georef_info=True)
        n += 1
        print "  ok  ", tract, owner
    except Exception, e:
        print "  FAILED", tract, e

print "%d maps exported to %s" % (n, outyr)
del mxd
raw_input("Enter to close")
