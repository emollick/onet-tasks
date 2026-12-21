# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC340\_F25\_outside\_reading\_bibliography.docx

[Open the file](inputs/CC340_F25_outside_reading_bibliography.docx) · Word document, 41 KB

**Outside Reading Bibliography, Fall 2025  
Stone Arch College of Art and Design, Creative Computing \| Miguel Aguilar**

Choose one item from each unit, five in all, and write a response to it. These are the original papers behind what we do in class. Most are short. None of them were written for students, so expect to read parts twice and to let some of the mathematics go by. The library pays for access to all of them; sign in with your college account if a page asks for money.

#### Unit 1. Lines and pixels

*Weeks 1-3. Response due Thursday, September 18*

1\. Bresenham, J. E. (1965). Algorithm for computer control of a digital plotter. *IBM Systems Journal*, *4*(1), 25–30. https://doi.org/10.1147/sj.41.0025

> **6 pp. IEEE Xplore, college login**
>
> Bresenham had a pen plotter that could only step in eight directions and a computer for which division was slow. His answer picks each step with integer addition and a sign test. Read it beside your own line-drawing code for Lab 1 and look for the running error term, which is the whole trick. The notation is of its time: work one short line by hand on graph paper before you try to follow the general case.

2\. Crow, F. C. (1977). The aliasing problem in computer-generated shaded images. *Communications of the ACM*, *20*(11), 799–805. https://doi.org/10.1145/359863.359869

> **7 pp. ACM Digital Library**
>
> Crow shows that jagged edges, small objects that blink in and out, and broken-up fine detail are all one problem: the picture holds more detail than the pixel grid can carry. He argues for filtering before sampling instead of blurring afterwards. This is the case for the supersampling step in Lab 1. You do not need signal theory to follow it, but reread the section on filtering after the Week 3 lecture.

3\. Porter, T., & Duff, T. (1984). Compositing digital images. *ACM SIGGRAPH Computer Graphics*, *18*(3), 253–259. https://doi.org/10.1145/964965.808606

> **7 pp. ACM Digital Library**
>
> Every layer stack you have ever used rests on this paper. Porter and Duff give each pixel a coverage value, alpha, store color already multiplied by it, and then list the ways two images can be combined. The table of operators is the part to study: try to sketch each one before looking at its picture. Week 3 uses OVER throughout. The arithmetic is only multiplication and addition, so this is a good first paper.

#### Unit 2. Surfaces

*Weeks 4-6. Response due Thursday, October 9*

4\. Catmull, E., & Clark, J. (1978). Recursively generated B-spline surfaces on arbitrary topological meshes. *Computer-Aided Design*, *10*(6), 350–355. https://doi.org/10.1016/0010-4485(78)90110-0

> **6 pp. Library e-reserve**
>
> Start with a rough cage, split every face, move the points to weighted averages, repeat, and a smooth surface appears. Catmull and Clark wanted this to work on any mesh and not only on a tidy grid. It is the smoothing modifier in your modeling package. The first half builds up from B-spline patches and is hard going; if you get stuck, skip to the rules for face, edge and vertex points and apply them to a cube.

5\. Lorensen, W. E., & Cline, H. E. (1987). Marching cubes: A high resolution 3D surface construction algorithm. *ACM SIGGRAPH Computer Graphics*, *21*(4), 163–169. https://doi.org/10.1145/37402.37422

> **7 pp. ACM Digital Library**
>
> Medical scanners produce blocks of numbers, and surgeons want surfaces. Lorensen and Cline march through the block one cube at a time, ask which corners are inside, and look up the triangles in a table. The drawing of the cube cases explains most of the paper. Compare it with the mesh structures from Week 5 and ask what the method does not know about the surface it makes. No mathematics beyond interpolating along an edge.

6\. Hoppe, H. (1996). Progressive meshes. In *Proceedings of the 23rd Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '96)* (pp. 99–108). ACM. https://doi.org/10.1145/237170.237216

> **10 pp. ACM Digital Library**
>
> A detailed mesh is stored as a simple one plus a list of small repairs, so a program can stop at whatever level of detail it can afford. Hoppe builds the list by collapsing edges one at a time and recording how to undo each collapse. It follows directly from our Week 6 discussion of level of detail in games. Read the opening sections closely and treat the part on energy functions as background.

#### Unit 3. Shading and texture

*Weeks 7-9. Response due Thursday, October 30*

7\. Gouraud, H. (1971). Continuous shading of curved surfaces. *IEEE Transactions on Computers*, *C-20*(6), 623–629. https://doi.org/10.1109/T-C.1971.223313

> **7 pp. IEEE Xplore, college login**
>
> A curved surface made of flat polygons looks faceted. Gouraud computes the shade at the corners only and blends across each polygon, which hides the facets at very little cost. Read it before Phong, who is answering it. Notice what goes wrong with highlights and at silhouettes, and check whether your Lab 3 shader shows the same faults when you move the lighting from the fragment stage to the vertex stage.

8\. Phong, B. T. (1975). Illumination for computer generated pictures. *Communications of the ACM*, *18*(6), 311–317. https://doi.org/10.1145/360825.360839

> **7 pp. ACM Digital Library**
>
> Two ideas that are often confused come from this paper: interpolating the surface normal across a polygon, and adding a specular term controlled by an exponent. Phong is frank that the highlight is made to look right and is not derived from physics. Lab 3 begins with his model, so you will recognize every term. Dot products are all you need. As you read, list what real materials do that this formula cannot.

9\. Heckbert, P. S. (1986). Survey of texture mapping. *IEEE Computer Graphics and Applications*, *6*(11), 56–67. https://doi.org/10.1109/MCG.1986.276672

> **12 pp. IEEE Xplore, college login**
>
> Heckbert collects the first decade of texture mapping and sorts it into two questions: how does the image get onto the surface, and how do you keep it from shimmering? It is the widest reading in this unit and a good choice if you want a map of the subject more than a single idea. The half on filtering is harder; bring your notes on mip maps from Week 8 and go slowly through the comparison of methods.

#### Unit 4. Ray tracing

*Weeks 10-11. Response due Thursday, November 13*

10\. Whitted, T. (1980). An improved illumination model for shaded display. *Communications of the ACM*, *23*(6), 343–349. https://doi.org/10.1145/358876.358882

> **7 pp. ACM Digital Library**
>
> Whitted follows a ray from the eye to a surface and then sends out new rays for reflection, refraction and shadow, each of which may do the same again. The tree of rays in this paper is the recursive function you write in Lab 4. The picture of glass and mirrored spheres over a checkered floor started forty years of imitations. Vectors are enough for all of it. Look for what still has to be faked.

11\. Glassner, A. S. (1984). Space subdivision for fast ray tracing. *IEEE Computer Graphics and Applications*, *4*(10), 15–22. https://doi.org/10.1109/MCG.1984.6429331

> **8 pp. IEEE Xplore, college login**
>
> Testing every ray against every object is what makes your Lab 4 renderer slow. Glassner divides space into nested boxes, an octree, and lets a ray visit only the boxes it passes through. The writing is friendly and the pictures carry the argument. You should be comfortable with trees from Programming II. While reading, decide where the method would waste effort, for instance with one tiny detailed object in a large empty room.

12\. Kajiya, J. T. (1986). The rendering equation. *ACM SIGGRAPH Computer Graphics*, *20*(4), 143–150. https://doi.org/10.1145/15886.15902

> **8 pp. ACM Digital Library**
>
> Kajiya writes one equation that covers all the light arriving at and leaving every surface, and shows that earlier methods, Whitted's included, are partial solutions to it. He then solves it by following random paths. This is the hardest item on the list: the equation is an integral with itself inside. Choose it if you have had calculus. Otherwise read the introduction, the discussion of earlier methods, and the results.

#### Unit 5. Motion

*Weeks 12-14. Response due Thursday, December 4*

13\. Lasseter, J. (1987). Principles of traditional animation applied to 3D computer animation. *ACM SIGGRAPH Computer Graphics*, *21*(4), 35–44. https://doi.org/10.1145/37402.37407

> **10 pp. ACM Digital Library**
>
> Lasseter came to computer animation from Disney and explains, principle by principle, how squash and stretch, anticipation, staging and the rest carry over to three dimensions. He draws on his own short films for examples. There is no mathematics. Animation students will know the principles already and should read for the places where the computer makes one of them harder to apply than it is with a pencil.

14\. Shoemake, K. (1985). Animating rotation with quaternion curves. *ACM SIGGRAPH Computer Graphics*, *19*(3), 245–254. https://doi.org/10.1145/325165.325242

> **10 pp. ACM Digital Library**
>
> Blending two positions is easy. Blending two orientations is not, and Shoemake explains why the obvious method wobbles and how quaternions fix it. The slerp function in your engine comes from here. The first part, on why rotations are awkward, can be read by anyone; the part on smooth curves through many rotations is demanding. Try the Week 12 example of two camera positions with both methods before you begin.

15\. Reynolds, C. W. (1987). Flocks, herds and schools: A distributed behavioral model. *ACM SIGGRAPH Computer Graphics*, *21*(4), 25–34. https://doi.org/10.1145/37402.37406

> **10 pp. ACM Digital Library**
>
> Nobody leads a flock. Reynolds gives each bird three local rules, avoid crowding, match your neighbors, stay near the group, and gets convincing group motion that no one animated. It is readable from end to end and can be turned into a working sketch in an afternoon. Pay attention to how he settles conflicts between the rules, which is where most home-made flocks go wrong. A good choice for anyone planning a simulation piece.

## CC340\_F25\_reading\_responses.csv

[Open the file](inputs/CC340_F25_reading_responses.csv) · CSV table, 5 KB

