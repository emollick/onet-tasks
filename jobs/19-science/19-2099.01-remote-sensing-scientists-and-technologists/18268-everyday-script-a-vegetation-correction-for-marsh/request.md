**From:** Luz Fisher, Broad Channel Marsh Trust  
**To:** Victoria Ivanova <victoria.ivanova@corlearsmarine.com>, Corlears Marine Engineering, D.P.C., New York  
**Cc:** Glenda Martinez  
**Date:** Tuesday, November 17, 2026  
**Subject:** Taking the grass out of our lidar

Dear Victoria,

It was lovely to see you at the Broad Channel open house, and thank you again for offering to take this on.

As we discussed, the bare-earth lidar for our two marsh islands isn't really bare earth. The laser rarely gets through the cordgrass, so the DEM reads too high wherever there are plants, by a foot or more in places. We can't set planting grades from that.

Could you write us a Python routine that corrects the DEM for the vegetation? It should use the infrared photo and our RTK shots, and run from the command line on one island at a time. We fly seven more islands next fall, each with its own photo, shots and marsh limit in the same formats, and Glenda will run it on those herself. She has Python 3 with numpy, scipy, pandas, scikit-learn and Pillow, and no GDAL or ArcGIS.

Our state grant asks for a vertical RMSE of 10 cm or better across the vegetated marsh, judged on shots the correction hasn't seen. Please leave everything outside the marsh limit exactly as it is, along with the empty water cells. Bare mud already reads about right and shouldn't move noticeably.

What I'd love to have by Tuesday, December 1:

- the routine (.py), with a short README (.md) so Glenda can run it
- the corrected DEM for Pettit Hassock and for Long Tom Hassock, as GeoTIFFs that line up with the originals
- an accuracy table (.csv) that the routine writes for each island: number of shots, mean error and RMSE before and after, by cover type and for all the vegetated shots together. This goes straight into our grant report.

Carlos's notes explain the files. The whole crew is excited to see what's under all that grass!

Warmly,
Luz

Luz Fisher
Restoration Director, Broad Channel Marsh Trust
