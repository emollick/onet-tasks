%%%
  VERSION:1
  LANGUAGE:ENGLISH
%%%

MODULE Recipe
  !***************************************************************
  ! Cell 4 - setting patterns                  Task: T_ROB1
  !
  ! First index is the product number sent by the kiln office:
  !   1  9S25   9 x 4-1/2 x 2-1/2 straight      SP-401
  !   2  9S30   9 x 4-1/2 x 3 straight          SP-402
  !   3  12B35  12 x 6 x 3-1/2 furnace block    SP-407
  !   4  9S20   9 x 4-1/2 x 2 split             SP-404
  ! Odd courses are parallel, even courses are crossed.
  !
  ! A new product needs a line in EVERY table below, loPack included.
  ! Slot tables hold the drawing figures. Do not touch them up to move
  ! a course, the jaw offset is worked out in fTarget.
  !
  ! 2026-10  Revised for start-up 2026-10-21, see MainSet.
  !   - pack weights by product, were 39 kg for everything
  !   - 9S30 cross courses back to SP-402, were touched up 2026-09-14
  !***************************************************************

  ! packs in a course, courses on a car, course height mm
  CONST num nPerCourse{4}:=[12,9,6,12];
  CONST num nCourses{4}:=[9,9,7,9];
  CONST num nCrsHt{4}:=[116,116,154,116];

  ! pack centre from jaw centre, along the jaw travel, mm
  ! = pack width / 2 - 161.25, plus is toward the moving jaw
  CONST num nGripOff{4}:=[0,32.25,18.75,-32.25];

  ! pack in the jaws: kg, centre of gravity in tGrip, inertia kgm2
  ! weights from SP-400 sheet 1, pieces in a pack x green kg/pc
  CONST loaddata loPack{4}:=[
    [38.9,[0,0,-58],[1,0,0,0],0.38,0.74,1.03],
    [46.7,[0,32.25,-58],[1,0,0,0],0.64,0.88,1.41],
    [92.8,[0,18.75,-77],[1,0,0,0],1.19,3.14,3.96],
    [31.1,[0,-32.25,-58],[1,0,0,0],0.21,0.59,0.73]];

  ! slot centres X,Y in wobjCar, in setting order
  CONST num nSlotPar{4,12,2}:=[
    [[468,391.25],[950,391.25],[1432,391.25],
     [468,763.75],[950,763.75],[1432,763.75],
     [468,1136.25],[950,1136.25],[1432,1136.25],
     [468,1508.75],[950,1508.75],[1432,1508.75]],
    [[468,503],[950,503],[1432,503],
     [468,950],[950,950],[1432,950],
     [468,1397],[950,1397],[1432,1397],
     [0,0],[0,0],[0,0]],
    [[631,530],[1269,530],[631,950],
     [1269,950],[631,1370],[1269,1370],
     [0,0],[0,0],[0,0],
     [0,0],[0,0],[0,0]],
    [[468,488],[950,488],[1432,488],
     [468,796],[950,796],[1432,796],
     [468,1104],[950,1104],[1432,1104],
     [468,1412],[950,1412],[1432,1412]]];

  CONST num nSlotCross{4,12,2}:=[
    [[391.25,468],[391.25,950],[391.25,1432],
     [763.75,468],[763.75,950],[763.75,1432],
     [1136.25,468],[1136.25,950],[1136.25,1432],
     [1508.75,468],[1508.75,950],[1508.75,1432]],
    [[503,468],[503,950],[503,1432],
     [950,468],[950,950],[950,1432],
     [1397,468],[1397,950],[1397,1432],
     [0,0],[0,0],[0,0]],
    [[530,631],[530,1269],[950,631],
     [950,1269],[1370,631],[1370,1269],
     [0,0],[0,0],[0,0],
     [0,0],[0,0],[0,0]],
    [[488,468],[488,950],[488,1432],
     [796,468],[796,950],[796,1432],
     [1104,468],[1104,950],[1104,1432],
     [1412,468],[1412,950],[1412,1432]]];

ENDMODULE