| student | unit | due | reading | clarity\_1to5 | hours\_spent | recommend | comment |
|---|---|---|---|---|---|---|---|
| S01 | 1 | 2025-09-18 | Bresenham 1965 | 3 | 2.5 | Y |   |
| S02 | 1 | 2025-09-18 | Crow 1977 | 4 | 2.5 | Y | Finally know why my thin lines disappear |
| S03 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 4 | 1.5 | Y | Did not get premultiplied until the table |
| S04 | 1 | 2025-09-18 | Crow 1977 | 4 | 2.0 | Y |   |
| S05 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 4 | 1.5 | Y | THIS IS PHOTOSHOP |
| S06 | 1 | 2025-09-18 | Bresenham 1965 | 3 | 3.0 | Y | Hard to see what the plotter was doing until I drew it |
| S07 | 1 | 2025-09-18 | Bresenham 1965 | 3 | 3.0 | N |   |
| S08 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 4 | 2.5 | Y |   |
| S09 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 5 | 2.0 | Y | Short and I actually understood it |
| S10 | 1 | 2025-09-18 | Bresenham 1965 | 2 | 4.0 | N |   |
| S11 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 5 | 2.0 | Y |   |
| S12 | 1 | 2025-09-18 | Crow 1977 | 4 | 2.5 | Y |   |
| S13 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 5 | 1.0 | Y | used it for my Lab 1 writeup too |
| S14 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 5 | 2.0 | Y |   |
| S15 | 1 | 2025-09-18 | Crow 1977 | 3 | 3.0 | Y |   |
| S16 | 1 | 2025-09-18 | Crow 1977 | 3 | 2.5 | N | Pictures are very dark in the scan |
| S17 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 5 | 2.0 | Y |   |
| S18 | 1 | 2025-09-18 | Porter &amp; Duff 1984 | 4 | 2.5 | Y |   |
| S01 | 2 | 2025-10-09 | Catmull &amp; Clark 1978 | 2 | 4.0 | N | Needed the lecture first |
| S02 | 2 | 2025-10-09 | Hoppe 1996 | 4 | 2.5 | Y | energy function part is a lot |
| S03 | 2 | 2025-10-09 | Catmull &amp; Clark 1978 | 3 | 3.0 | Y | great idea, rough read |
| S04 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 4 | 2.0 | Y | Table made it click |
| S05 | 2 | 2025-10-09 | Hoppe 1996 | 3 | 3.5 | N |   |
| S06 | 2 | 2025-10-09 | Catmull &amp; Clark 1978 | 3 | 2.5 | Y |   |
| S07 | 2 | 2025-10-09 | Catmull &amp; Clark 1978 | 2 | 3.0 | N |   |
| S08 | 2 | 2025-10-09 | Catmull &amp; Clark 1978 | 2 | 3.5 | N | Skipped to the rules like it said to. First half lost me |
| S09 | 2 | 2025-10-09 | Hoppe 1996 | 3 | 3.0 | Y |   |
| S10 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 4 | 2.0 | Y | Good for people who are not math people |
| S11 | 2 | 2025-10-09 | Hoppe 1996 | 3 | 2.5 | Y | Cool that it runs backwards |
| S12 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 5 | 1.5 | Y |   |
| S13 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 5 | 1.0 | Y |   |
| S14 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 4 | 2.0 | Y | The scans of the head are amazing |
| S15 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 5 | 1.5 | Y |   |
| S16 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 5 | 1.5 | Y |   |
| S17 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 4 | 1.5 | Y | Best one so far |
| S18 | 2 | 2025-10-09 | Lorensen &amp; Cline 1987 | 4 | 1.5 | Y |   |
| S01 | 3 | 2025-10-30 | Phong 1975 | 4 | 1.5 | Y |   |
| S02 | 3 | 2025-10-30 | Phong 1975 | 4 | 2.0 | Y | wish it had more pictures |
| S03 | 3 | 2025-10-30 | Heckbert 1986 | 4 | 2.0 | Y | long but a good overview |
| S04 | 3 | 2025-10-30 | Phong 1975 | 4 | 2.5 | Y | He just says it looks right!! respect |
| S05 | 3 | 2025-10-30 | Heckbert 1986 | 3 | 2.5 | N |   |
| S06 | 3 | 2025-10-30 | Gouraud 1971 | 3 | 2.5 | N |   |
| S07 | 3 | 2025-10-30 | Phong 1975 | 4 | 1.5 | Y | Same formula as my shader, weird to see it in 1975 |
| S08 | 3 | 2025-10-30 | Heckbert 1986 | 3 | 3.0 | N |   |
| S09 | 3 | 2025-10-30 | Gouraud 1971 | 3 | 3.5 | Y |   |
| S10 | 3 | 2025-10-30 | Heckbert 1986 | 4 | 2.0 | Y | filtering half is tough |
| S11 | 3 | 2025-10-30 | Phong 1975 | 4 | 2.5 | Y |   |
| S12 | 3 | 2025-10-30 | Phong 1975 | 4 | 2.5 | Y |   |
| S13 | 3 | 2025-10-30 | Phong 1975 | 5 | 1.5 | Y | short |
| S14 | 3 | 2025-10-30 | Gouraud 1971 | 4 | 1.5 | Y | ok but Phong covers it |
| S15 | 3 | 2025-10-30 | Phong 1975 | 5 | 1.5 | Y |   |
| S16 | 3 | 2025-10-30 | Phong 1975 | 5 | 2.0 | Y |   |
| S17 | 3 | 2025-10-30 | Phong 1975 | 4 | 2.0 | Y |   |
| S18 | 3 | 2025-10-30 | Phong 1975 | 3 | 3.0 | Y |   |
| S01 | 4 | 2025-11-13 | Whitted 1980 | 4 | 2.0 | Y | Lab 4 made sense after this |
| S02 | 4 | 2025-11-13 | Glassner 1984 | 4 | 1.5 | Y | sped up my tracer |
| S03 | 4 | 2025-11-13 | Whitted 1980 | 3 | 3.5 | Y |   |
| S04 | 4 | 2025-11-13 | Whitted 1980 | 5 | 2.0 | Y |   |
| S05 | 4 | 2025-11-13 | Whitted 1980 | 4 | 2.0 | Y |   |

… (31 more rows in the original file)

## CC340\_F26\_course\_outline.docx

[Open the file](inputs/CC340_F26_course_outline.docx) · Word document, 39 KB

Course outline, Fall 2026 \| Stone Arch College of Art and Design, Creative Computing  
Tuesday and Thursday, 1:00-2:50 pm, Room 214 \| 4 credits \| Section cap 24 (full, August 3)  
Instructor: Soo-ah Freeman

#### The course

How pictures are made by computation: turning geometry into pixels, shading them, tracing light, making things move, and building new images from old ones. Students write a small renderer over the term in C++ and GLSL and use it for a final piece. The fall 2026 version has six units in place of five. The new Unit 6 covers image-based, painterly and learned pictures.

#### Who takes it

Third-year Creative Computing majors, plus animation and illustration students with the prerequisites. Everyone has had CC 215 Animation Fundamentals, CC 220 Programming II and MA 120 Vectors and Matrices. Calculus is not required and most have not had it. About half have used a neural network tool; almost none have built one.

Textbook: Marschner and Shirley, Fundamentals of Computer Graphics, 5th ed. (library e-book, unlimited users).

#### Units

[TABLE]

Labor Day, Monday, September 7, and Thanksgiving, November 26-27: no classes. Week 15 (December 7-11) is final project critique, with no reading.

#### Outside reading

For each unit, each student picks one item from that unit's section of the outside reading bibliography, reads it outside class, and writes a response of about 500 words: what problem the authors set out to solve, how they solved it, and what still shows up in the tools the student uses. Responses are due at the start of class on the date in the table. Students who picked the same item sit together for the first 25 minutes that day. Six responses make up 15 percent of the course grade.

The bibliography goes up on the course page on the first day of class.

## CC340\_access\_check\_2026-08-06.xlsx

[Open the file](inputs/CC340_access_check_2026-08-06.xlsx) · Excel workbook, 15 KB

**Sheet: Access check**

| CC 340 candidate readings: access check |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prepared by Paul Gordon, Electronic Resources, for Creative Computing. Checked August 5-6, 2026, from off campus with a student login. |   |   |   |   |   |   |   |   |
| Key in .bib | First author | Year | Title | Length (pp.) | Access | Link or location | Note | Checked |
| rtr4 | Akenine-Möller | 2018 | Real-Time Rendering (4th ed.) | whole book | LIC-1 | https://library.stonearchcollege.edu/ebooks | Taylor &amp; Francis e-book, one user at a time; no chapter download | 2026-08-05 |
| 10.1145/280814.280821 | Baraff | 1998 | Large steps in cloth simulation | 12 | OPEN | https://doi.org/10.1145/280814.280821 |   | 2026-08-05 |
| 10.1145/1531326.1531330 | Barnes | 2009 | PatchMatch: A randomized correspondence algorithm for structural image editing | 11 | OPEN | https://doi.org/10.1145/1531326.1531330 |   | 2026-08-05 |
| bitterli\_spatiotemporal\_2020 | Bitterli | 2020 | Spatiotemporal reservoir resampling for real-time ray tracing with dynamic direct lighting | 17 | OPEN | https://doi.org/10.1145/3386569.3392481 |   | 2026-08-05 |
| 10.1145/360349.360353 | Blinn | 1976 | Texture and reflection in computer generated images | 6 | OPEN | https://doi.org/10.1145/360349.360353 |   | 2026-08-05 |
| blinn77 | Blinn | 1977 | Models of light reflection for computer synthesized pictures | 7 | OPEN | https://doi.org/10.1145/563858.563893 |   | 2026-08-05 |
| blinn\_wrinkled\_1978 | Blinn | 1978 | Simulation of wrinkled surfaces | 7 | OPEN | https://doi.org/10.1145/965139.507101 |   | 2026-08-05 |
| bresenham65 | Bresenham | 1965 | Algorithm for computer control of a digital plotter | 6 | ILL | https://doi.org/10.1147/sj.41.0025 | IBM journals are hosted on Xplore; went with the IEEE cancellation | 2026-08-05 |
| buck04brook | Buck | 2004 | Brook for GPUs: Stream computing on graphics hardware | 10 | OPEN | https://doi.org/10.1145/1015706.1015800 |   | 2026-08-05 |
| burley\_physically\_2012 | Burley | 2012 | Physically-based shading at Disney | 10 | OPEN | https://blog.selfshadow.com/publications/s2012-shading-course/ | Full notes are open at the link. Sections 5-6 also posted on our e-reserve page as one PDF, 10 pp.; pp. count is for those | 2026-08-05 |
| 10.1145/964965.808585 | Carpenter | 1984 | The A-buffer, an antialiased hidden surface method | 6 | OPEN | https://doi.org/10.1145/964965.808585 |   | 2026-08-05 |
| catmull\_subdivision\_1974 | Catmull | 1974 | A subdivision algorithm for computer display of curved surfaces | 84 | OPEN | https://collections.lib.utah.edu/ | Full thesis only, approx. 84 pp. No excerpt made | 2026-08-05 |
| catmull-clark | Catmull | 1978 | Recursively generated B-spline surfaces on arbitrary topological meshes | 6 | ERES | https://library.stonearchcollege.edu/reserves/cc340 | Elsevier title, not subscribed. Scan cleared for Fall 2026 | 2026-08-05 |
| christensen\_path\_2016 | Christensen | 2016 | The path to path-traced movies | 73 | ILL | https://doi.org/10.1561/0600000073 | Publisher package not held | 2026-08-05 |
| 10.1145/3182162 | Christensen | 2018 | RenderMan: An advanced path-tracing architecture for movie rendering | 21 | OPEN | https://doi.org/10.1145/3182162 |   | 2026-08-05 |
| 10.1145/357290.357293 | Cook | 1982 | A reflectance model for computer graphics | 18 | OPEN | https://doi.org/10.1145/357290.357293 |   | 2026-08-05 |
| 10.1145/964965.808590 | Cook | 1984 | Distributed ray tracing | 9 | OPEN | https://doi.org/10.1145/964965.808590 |   | 2026-08-05 |
| 10.1145/964965.808602 | Cook | 1984 | Shade trees | 9 | OPEN | https://doi.org/10.1145/964965.808602 |   | 2026-08-05 |
| 10.1145/37402.37414 | Cook | 1987 | The Reyes image rendering architecture | 8 | OPEN | https://doi.org/10.1145/37402.37414 |   | 2026-08-05 |
| 10.1145/359863.359869 | Crow | 1977 | The aliasing problem in computer-generated shaded images | 7 | OPEN | https://doi.org/10.1145/359863.359869 |   | 2026-08-05 |
| 10.1145/258734.258884 | Debevec | 1997 | Recovering high dynamic range radiance maps from photographs | 10 | OPEN | https://doi.org/10.1145/258734.258884 |   | 2026-08-05 |
| debevec98 | Debevec | 1998 | Rendering synthetic objects into real scenes: Bridging traditional and image-based graphics with global illumination and high dynamic range photography | 10 | OPEN | https://doi.org/10.1145/280814.280864 |   | 2026-08-05 |
| DKT98 | DeRose | 1998 | Subdivision surfaces in character animation | 10 | OPEN | https://doi.org/10.1145/280814.280826 |   | 2026-08-05 |
| ebert\_texturing\_2003 | Ebert | 2003 | Texturing and Modeling: A Procedural Approach (3rd ed.) | whole book | PRINT | Stacks, T385 | One copy, circulating | 2026-08-05 |
| efros\_texture\_1999 | Efros | 1999 | Texture synthesis by non-parametric sampling | 6 | ILL | https://doi.org/10.1109/ICCV.1999.790383 | IEEE cancellation | 2026-08-05 |
| 10.1145/3182161 | Fascione | 2018 | Manuka: A batch-shading architecture for spectral path tracing in movie production | 18 | OPEN | https://doi.org/10.1145/3182161 |   | 2026-08-05 |
| 10.1145/358523.358553 | Fournier | 1982 | Computer rendering of stochastic models | 14 | OPEN | https://doi.org/10.1145/358523.358553 |   | 2026-08-05 |
| FKN80 | Fuchs | 1980 | On visible surface generation by a priori tree structures | 10 | OPEN | https://doi.org/10.1145/965105.807481 |   | 2026-08-05 |
| gaboury\_image\_2021 | Gaboury | 2021 | Image Objects: An Archaeology of Computer Graphics | whole book | PRINT | Library desk | One copy, 2-hour desk reserve | 2026-08-05 |
| 10.1145/258734.258849 | Garland | 1997 | Surface simplification using quadric error metrics | 8 | OPEN | https://doi.org/10.1145/258734.258849 |   | 2026-08-05 |
| gatys\_image\_2016 | Gatys | 2016 | Image style transfer using convolutional neural networks | 10 | OPEN | https://openaccess.thecvf.com/content\_cvpr\_2016/html/Gatys\_Image\_Style\_Transfer\_CVPR\_2016\_paper.html | Not on Xplore for us, but free at openaccess.thecvf.com | 2026-08-05 |
| glassner84 | Glassner | 1984 | Space subdivision for fast ray tracing | 8 | ILL | https://doi.org/10.1109/MCG.1984.6429331 | IEEE cancellation | 2026-08-05 |
| 10.1145/280814.280950 | Gooch | 1998 | A non-photorealistic lighting model for automatic technical illustration | 6 | OPEN | https://doi.org/10.1145/280814.280950 |   | 2026-08-05 |
| 10.1145/964965.808601 | Goral | 1984 | Modeling the interaction of light between diffuse surfaces | 10 | OPEN | https://doi.org/10.1145/964965.808601 |   | 2026-08-05 |
| gouraud71 | Gouraud | 1971 | Continuous shading of curved surfaces | 7 | ILL | https://doi.org/10.1109/T-C.1971.223313 | IEEE cancellation | 2026-08-05 |
| haeberli90 | Haeberli | 1990 | Paint by numbers: Abstract image representations | 8 | OPEN | https://doi.org/10.1145/97880.97902 |   | 2026-08-05 |
| haines\_ray\_2019 | Haines | 2019 | Ray tracing terminology | 8 | OPEN | https://doi.org/10.1007/978-1-4842-4427-2\_1 | Open access book (Springer/Apress); chapter downloads on its own | 2026-08-05 |
| 10.1145/3306346.3322959 | Hanocka | 2019 | MeshCNN: A network with an edge | 12 | OPEN | https://doi.org/10.1145/3306346.3322959 |   | 2026-08-05 |
| heckbert\_survey\_1986 | Heckbert | 1986 | Survey of texture mapping | 12 | ILL | https://doi.org/10.1109/MCG.1986.276672 | IEEE cancellation | 2026-08-05 |
| heitz\_understanding\_2014 | Heitz | 2014 | Understanding the masking-shadowing function in microfacet-based BRDFs | 60 | OPEN | http://jcgt.org/published/0003/02/03/ |   | 2026-08-05 |
| 10.1145/2897824.2925895 | Heitz | 2016 | Real-time polygonal-light shading with linearly transformed cosines | 8 | OPEN | https://doi.org/10.1145/2897824.2925895 |   | 2026-08-05 |
| hertzmann98 | Hertzmann | 1998 | Painterly rendering with curved brush strokes of multiple sizes | 8 | OPEN | https://doi.org/10.1145/280814.280951 |   | 2026-08-05 |
| holden\_phase-functioned\_2017 | Holden | 2017 | Phase-functioned neural networks for character control | 13 | OPEN | https://doi.org/10.1145/3072959.3073663 |   | 2026-08-05 |
| hoppe96 | Hoppe | 1996 | Progressive meshes | 10 | OPEN | https://doi.org/10.1145/237170.237216 |   | 2026-08-05 |
| jakob\_instant\_2015 | Jakob | 2015 | Instant field-aligned meshes | 15 | OPEN | https://doi.org/10.1145/2816795.2818078 |   | 2026-08-05 |
| 10.1145/383259.383319 | Jensen | 2001 | A practical model for subsurface light transport | 8 | OPEN | https://doi.org/10.1145/383259.383319 |   | 2026-08-05 |
| kajiya86 | Kajiya | 1986 | The rendering equation | 8 | OPEN | https://doi.org/10.1145/15886.15902 |   | 2026-08-05 |
| karis\_real\_2013 | Karis | 2013 | Real shading in Unreal Engine 4 | 20 | OPEN | https://blog.selfshadow.com/publications/s2013-shading-course/ | Approx. 20 pp. No excerpt made | 2026-08-05 |
| 10.1145/2487228.2487237 | Kazhdan | 2013 | Screened Poisson surface reconstruction | 13 | OPEN | https://doi.org/10.1145/2487228.2487237 |   | 2026-08-05 |
| 10.1145/3592433 | Kerbl | 2023 | 3D Gaussian splatting for real-time radiance field rendering | 14 | OPEN | https://doi.org/10.1145/3592433 |   | 2026-08-05 |
| lagae\_survey\_2010 | Lagae | 2010 | A survey of procedural noise functions | 22 | LIC | https://doi.org/10.1111/j.1467-8659.2010.01827.x | Wiley package | 2026-08-06 |
| 10.1145/2018323.2018337 | Laine | 2011 | High-performance software rasterization on GPUs | 10 | OPEN | https://doi.org/10.1145/2018323.2018337 |   | 2026-08-06 |
| lasseter87 | Lasseter | 1987 | Principles of traditional animation applied to 3D computer animation | 10 | OPEN | https://doi.org/10.1145/37402.37407 |   | 2026-08-06 |
| 10.1145/237170.237199 | Levoy | 1996 | Light field rendering | 12 | OPEN | https://doi.org/10.1145/237170.237199 |   | 2026-08-06 |
| 10.1145/383259.383274 | Lindholm | 2001 | A user-programmable vertex engine | 10 | OPEN | https://doi.org/10.1145/383259.383274 |   | 2026-08-06 |
| 10.1145/2816795.2818013 | Loper | 2015 | SMPL: A skinned multi-person linear model | 16 | OPEN | https://doi.org/10.1145/2816795.2818013 |   | 2026-08-06 |
| 10.1145/37402.37422 | Lorensen | 1987 | Marching cubes: A high resolution 3D surface construction algorithm | 7 | OPEN | https://doi.org/10.1145/37402.37422 |   | 2026-08-06 |

… (38 more rows in the original file)

**Sheet: Codes**

| Code | What it means for a student |
|---|---|
| OPEN | Free to anyone, no login. All of the ACM Digital Library is in this group; ACM went fully open access in January 2026. |
| LIC | We license it. College login, any number of readers at once, PDF download. |
| ERES | Scan on our e-reserve page. College login, any number of readers, cleared for the term shown. |
| LIC-1 | We license it, but for one reader at a time. |
| PRINT | Paper copy only. |
| ILL | Not held. Interlibrary loan, one request per student, 3 to 10 working days. |
| IEEE | Our IEEE Xplore subscription ended June 30, 2026 and was not renewed. Items that were on Xplore are now ILL unless the authors or the conference post a free copy. |
| Length | Page count of the PDF a student would open, references included. Where the note names an excerpt, the count is for the excerpt. |
| Keys | One row per work. Three works are in the .bib twice; the second key is in the note. |

## Outside\_Reading\_Guide\_2026-06.pdf

[Open the file](inputs/Outside_Reading_Guide_2026-06.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Stone Arch College of Art and Design  |  Creative Computing
1
Outside Reading Bibliographies
Creative Computing department guide. Revised June 2026 (adds reading levels and the .bib file).
1. What goes on a list
1. Four items per unit, no more and no fewer. Students choose one.
2. Every item can be opened free, from off campus, by the whole section in the same week.
Interlibrary loan, print reserve and single-user e-books do not meet this.
3. An assigned reading is 18 pages or less, references included. A book or a longer paper may go on
as an excerpt if the entry names the sections and they fit the limit.
4. Nothing students are assigned in another Creative Computing course, and nothing from the course
textbook.
5. Each unit has at least one Level 1 item and at most one Level 3 item.
2. Reading levels
Rate the assigned pages for a student who meets the course prerequisites and has been to the unit's
lectures.
Level 1
Can be read cold. Little or no mathematics beyond arithmetic, coordinates and simple
vectors.
Level 2
Uses the vectors, matrices or programming of the prerequisites throughout, or leans on ideas
from the unit's lectures.
Level 3
Depends on material beyond the prerequisites, such as calculus, probability or how neural
networks are trained. The annotation says which parts to read closely and which to skim.
3. What the document looks like
Open with a note to students, half a page at most: how to choose, what the levels mean, how to get at
the readings. Then one section per unit, headed with the unit title, the weeks and the response due
date. Within a unit, put the easiest item first. Number the entries straight through. Each entry has three
parts:
•
Reference, in the style of section 4.
•
Reading line: level, pages assigned (and which sections, for an excerpt), and where to open it.
•
Annotation, 60 to 90 words, written to the student: what the authors did, how it bears on this unit's
lectures or lab, and what to have ready or watch for. Write it fresh. Publisher abstracts and our own
library notes are not annotations.
4. References
APA, 7th edition, with sentence-case titles, journal names in full and a DOI as a link. Give a stable URL
if there is no DOI. SIGGRAPH papers moved around over the years, and exports disagree about where
they appeared. We cite them this way:
1977 to 1992, as a journal
Kay, T. L., & Kajiya, J. T. (1986). Ray tracing complex scenes. ACM SIGGRAPH Computer Graphics,
20(4), 269–278. https://doi.org/10.1145/15886.15916

--- page 2 of 2 ---
Stone Arch College of Art and Design  |  Creative Computing
2
1993 to 2001, as proceedings
Veach, E., & Guibas, L. J. (1995). Optimally combining sampling techniques for Monte Carlo rendering. In
Proceedings of the 22nd Annual Conference on Computer Graphics and Interactive Techniques
(SIGGRAPH '95) (pp. 419–428). ACM. https://doi.org/10.1145/218380.218498
2002 on, as ACM Transactions on Graphics, with an article number where there is one
Museth, K. (2013). VDB: High-resolution sparse volumes with dynamic topology. ACM Transactions on
Graphics, 32(3), Article 27. https://doi.org/10.1145/2487228.2487235
For an excerpt, cite the whole work and name the sections on the reading line.
5. The .bib file
Send a BibTeX file with the same items as the document and nothing else. The library loads it into
course reserves. Keep the keys from the shared library, one record per work. Spell out journal and
proceedings names, match the facts in the document, and fill in the DOI or URL. Set keywords to the
unit (unit1, unit2 and so on) and leave out our annote notes.
```

## RE\_CC340\_outside\_reading\_overlap.eml

[Open the file](inputs/RE_CC340_outside_reading_overlap.eml) · email, 2 KB

```
From: Carlos Castillo <carlos.castillo@stonearchcollege.edu>
To: Tamika Brooks <tamika.brooks@stonearchcollege.edu>, Soo-ah Freeman <sooah.freeman@stonearchcollege.edu>
Cc: Lorraine Dixon <lorraine.dixon@stonearchcollege.edu>
Date: Fri, 07 Aug 2026 09:14:22 -0500
Subject: Re: CC 340 outside reading: what is already taken

Soo-ah,

Two from me.

CC 215: everyone reads Lasseter 87 in week 4. They were reading it a second time in 340 last fall and told me so. Please drop it.

CC 345: we open in January with Witkin and Kass, Spacetime constraints, so that one is mine too. I also pick up straight from flocks and particles, so I would like at least one of those on your motion unit. Reynolds or Reeves, either is good. Both is also good.

Nothing else on my side overlaps.

Carlos

On Thu, Aug 6, 2026 at 4:51 PM Tamika Brooks <tamika.brooks@stonearchcollege.edu> wrote:
> Soo-ah, Carlos,
>
> Lorraine asked us to say what we assign so 340 stays off it. CC 440 in
> spring, every student reads all of these:
>
>   Kajiya 1986, The rendering equation
>   Veach and Guibas 1997, Metropolis light transport
>   Jensen et al. 2001, subsurface light transport
>   Walter et al. 2007, the GGX paper
>   Heitz 2014, masking-shadowing
>
> I know Kajiya was on the 340 list last fall. It works better once they
> have had the statistics in 440. Anything else on ray tracing or
> materials is fair game and I would be glad if they arrived having read
> Whitted or Cook.
>
> Tamika
```

## graphics\_shared\_library.bib

[Open the file](inputs/graphics_shared_library.bib) · BIB file, 42 KB

```
% Creative Computing shared graphics library (CC 340 / CC 345 / CC 440)
% Add things at will. Put a line in annote with your initials if you have read it.
% MA = Miguel, TB = Tamika, CC = Carlos, SF = Soo-ah
% last export 2026-08-04

@article{10.1145/1778765.1778803,
author = {Parker, Steven G. and Bigler, James and Dietrich, Andreas and Friedrich, Heiko and Hoberock, Jared and Luebke, David and McAllister, David and McGuire, Morgan and Morley, Keith and Robison, Austin and Stich, Martin},
title = {OptiX: A General Purpose Ray Tracing Engine},
journal = {ACM Transactions on Graphics},
volume = {29},
number = {4},
articleno = {66},
numpages = {13},
year = {2010},
doi = {10.1145/1778765.1778803},
url = {https://doi.org/10.1145/1778765.1778803},
annote = {Ray tracing as a programmable pipeline: ray generation, hit, miss programs. Maps straight onto today's ray tracing APIs.}
}

@Article{porterduff84,
  author   = {Porter, T. and Duff, T.},
  title    = {Compositing digital images},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {18},
  number   = {3},
  pages    = {253--259},
  year     = {1984},
  keywords = {compositing, alpha},
  annote   = {Alpha channel, premultiplied color, OVER and the other operators. Anyone who has used Photoshop layers gets it. MA} }

@inproceedings{efros_texture_1999,
	author = {Efros, Alexei A. and Leung, Thomas K.},
	title = {Texture synthesis by non-parametric sampling},
	booktitle = {Proceedings of the Seventh IEEE International Conference on Computer Vision},
	pages = {1033--1038},
	year = {1999},
	publisher = {IEEE},
	doi = {10.1109/ICCV.1999.790383},
	keywords = {texture synthesis},
	annote = {Grow a texture one pixel at a time by matching neighborhoods.},
}

@article{bitterli_spatiotemporal_2020,
	author = {Bitterli, Benedikt and Wyman, Chris and Pharr, Matt and Shirley, Peter and Lefohn, Aaron and Jarosz, Wojciech},
	title = {Spatiotemporal reservoir resampling for real-time ray tracing with dynamic direct lighting},
	journal = {ACM Transactions on Graphics},
	volume = {39},
	number = {4},
	pages = {Article 148},
	year = {2020},
	doi = {10.1145/3386569.3392481},
	keywords = {ray tracing, real-time, Monte Carlo},
	annote = {ReSTIR. Millions of lights at a few rays per pixel by reusing neighbors' samples. Estimator math all the way through.},
}

@book{marschner_fundamentals_2021,
	author = {Marschner, Steve and Shirley, Peter},
	title = {Fundamentals of Computer Graphics},
	publisher = {CRC Press},
	edition = {5},
	isbn = {978-0-367-50503-5},
	year = {2021},
	keywords = {textbook},
	annote = {340 textbook.},
}

@article{heitz_understanding_2014,
	author = {Heitz, Eric},
	title = {Understanding the masking-shadowing function in microfacet-based {BRDF}s},
	journal = {Journal of Computer Graphics Techniques},
	volume = {3},
	number = {2},
	pages = {48--107},
	year = {2014},
	url = {http://jcgt.org/published/0003/02/03/},
	keywords = {BRDF, microfacet},
	annote = {Derives the Smith G term properly. Long. TB},
}

@Article{haeberli90,
  author   = {Haeberli, P.},
  title    = {Paint by numbers: Abstract image representations},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {24},
  number   = {4},
  pages    = {207--214},
  year     = {1990},
  keywords = {NPR, painting},
  annote   = {Click on a photo, get brush strokes. Interactive painting filters; hardly any math. SF} }

@article{muller_instant_2022,
	author = {M{\"u}ller, Thomas and Evans, Alex and Schied, Christoph and Keller, Alexander},
	title = {Instant neural graphics primitives with a multiresolution hash encoding},
	journal = {ACM Transactions on Graphics},
	volume = {41},
	number = {4},
	pages = {Article 102},
	year = {2022},
	doi = {10.1145/3528223.3530127},
	keywords = {NeRF, GPU, learning},
	annote = {Trainable hash tables bring NeRF training down to seconds or minutes. Read NeRF first.},
}

@article{lagae_survey_2010,
	author = {Lagae, Ares and Lefebvre, Sylvain and Cook, Rob and DeRose, Tony and Drettakis, George and Ebert, David S. and Lewis, J. P. and Perlin, Ken and Zwicker, Matthias},
	title = {A survey of procedural noise functions},
	journal = {Computer Graphics Forum},
	volume = {29},
	number = {8},
	pages = {2579--2600},
	year = {2010},
	doi = {10.1111/j.1467-8659.2010.01827.x},
	keywords = {procedural, noise, survey},
	annote = {Compares noise functions; power spectrum used throughout.},
}

@inproceedings{10.1145/258734.258849,
author = {Garland, Michael and Heckbert, Paul S.},
title = {Surface Simplification using Quadric Error Metrics},
booktitle = {Proceedings of the 24th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '97)},
pages = {209--216},
year = {1997},
publisher = {Association for Computing Machinery},
doi = {10.1145/258734.258849},
url = {https://doi.org/10.1145/258734.258849},
annote = {Pair contraction driven by a 4x4 error matrix per vertex. The decimate button. Matrix algebra only.}
}

@article{10.1145/566654.566636,
author = {Perlin, Ken},
title = {Improving Noise},
journal = {ACM Transactions on Graphics},
volume = {21},
number = {3},
pages = {681--682},
year = {2002},
doi = {10.1145/566654.566636},
url = {https://doi.org/10.1145/566654.566636},
annote = {Two-page fix to the 1985 noise: smoother fade curve, better gradients.}
}

@incollection{haines_ray_2019,
	author = {Haines, Eric and Shirley, Peter},
	title = {Ray tracing terminology},
	booktitle = {Ray Tracing Gems},
	editor = {Haines, Eric and Akenine-M{\"o}ller, Tomas},
	publisher = {Apress},
	pages = {7--14},
	year = {2019},
	doi = {10.1007/978-1-4842-4427-2_1},
	keywords = {ray tracing, introduction},
	annote = {Chapter 1. Defines casting, tracing, primary/shadow rays, path tracing in plain words. Eds. E. Haines and T. Akenine-M{\"o}ller, Apress. SF},
}

@article{10.1145/3182161,
author = {Fascione, Luca and Hanika, Johannes and Leone, Mark and Droske, Marc and Schwarzhaupt, Jorge and Davidovi{\v{c}}, Tom{\'a}{\v{s}} and Weidlich, Andrea and Meng, Johannes},
title = {Manuka: A Batch-shading Architecture for Spectral Path Tracing in Movie Production},
journal = {ACM Transactions on Graphics},
volume = {37},
number = {3},
articleno = {31},
numpages = {18},
year = {2018},
doi = {10.1145/3182161},
url = {https://doi.org/10.1145/3182161},
annote = {Weta's renderer. Shades before it traces. Assumes path tracing.}
}

@article{10.1145/964965.808590,
author = {Cook, Robert L. and Porter, Thomas and Carpenter, Loren},
title = {Distributed Ray Tracing},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {18},
number = {3},
pages = {137--145},
year = {1984},
doi = {10.1145/964965.808590},
url = {https://doi.org/10.1145/964965.808590},
annote = {One idea, spread the rays, gives soft shadows, gloss, depth of field and motion blur. Pool ball picture.}
}

@article{10.1145/2077341.2077347,
author = {Nie{\ss}ner, Matthias and Loop, Charles and Meyer, Mark and DeRose, Tony},
title = {Feature-adaptive GPU Rendering of Catmull-Clark Subdivision Surfaces},
journal = {ACM Transactions on Graphics},
volume = {31},
number = {1},
articleno = {6},
numpages = {11},
year = {2012},
doi = {10.1145/2077341.2077347},
url = {https://doi.org/10.1145/2077341.2077347},
annote = {Subdivide only near creases and odd vertices, draw the rest as bicubic patches with hardware tessellation.}
}

@inproceedings{gatys_image_2016,
	author = {Gatys, Leon A. and Ecker, Alexander S. and Bethge, Matthias},
	title = {Image style transfer using convolutional neural networks},
	booktitle = {Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)},
	pages = {2414--2423},
	year = {2016},
	publisher = {IEEE},
	doi = {10.1109/CVPR.2016.265},
	keywords = {style transfer, learning},
	annote = {Content from one picture, style statistics from another, optimize a third. Gram matrices. Starts arguments. SF},
}

@article{10.1145/37402.37406,
author = {Reynolds, Craig W.},
title = {Flocks, Herds and Schools: A Distributed Behavioral Model},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {21},
number = {4},
pages = {25--34},
year = {1987},
doi = {10.1145/37402.37406},
url = {https://doi.org/10.1145/37402.37406}
}

@article{10.1145/2816795.2818013,
author = {Loper, Matthew and Mahmood, Naureen and Romero, Javier and Pons-Moll, Gerard and Black, Michael J.},
title = {SMPL: A Skinned Multi-person Linear Model},
journal = {ACM Transactions on Graphics},
volume = {34},
number = {6},
articleno = {248},
numpages = {16},
year = {2015},
doi = {10.1145/2816795.2818013},
url = {https://doi.org/10.1145/2816795.2818013},
annote = {Body shape and pose as linear blendshapes plus skinning, learned from scans. Worth asking whose bodies were scanned.}
}

@Article{SSS74,
  author   = {Sutherland, I. E. and Sproull, R. F. and Schumacker, R. A.},
  title    = {A characterization of ten hidden-surface algorithms},
  journal  = {ACM Comput. Surv.},
  volume   = {6},
  number   = {1},
  pages    = {1--55},
  year     = {1974},
  keywords = {visibility, survey},
  annote   = {The survey of hidden-surface methods up to 1974, organized by where each one sorts. Dismisses the z-buffer on memory cost. TB} }

@misc{karis_real_2013,
	author = {Karis, Brian},
	title = {Real shading in {Unreal Engine} 4},
	howpublished = {ACM SIGGRAPH 2013 Courses: Physically Based Shading in Theory and Practice},
	year = {2013},
	url = {https://blog.selfshadow.com/publications/s2013-shading-course/},
	keywords = {BRDF, real-time, games},
	annote = {How UE4 made the Disney model fast enough: split-sum image-based lighting. HLSL listings, importance sampling.},
}

@inproceedings{mildenhall_nerf_2020,
	author = {Mildenhall, Ben and Srinivasan, Pratul P. and Tancik, Matthew and Barron, Jonathan T. and Ramamoorthi, Ravi and Ng, Ren},
	title = {{NeRF}: Representing scenes as neural radiance fields for view synthesis},
	booktitle = {Computer Vision -- ECCV 2020},
	pages = {405--421},
	year = {2020},
	publisher = {Springer},
	doi = {10.1007/978-3-030-58452-8_24},
	keywords = {NeRF, view synthesis},
	annote = {Conference version. Shorter reprint in CACM.},
}

@inproceedings{10.1145/237170.237267,
author = {Worley, Steven},
title = {A Cellular Texture Basis Function},
booktitle = {Proceedings of the 23rd Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '96)},
pages = {291--294},
year = {1996},
publisher = {Association for Computing Machinery},
doi = {10.1145/237170.237267},
url = {https://doi.org/10.1145/237170.237267},
annote = {Distance to nearest random points gives stone, scales, cells. Four pages and very visual.}
}

@article{10.1145/2601097.2601152,
author = {Macklin, Miles and M{\"u}ller, Matthias and Chentanez, Nuttapong and Kim, Tae-Yong},
title = {Unified Particle Physics for Real-time Applications},
journal = {ACM Transactions on Graphics},
volume = {33},
number = {4},
articleno = {153},
numpages = {12},
year = {2014},
doi = {10.1145/2601097.2601152},
url = {https://doi.org/10.1145/2601097.2601152},
annote = {NVIDIA FleX. Cloth, fluid, rigid and soft bodies all as particles joined by constraints, on the GPU.}
}

@article{10.1145/1531326.1531330,
author = {Barnes, Connelly and Shechtman, Eli and Finkelstein, Adam and Goldman, Dan B},
title = {PatchMatch: A Randomized Correspondence Algorithm for Structural Image Editing},
journal = {ACM Transactions on Graphics},
volume = {28},
number = {3},
articleno = {24},
numpages = {11},
year = {2009},
doi = {10.1145/1531326.1531330},
url = {https://doi.org/10.1145/1531326.1531330},
annote = {Random guesses plus neighbors' good luck. Behind Content-Aware Fill.}
}

@Inproceedings{debevec98,
  author    = {Debevec, P.},
  title     = {Rendering synthetic objects into real scenes: Bridging traditional and image-based graphics with global illumination and high dynamic range photography},
  booktitle = {Proc. SIGGRAPH '98},
  pages     = {189--198},
  year      = {1998},
  keywords  = {image-based lighting, HDR, compositing},
  annote    = {Mirror ball, HDR light probe, differential rendering. How VFX lighting is still done. CC} }

@article{10.1145/37402.37422,
author = {Lorensen, William E. and Cline, Harvey E.},
title = {Marching Cubes: A High Resolution 3D Surface Construction Algorithm},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {21},
number = {4},
pages = {163--169},
year = {1987},
doi = {10.1145/37402.37422},
url = {https://doi.org/10.1145/37402.37422},
annote = {Triangles from volume data by table lookup; CT and MR examples. MA}
}

@article{10.1145/964965.808585,
author = {Carpenter, Loren},
title = {The A-buffer, an Antialiased Hidden Surface Method},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {18},
number = {3},
pages = {103--108},
year = {1984},
doi = {10.1145/964965.808585},
url = {https://doi.org/10.1145/964965.808585},
annote = {Subpixel coverage masks plus fragment lists. Extends the z-buffer to handle edges and transparency. Terse; assumes the z-buffer is familiar.}
}

@inproceedings{10.1145/2018323.2018337,
author = {Laine, Samuli and Karras, Tero},
title = {High-performance Software Rasterization on GPUs},
booktitle = {Proceedings of the ACM SIGGRAPH Symposium on High Performance Graphics (HPG '11)},
pages = {79--88},
year = {2011},
publisher = {Association for Computing Machinery},
doi = {10.1145/2018323.2018337},
url = {https://doi.org/10.1145/2018323.2018337},
annote = {Rebuilds the whole raster pipeline in CUDA and measures it against the hardware. Good picture of binning and tiles; heavy on GPU detail.}
}

@inproceedings{10.1145/383259.383319,
author = {Jensen, Henrik Wann and Marschner, Stephen R. and Levoy, Marc and Hanrahan, Pat},
title = {A Practical Model for Subsurface Light Transport},
booktitle = {Proceedings of the 28th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '01)},
pages = {511--518},
year = {2001},
publisher = {Association for Computing Machinery},
doi = {10.1145/383259.383319},
url = {https://doi.org/10.1145/383259.383319},
annote = {Dipole model; marble, milk, skin. TB}
}

@Article{schlick94,
  author   = {Schlick, C.},
  title    = {An inexpensive BRDF model for physically-based rendering},
  journal  = {Comput. Graph. Forum},
  volume   = {13},
  number   = {3},
  pages    = {233--246},
  year     = {1994},
  keywords = {BRDF, materials},
  annote   = {Source of the Fresnel approximation everybody uses. TB} }

@article{heckbert_survey_1986,
	author = {Heckbert, Paul S.},
	title = {Survey of texture mapping},
	journal = {IEEE Computer Graphics and Applications},
	volume = {6},
	number = {11},
	pages = {56--67},
	year = {1986},
	doi = {10.1109/MCG.1986.276672},
	keywords = {texture, survey},
	annote = {Mapping and filtering, all the methods to 1986. MA},
}

@article{muller_position_2007,
	author = {M{\"u}ller, Matthias and Heidelberger, Bruno and Hennix, Marcus and Ratcliff, John},
	title = {Position based dynamics},
	journal = {Journal of Visual Communication and Image Representation},
	volume = {18},
	number = {2},
	pages = {109--118},
	year = {2007},
	doi = {10.1016/j.jvcir.2007.01.005},
	keywords = {cloth, simulation, games},
	annote = {Move the points directly to satisfy constraints; skip forces. Games use it for cloth.},
}

@inproceedings{10.1145/237170.237199,
author = {Levoy, Marc and Hanrahan, Pat},
title = {Light Field Rendering},
booktitle = {Proceedings of the 23rd Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '96)},
pages = {31--42},
year = {1996},
publisher = {Association for Computing Machinery},
doi = {10.1145/237170.237199},
url = {https://doi.org/10.1145/237170.237199},
annote = {New views by slicing a 4D set of photographs, no geometry.}
}

@article{10.1145/2487228.2487237,
author = {Kazhdan, Michael and Hoppe, Hugues},
title = {Screened Poisson Surface Reconstruction},
journal = {ACM Transactions on Graphics},
volume = {32},
number = {3},
articleno = {29},
numpages = {13},
year = {2013},
doi = {10.1145/2487228.2487237},
url = {https://doi.org/10.1145/2487228.2487237},
annote = {Watertight mesh from oriented scan points. What MeshLab runs. Gradients and a Poisson solve, so real calculus.}
}

@book{ebert_texturing_2003,
	author = {Ebert, David S. and Musgrave, F. Kenton and Peachey, Darwyn and Perlin, Ken and Worley, Steven},
	title = {Texturing and Modeling: A Procedural Approach},
	publisher = {Morgan Kaufmann},
	edition = {3},
	isbn = {978-1-55860-848-1},
	year = {2003},
	keywords = {procedural},
	annote = {The procedural texture book.},
}

@Article{phong75,
  author   = {Phong, B. T.},
  title    = {Illumination for computer generated pictures},
  journal  = {Commun. ACM},
  volume   = {18},
  number   = {6},
  pages    = {311--317},
  year     = {1975},
  keywords = {shading, specular},
  annote   = {Ambient, diffuse, specular; interpolate the normal, not the color. MA} }

@inproceedings{10.1145/383259.383274,
author = {Lindholm, Erik and Kilgard, Mark J. and Moreton, Henry},
title = {A User-programmable Vertex Engine},
booktitle = {Proceedings of the 28th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '01)},
pages = {149--158},
year = {2001},
publisher = {Association for Computing Machinery},
doi = {10.1145/383259.383274},
url = {https://doi.org/10.1145/383259.383274},
annote = {GeForce3 vertex programs; where the fixed pipeline starts to open up.}
}

@Article{FKN80,
  author   = {Fuchs, H. and Kedem, Z. M. and Naylor, B. F.},
  title    = {On visible surface generation by a priori tree structures},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {14},
  number   = {3},
  pages    = {124--133},
  year     = {1980},
  keywords = {visibility, BSP},
  annote   = {BSP trees. Preprocess a static scene once, then walk the tree back to front from any eye point.} }

@article{10.1145/325165.325242,
author = {Shoemake, Ken},
title = {Animating Rotation with Quaternion Curves},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {19},
number = {3},
pages = {245--254},
year = {1985},
doi = {10.1145/325165.325242},
url = {https://doi.org/10.1145/325165.325242},
annote = {Quaternions and slerp, then Bezier curves on the sphere. MA}
}

@article{10.1145/965139.807402,
author = {Williams, Lance},
title = {Casting Curved Shadows on Curved Surfaces},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {12},
number = {3},
pages = {270--274},
year = {1978},
doi = {10.1145/965139.807402},
url = {https://doi.org/10.1145/965139.807402},
annote = {The shadow map: render depth from the light, compare from the eye. Talks about bias and aliasing too. Five pages. TB}
}

@Inproceedings{winkenbach94,
  author    = {Winkenbach, G. and Salesin, D. H.},
  title     = {Computer-generated pen-and-ink illustration},
  booktitle = {Proc. SIGGRAPH '94},
  pages     = {91--100},
  year      = {1994},
  keywords  = {NPR, illustration},
  annote    = {Stroke textures that carry tone and texture at once. Illustration majors like it.} }

@article{10.1145/2897824.2925895,
author = {Heitz, Eric and Dupuy, Jonathan and Hill, Stephen and Neubelt, David},
title = {Real-time Polygonal-light Shading with Linearly Transformed Cosines},
journal = {ACM Transactions on Graphics},
volume = {35},
number = {4},
articleno = {41},
numpages = {8},
year = {2016},
doi = {10.1145/2897824.2925895},
url = {https://doi.org/10.1145/2897824.2925895},
annote = {Area lights in real time: warp the BRDF into a cosine with a 3x3 matrix and integrate in closed form.}
}

@article{10.1145/360349.360353,
author = {Blinn, James F. and Newell, Martin E.},
title = {Texture and Reflection in Computer Generated Images},
journal = {Communications of the ACM},
volume = {19},
number = {10},
pages = {542--547},
year = {1976},
doi = {10.1145/360349.360353},
url = {https://doi.org/10.1145/360349.360353},
annote = {Texture mapping extended, and the first environment maps. The teapot is in it.}
}

@article{owens_gpu_2008,
	author = {Owens, John D. and Houston, Mike and Luebke, David and Green, Simon and Stone, John E. and Phillips, James C.},
	title = {{GPU} computing},
	journal = {Proceedings of the IEEE},
	volume = {96},
	number = {5},
	pages = {879--899},
	year = {2008},
	doi = {10.1109/JPROC.2008.917757},
	keywords = {GPU, survey},
	annote = {Survey: how the graphics pipeline turned into a general parallel processor.},
}

@Article{kajiya86,
  author   = {Kajiya, J. T.},
  title    = {The rendering equation},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {20},
  number   = {4},
  pages    = {143--150},
  year     = {1986},
  keywords = {GI, path tracing},
  annote   = {The integral equation, and path tracing to solve it. TB/MA} }

@Article{bresenham65,
  author   = {Bresenham, J. E.},
  title    = {Algorithm for computer control of a digital plotter},
  journal  = {IBM Systems Journal},
  volume   = {4},
  number   = {1},
  pages    = {25--30},
  year     = {1965},
  keywords = {rasterization, lines},
  annote   = {Integer-only line drawing. The original is about a plotter, not a screen. MA} }

@article{christensen_path_2016,
	author = {Christensen, Per H. and Jarosz, Wojciech},
	title = {The path to path-traced movies},
	journal = {Foundations and Trends in Computer Graphics and Vision},
	volume = {10},
	number = {2},
	pages = {103--175},
	year = {2016},
	doi = {10.1561/0600000073},
	keywords = {path tracing, production, survey},
	annote = {Survey of how film studios moved to path tracing.},
}

@misc{burley_physically_2012,
	author = {Burley, Brent},
	title = {Physically-based shading at {Disney}},
	howpublished = {ACM SIGGRAPH 2012 Courses: Practical Physically-Based Shading in Film and Game Production},
	year = {2012},
	url = {https://blog.selfshadow.com/publications/s2012-shading-course/},
	keywords = {BRDF, materials, production},
	annote = {The "principled" shader: a few 0-1 sliders with artist-facing names. Sections 5-6 (the model, production experience) stand alone; earlier sections are measured-BRDF analysis. SF},
}

@inproceedings{rombach_high-resolution_2022,
	author = {Rombach, Robin and Blattmann, Andreas and Lorenz, Dominik and Esser, Patrick and Ommer, Bj{\"o}rn},
	title = {High-resolution image synthesis with latent diffusion models},
	booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
	pages = {10684--10695},
	year = {2022},
	publisher = {IEEE},
	doi = {10.1109/CVPR52688.2022.01042},
	keywords = {diffusion, generative, learning},
	annote = {The paper under Stable Diffusion: run diffusion in a compressed space, steer with cross-attention. Tough for beginners, everyone asks about it.},
}

@Article{perlin85,
  author  = {Perlin, K.},
  title   = {An image synthesizer},
  journal = {Comput. Graph. (SIGGRAPH)},
  volume  = {19},
  number  = {3},
  pages   = {287--296},
  year    = {1985} }

@article{10.1145/964965.808601,
author = {Goral, Cindy M. and Torrance, Kenneth E. and Greenberg, Donald P. and Battaile, Bennett},
title = {Modeling the Interaction of Light Between Diffuse Surfaces},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {18},
number = {3},
pages = {213--222},
year = {1984},
doi = {10.1145/964965.808601},
url = {https://doi.org/10.1145/964965.808601},
annote = {Radiosity. Color bleeding in a box. Comes down to a linear system; form factors are the harder part.}
}

@article{10.1145/360825.360839,
author = {Phong, Bui Tuong},
title = {Illumination for Computer Generated Pictures},
journal = {Communications of the ACM},
volume = {18},
number = {6},
pages = {311--317},
year = {1975},
doi = {10.1145/360825.360839},
url = {https://doi.org/10.1145/360825.360839}
}

@Article{williams83,
  author   = {Williams, L.},
  title    = {Pyramidal parametrics},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {17},
  number   = {3},
  pages    = {1--11},
  year     = {1983},
  keywords = {texture, filtering},
  annote   = {Mip maps.} }

@article{holden_phase-functioned_2017,
	author = {Holden, Daniel and Komura, Taku and Saito, Jun},
	title = {Phase-functioned neural networks for character control},
	journal = {ACM Transactions on Graphics},
	volume = {36},
	number = {4},
	pages = {Article 42},
	year = {2017},
	doi = {10.1145/3072959.3073663},
	keywords = {animation, learning, games},
	annote = {Network picks the next pose; weights vary with the gait cycle. Video is the hook. Needs a short intro to neural nets.},
}

@article{10.1145/37402.37414,
author = {Cook, Robert L. and Carpenter, Loren and Catmull, Edwin},
title = {The Reyes Image Rendering Architecture},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {21},
number = {4},
pages = {95--102},
year = {1987},
doi = {10.1145/37402.37414},
url = {https://doi.org/10.1145/37402.37414},
annote = {Dice everything into micropolygons, shade, then sample. Basis of the early RenderMan.}
}

@article{10.1145/964965.808602,
author = {Cook, Robert L.},
title = {Shade Trees},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {18},
number = {3},
pages = {223--231},
year = {1984},
doi = {10.1145/964965.808602},
url = {https://doi.org/10.1145/964965.808602},
annote = {Shaders as trees of small operations. Every node editor descends from this. SF}
}

@article{10.1145/3592433,
author = {Kerbl, Bernhard and Kopanas, Georgios and Leimk{\"u}hler, Thomas and Drettakis, George},
title = {3D Gaussian Splatting for Real-time Radiance Field Rendering},
journal = {ACM Transactions on Graphics},
volume = {42},
number = {4},
articleno = {139},
numpages = {14},
year = {2023},
doi = {10.1145/3592433},
url = {https://doi.org/10.1145/3592433},
annote = {Scene as millions of fuzzy ellipsoids, sorted and alpha-blended. Ties back to Porter-Duff and to rasterization. SF}
}

@Article{glassner84,
  author   = {Glassner, A. S.},
  title    = {Space subdivision for fast ray tracing},
  journal  = {IEEE CG\&A},
  volume   = {4},
  number   = {10},
  pages    = {15--22},
  year     = {1984},
  keywords = {ray tracing, acceleration},
  annote   = {Octree to skip empty space. MA} }

@article{jakob_instant_2015,
	author = {Jakob, Wenzel and Tarini, Marco and Panozzo, Daniele and Sorkine-Hornung, Olga},
	title = {Instant field-aligned meshes},
	journal = {ACM Transactions on Graphics},
	volume = {34},
	number = {6},
	pages = {Article 189},
	year = {2015},
	doi = {10.1145/2816795.2818078},
	keywords = {remeshing, quads},
	annote = {Automatic quad remeshing by smoothing orientation and position fields locally. Free tool to go with it; sculpture students use it. SF},
}

@inproceedings{10.1145/258734.258775,
author = {Veach, Eric and Guibas, Leonidas J.},
title = {Metropolis Light Transport},
booktitle = {Proceedings of the 24th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '97)},
pages = {65--76},
year = {1997},
publisher = {Association for Computing Machinery},
doi = {10.1145/258734.258775},
url = {https://doi.org/10.1145/258734.258775},
annote = {Mutate good light paths. TB}
}

@article{mitchell_reconstruction_1988,
	author = {Mitchell, Don P. and Netravali, Arun N.},
	title = {Reconstruction filters in computer graphics},
	journal = {ACM SIGGRAPH Computer Graphics},
	volume = {22},
	number = {4},
	pages = {221--228},
	year = {1988},
	doi = {10.1145/54852.378514},
	keywords = {filtering, sampling},
	annote = {Two-parameter family of cubic filters; blur vs ringing judged by viewers. Needs convolution.},
}

@article{10.1145/122718.122752,
author = {Sims, Karl},
title = {Artificial Evolution for Computer Graphics},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {25},
number = {4},
pages = {319--328},
year = {1991},
doi = {10.1145/122718.122752},
url = {https://doi.org/10.1145/122718.122752},
annote = {Breed images by picking the ones you like; the genomes are Lisp expressions.}
}

@inproceedings{10.1145/258734.258884,
author = {Debevec, Paul E. and Malik, Jitendra},
title = {Recovering High Dynamic Range Radiance Maps from Photographs},
booktitle = {Proceedings of the 24th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '97)},
pages = {369--378},
year = {1997},
publisher = {Association for Computing Machinery},
doi = {10.1145/258734.258884},
url = {https://doi.org/10.1145/258734.258884},
annote = {Bracketed exposures to one HDR image. Least squares; MATLAB listing at the back.}
}

@Article{catmull-clark,
  author   = {Catmull, E. and Clark, J.},
  title    = {Recursively generated B-spline surfaces on arbitrary topological meshes},
  journal  = {Computer-Aided Design},
  volume   = {10},
  number   = {6},
  pages    = {350--355},
  year     = {1978},
  keywords = {subdivision},
  annote   = {The subdivision rule behind every modeling package. Short, but the notation is dense. MA} }

@Book{rtr4,
  author    = {Akenine-M{\"o}ller, T. and Haines, E. and Hoffman, N. and Pesce, A. and Iwanicki, M. and Hillaire, S.},
  title     = {Real-Time Rendering},
  publisher = {CRC Press},
  edition   = {4},
  isbn      = {978-1-138-62700-0},
  year      = {2018},
  keywords  = {real-time, reference},
  annote    = {Standard reference. TB keeps a copy in the lab.} }

@Article{gouraud71,
  author   = {Gouraud, H.},
  title    = {Continuous shading of curved surfaces},
  journal  = {IEEE Trans. Comput.},
  volume   = {C-20},
  number   = {6},
  pages    = {623--629},
  year     = {1971},
  keywords = {shading},
  annote   = {Interpolate intensity across the polygon. MA} }

@inproceedings{10.1145/280814.280950,
author = {Gooch, Amy and Gooch, Bruce and Shirley, Peter and Cohen, Elaine},
title = {A Non-photorealistic Lighting Model for Automatic Technical Illustration},
booktitle = {Proceedings of the 25th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '98)},
pages = {447--452},
year = {1998},
publisher = {Association for Computing Machinery},
doi = {10.1145/280814.280950},
url = {https://doi.org/10.1145/280814.280950},
annote = {Cool-to-warm shading borrowed from technical illustrators. One-line change to a diffuse shader.}
}

@Inproceedings{DKT98,
  author    = {DeRose, T. and Kass, M. and Truong, T.},
  title     = {Subdivision surfaces in character animation},
  booktitle = {Proc. SIGGRAPH '98},
  pages     = {85--94},
  year      = {1998},
  keywords  = {subdivision, production},
  annote    = {Pixar on Geri's Game: semi-sharp creases, cloth, texture on subdivision surfaces. CC} }

@book{gaboury_image_2021,
	author = {Gaboury, Jacob},
	title = {Image Objects: An Archaeology of Computer Graphics},
	publisher = {MIT Press},
	isbn = {978-0-262-04503-2},
	year = {2021},
	keywords = {history},
	annote = {Media history of graphics, with much on Utah. Chapter on the hidden surface problem.},
}

@Article{segal92,
  author   = {Segal, M. and Korobkin, C. and van Widenfelt, R. and Foran, J. and Haeberli, P.},
  title    = {Fast shadows and lighting effects using texture mapping},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {26},
  number   = {2},
  pages    = {249--252},
  year     = {1992},
  keywords = {shadows, texture},
  annote   = {Projective textures and shadow maps on SGI hardware. Four pages.} }

@article{10.1145/3182162,
author = {Christensen, Per and Fong, Julian and Shade, Jonathan and Wooten, Wayne and Schubert, Brenden and Kensler, Andrew and Friedman, Stephen and Kilpatrick, Charlie and Ramshaw, Cliff and Bannister, Marc and Rayner, Brenton and Brouillat, Jonathan and Liani, Max},
title = {RenderMan: An Advanced Path-tracing Architecture for Movie Rendering},
journal = {ACM Transactions on Graphics},
volume = {37},
number = {3},
articleno = {30},
numpages = {21},
year = {2018},
doi = {10.1145/3182162},
url = {https://doi.org/10.1145/3182162},
annote = {How RenderMan went from Reyes to path tracing.}
}

@book{prusinkiewicz_algorithmic_1990,
	author = {Prusinkiewicz, Przemyslaw and Lindenmayer, Aristid},
	title = {The Algorithmic Beauty of Plants},
	publisher = {Springer},
	year = {1990},
	url = {http://algorithmicbotany.org/papers/#abop},
	keywords = {procedural, plants, L-systems},
	annote = {L-systems. Sections 1.1-1.3 cover rewriting and turtle graphics and stand alone. Beautiful plates. CC},
}

@article{10.1145/359863.359869,
author = {Crow, Franklin C.},
title = {The Aliasing Problem in Computer-generated Shaded Images},
journal = {Communications of the ACM},
volume = {20},
number = {11},
pages = {799--805},
year = {1977},
doi = {10.1145/359863.359869},
url = {https://doi.org/10.1145/359863.359869},
annote = {Why jaggies, crawling edges and vanishing small objects are one sampling problem; prefiltering as the cure. MA}
}

@article{10.1145/360767.360802,
author = {Sutherland, Ivan E. and Hodgman, Gary W.},
title = {Reentrant Polygon Clipping},
journal = {Communications of the ACM},
volume = {17},
number = {1},
pages = {32--42},
year = {1974},
doi = {10.1145/360767.360802},
url = {https://doi.org/10.1145/360767.360802},
annote = {Clip a polygon against one plane at a time, each stage feeding the next. Still how we teach it.}
}

@phdthesis{catmull_subdivision_1974,
	author = {Catmull, Edwin E.},
	title = {A subdivision algorithm for computer display of curved surfaces},
	school = {University of Utah},
	year = {1974},
	url = {https://collections.lib.utah.edu/},
	keywords = {visibility, texture, thesis},
	annote = {PhD thesis. z-buffer and texture mapping both turn up here. No excerpt picked out yet.},
}

@inproceedings{10.1145/1461551.1461591,
author = {Sutherland, Ivan E.},
title = {Sketchpad: a Man-machine Graphical Communication System},
booktitle = {Proceedings of the May 21-23, 1963, Spring Joint Computer Conference (AFIPS '63)},
pages = {329--346},
year = {1963},
publisher = {Association for Computing Machinery},
doi = {10.1145/1461551.1461591},
url = {https://doi.org/10.1145/1461551.1461591},
annote = {Light pen, constraints, master/instance copies. The start of interactive drawing. Mostly prose. SF}
}

@Inproceedings{hertzmann98,
  author    = {Hertzmann, A.},
  title     = {Painterly rendering with curved brush strokes of multiple sizes},
  booktitle = {Proc. SIGGRAPH '98},
  pages     = {453--460},
  year      = {1998},
  keywords  = {NPR, painting},
  annote    = {Coarse-to-fine layers of long strokes; style as a set of parameters.} }

@article{blinn_wrinkled_1978,
	author = {Blinn, James F.},
	title = {Simulation of wrinkled surfaces},
	journal = {ACM SIGGRAPH Computer Graphics},
	volume = {12},
	number = {3},
	pages = {286--292},
	year = {1978},
	doi = {10.1145/965139.507101},
	keywords = {bump mapping, texture},
	annote = {Bump mapping. Perturb the normal, leave the surface alone. Uses partial derivatives of the surface.},
}

@article{10.1145/3503250,
author = {Mildenhall, Ben and Srinivasan, Pratul P. and Tancik, Matthew and Barron, Jonathan T. and Ramamoorthi, Ravi and Ng, Ren},
title = {NeRF: Representing Scenes As Neural Radiance Fields for View Synthesis},
journal = {Communications of the ACM},
volume = {65},
number = {1},
pages = {99--106},
year = {2022},
doi = {10.1145/3503250},
url = {https://doi.org/10.1145/3503250},
annote = {CACM Research Highlights version, 8 pp. Scene stored in a small network; march rays through it and blend. One integral.}
}

@book{smith_biography_2021,
	author = {Smith, Alvy Ray},
	title = {A Biography of the Pixel},
	publisher = {MIT Press},
	isbn = {978-0-262-54245-6},
	year = {2021},
	keywords = {history, sampling},
	annote = {Long, chatty history. Argues that a pixel is a sample and not a little square.},
}

@Inproceedings{walter07,
  author    = {Walter, B. and Marschner, S. R. and Li, H. and Torrance, K. E.},
  title     = {Microfacet models for refraction through rough surfaces},
  booktitle = {Rendering Techniques 2007: Proceedings of the Eurographics Symposium on Rendering},
  pages     = {195--206},
  year      = {2007},
  publisher = {Eurographics Association},
  keywords  = {BRDF, microfacet},
  annote    = {GGX. TB} }

@Article{WK88,
  author   = {Witkin, A. and Kass, M.},
  title    = {Spacetime constraints},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {22},
  number   = {4},
  pages    = {159--168},
  year     = {1988},
  keywords = {animation, optimization},
  annote   = {Say where the lamp starts and lands, solve for the physically valid motion between. Constrained optimization. CC} }

@article{10.1145/358523.358553,
author = {Fournier, Alain and Fussell, Don and Carpenter, Loren},
title = {Computer Rendering of Stochastic Models},
journal = {Communications of the ACM},
volume = {25},
number = {6},
pages = {371--384},
year = {1982},
doi = {10.1145/358523.358553},
url = {https://doi.org/10.1145/358523.358553},
annote = {Fractal terrain by midpoint displacement. Uses fractional Brownian motion, but the recursive construction can be followed without it.}
}

@article{perlin_image_1985,
	author = {Perlin, Ken},
	title = {An image synthesizer},
	journal = {ACM SIGGRAPH Computer Graphics},
	volume = {19},
	number = {3},
	pages = {287--296},
	year = {1985},
	doi = {10.1145/325165.325247},
	keywords = {procedural, noise, shaders},
	annote = {Noise, and a small language that runs at each pixel. Marble, water, fire from a few lines. CC},
}

@Article{blinn77,
  author   = {Blinn, J. F.},
  title    = {Models of light reflection for computer synthesized pictures},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {11},
  number   = {2},
  pages    = {192--198},
  year     = {1977},
  keywords = {shading, specular},
  annote   = {Compares Phong with Torrance-Sparrow; the half vector. TB} }

@Article{reynolds87,
  author   = {Reynolds, C. W.},
  title    = {Flocks, herds and schools: A distributed behavioral model},
  journal  = {Comput. Graph. (SIGGRAPH)},
  volume   = {21},
  number   = {4},
  pages    = {25--34},
  year     = {1987},
  keywords = {flocking, behavior},
  annote   = {Boids. Three local rules, no leader. MA/CC} }

@book{pharr_physically_2023,
	author = {Pharr, Matt and Jakob, Wenzel and Humphreys, Greg},
	title = {Physically Based Rendering: From Theory to Implementation},
	publisher = {MIT Press},
	edition = {4},
	year = {2023},
	url = {https://pbr-book.org/4ed/},
	keywords = {ray tracing, path tracing, reference},
	annote = {Section 1.2, "Photorealistic Rendering and the Ray-Tracing Algorithm", walks through every part of a ray tracer. A few integrals, explained in words as well.},
}

@article{10.1145/3306346.3322959,
author = {Hanocka, Rana and Hertz, Amir and Fish, Noa and Giryes, Raja and Fleishman, Shachar and Cohen-Or, Daniel},
title = {MeshCNN: A Network with an Edge},
journal = {ACM Transactions on Graphics},
volume = {38},
number = {4},
articleno = {90},
numpages = {12},
year = {2019},
doi = {10.1145/3306346.3322959},
url = {https://doi.org/10.1145/3306346.3322959},
annote = {Convolution and pooling on mesh edges; pooling is a learned edge collapse. Needs to know what a CNN is.}
}

@article{10.1145/37402.37435,
author = {Reeves, William T. and Salesin, David H. and Cook, Robert L.},
title = {Rendering Antialiased Shadows with Depth Maps},
journal = {ACM SIGGRAPH Computer Graphics},
volume = {21},
number = {4},
pages = {283--291},
year = {1987},
doi = {10.1145/37402.37435},
url = {https://doi.org/10.1145/37402.37435},
annote = {Percentage-closer filtering. Follows on from Williams 78.}
}

@Inproceedings{hoppe96,
  author    = {Hoppe, H.},
  title     = {Progressive meshes},
  booktitle = {Proc. SIGGRAPH '96},
  pages     = {99--108},
  year      = {1996},
  keywords  = {LOD, meshes},
  annote    = {Edge collapse run backwards as vertex splits gives continuous level of detail. MA} }

@article{10.1145/357290.357293,
author = {Cook, Robert L. and Torrance, Kenneth E.},
title = {A Reflectance Model for Computer Graphics},
journal = {ACM Transactions on Graphics},
volume = {1},
number = {1},
pages = {7--24},
year = {1982},
doi = {10.1145/357290.357293},
url = {https://doi.org/10.1145/357290.357293},
annote = {Microfacets, Fresnel, and why metal highlights are colored. Copper vs plastic vase. TB}
}

@inproceedings{10.1145/280814.280821,

… (the rest is in the original file)
```
