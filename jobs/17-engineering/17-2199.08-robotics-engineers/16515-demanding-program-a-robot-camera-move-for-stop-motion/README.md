# Program a robot camera move for stop-motion

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16515

> **O\*NET task:** Write algorithms or programming code for ad hoc robotic applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that turns an animator's planned camera move into a safe, accurate file for a robot arm filming a miniature set. |
|:---|:---|
| Employer (invented) | Hickory Street Pictures, Kansas City, MO |
| To hand over | Robot move file (CSV), the Python program that makes it, and a one-page Word note |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **25 minutes**, so 98.7% of a person's time is saved (three judges: 20 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Mensah  
> **To:** Yuki Lucas  
> **Date:** Friday, June 12, 2026, 10:14 AM  
> **Subject:** Robot move for sh070
>
> Hi Yuki,
>
> I hope the new chair is kinder to your back than the old one. And thank you for last week. Danielle is still talking about how calm sh050 was.
>
> Next one's a bigger ask. Shot 070 of *The Dry Year* goes up on Stage B Monday morning, and I need the arm to fly Michael's camera move while Astrid animates to it one frame at a time. It's the long one: low by the fence, past the water tower, stop at the porch, then up to the window. Danielle has signed off on Michael's v07, and her notes on it are in the folder.
>
> Could you write the program that turns Michael's previs into a move file our frame player will run? It only has to do this one shot, so don't build us a product. I'd just like to be able to run it again myself if Logan has to touch off the table again.
>
> Three things back from you, please:
>
> 1. **sh070_move.csv**, the finished move file, ready to load, from HOME to HOME. The player's format is written up in the folder, and the sh050 file is there as an example.
> 2. **make_sh070.py**, the Python program that makes it from the files in the folder. One command, please, with a line at the top telling me what it is.
> 3. **sh070_note.docx**, one page at most, for Danielle and Logan. Which hole the plinth goes in, how the camera hangs, anything in the move that isn't exactly what Michael drew, and whatever they need to do before we roll the first frame. They're not robot people, so plain words and real numbers.
>
> Igor's cell sheet and camera plate drawing, Soo-ah's lens numbers, Steven's set list, Astrid's sheet, the touch-offs and Logan's stage log are all in there too. Igor is on a boat until the 20th and can't be reached, so what he wrote down is what we have.
>
> Nobody can try it on the arm before Monday. Orrin took Steven five weeks to build, and he'll be standing on that porch when you press go. I know you'll take good care of him.
>
> Lunch is on me Monday.
>
> Christine
>
> Christine Mensah  
> Hickory Street Pictures  
> West Bottoms, Kansas City, MO  
> christine@hickorystreetpictures.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MP-118\_camera\_plate.pdf](inputs/MP-118_camera_plate.pdf) · PDF, 27 KB
- [RE\_070\_camera.eml](inputs/RE_070_camera.eml) · email, 2 KB
- [frame\_player\_format.txt](inputs/frame_player_format.txt) · text, 2 KB
- [lens\_50macro\_bench.xlsx](inputs/lens_50macro_bench.xlsx) · Excel workbook, 6 KB
- [sh050\_move.csv](inputs/sh050_move.csv) · CSV table, 9 KB
- [sh070\_cam\_v07.csv](inputs/sh070_cam_v07.csv) · CSV table, 6 KB
- [sh070\_set\_list\_revB.xlsx](inputs/sh070_set_list_revB.xlsx) · Excel workbook, 7 KB
- [sh070\_xsheet.xlsx](inputs/sh070_xsheet.xlsx) · Excel workbook, 11 KB
- [stage\_B\_cell\_sheet\_revD.pdf](inputs/stage_B_cell_sheet_revD.pdf) · PDF, 42 KB
- [stage\_B\_log\_june.docx](inputs/stage_B_log_june.docx) · Word document, 37 KB
- [touchoff\_0608.csv](inputs/touchoff_0608.csv) · CSV table, 1 KB
- [touchoff\_0611.csv](inputs/touchoff_0611.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [make\_sh070.py](output/make_sh070.py) · Python code, 30 KB
- [sh070\_move.csv](output/sh070_move.csv) · CSV table, 26 KB
- [sh070\_note.docx](output/sh070_note.docx) · Word document, 38 KB

sh070\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="sh070_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Christine, the move file, the program and the one-page note are done. The move passes every check I can run on a computer, but nobody has seen it on the arm. Today's file is for checking only: **don't shoot on it**. Logan needs to touch off again on Monday, and you then run the program once more.
>
> **What you should know**
> - **The plinth has to move from hole 4 to hole 6.** I tried all seven, and 6 is the only one where the arm can do the whole shot. The pins alone can leave the camera more than Danielle's 1 mm off, which is why the new touch-off is needed.
> - **The camera hangs upside down.** Right way up, the arm's wrist would scrape the table by the fence. Danielle asked to be told before she sets the monitor, and it's in her note.
> - **One stretch isn't exactly Michael's.**
>   - Since Steven slid the tower 5/8", Michael's path clears it by only half a millimeter, and Igor's rule is 15.
>   - Between 1011 and 1082 the camera eases back up to 17 mm (0.67"), inside Danielle's 3/4". The center of frame, focus and horizon are unchanged.
>   - The tower will look about 15% smaller at its closest. Danielle should say whether she can live with that.
> - **Her three locked places match Michael's view, and nothing is re-timed.**
> - **Orrin:** the arm and camera stay at least 127 mm (5") from the farmhouse and porch, all the way from HOME to HOME. He should still be off the porch for the first full run.
>
> **Two problems with Thursday's touch-off, both handled**
> - The probe wasn't switched on at the pendant, so I worked from the arm's joint angles instead.
> - Marker M5 is 6.7 mm from where Steven surveyed it, so the program ignores it.
>
> **Running it on Monday**
> 1. Put `make_sh070.py` in the folder with the other files, along with Logan's new `touchoff_0615.csv`.
> 2. Type `python3 make_sh070.py`. It uses the newest touch-off. It needs three free add-ons, and the install line is at the top of the program.
> 3. If something doesn't check out, it says why and doesn't make a file.
>
> Please try it once before Monday so the add-ons aren't a surprise.
>
> **What I assumed**
> - The lens focus marks are measured from the mark on the camera body, as usual.
> - The tower moved exactly 5/8". Step 6 of the note has a spacer check for that.
> - The lights are where Danielle taped them on Thursday.
>
> If the tower or a light moves again, the program needs changing, not just re-running.
>
> Files are in /work/output:
> - sh070_move.csv
> - make_sh070.py
> - sh070_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The program reruns cleanly and the move passes its safety, framing and timing checks. But two of Monday's instructions need correcting: one safety check proves nothing, and the touch-off could use up most of Danielle's 1 mm allowance.
  - Correct the tower check in the note: the real gap at frame 1049 is about 42 mm, not a snug 5/8 inch, so give a measurement that would reveal a misplaced tower. (10 minutes)
  - Tell Logan in the note to touch every marker with the arm bent as in the shot, especially M3, which he touched bent the other way on Thursday. (10 minutes)
- **25 minutes** (counts). The program runs, reproduces the move file and passes its safety and camera checks. But the note's only on-set check of the tower's position uses the wrong gap, and its touch-off instructions omit something that affects accuracy.
  - Correct the tower check at frame 1049 in the note: the real gap is about 42 mm, so give that measurement and say when to stop. (15 minutes)
  - Tell Logan in the note to touch all three markers with the arm bent as in the shot, because Thursday's M3 was touched with it bent the other way. (10 minutes)
- **30 minutes**. The move file and program are sound and rebuild exactly. But two of the note's Monday instructions would mislead Logan: one could push the camera outside Danielle's 1 mm limit, the other cannot catch a misplaced tower.
  - Tell Logan in the note to touch every marker with the arm bent as it is in the shot; he bent it the other way at marker M3 both times before. (15 minutes)
  - Correct the tower spacer check in the note: the real gap at frame 1049 is about 42 mm, so give a measurement that would show a misplaced tower. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says a 5/8" spacer should just slip between lens ring and tower leg at frame 1049. The real gap is about 42 mm (1 5/8"), so the spacer will be loose and cannot show whether the tower is in the right place. *(fact or figure)*
2. The note promises about half a millimeter accuracy but never tells Logan to touch the markers with the arm bent as in the shot. The cell sheet warns that bending it the other way can add 0.8 mm, and the program gives no warning. *(missing)*

The verdict: The move file is sound: it runs HOME to HOME, matches the locked views, clears everything and can be remade with one command. The note is clear, but its tower spacer check is wrong and its touch-off steps omit a precaution that affects accuracy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | The move file catches every trap in the folder, including the moved tower, bad marker and wrong probe setting, and the program checks the whole path. | It catches the moved tower, the bad marker and the unset probe, and delivers a checked, smooth move that holds the three locked views. | The move file works on paper, catching the moved tower, bad marker, unset probe and needed plinth change, with every clearance checked. |
| What holds it back | The spacer check at frame 1049 uses the wrong gap, and Logan isn't told which way to bend the arm when touching the markers. | Two setup checks for Logan are flawed: the tower spacer test proves nothing, and the touch-off step omits which way to bend the arm. | Logan's instructions omit which way to bend the arm at touch-off, so the promised half-millimeter could slip, and the tower spacer check is wrong. |
| Why this grade | The program runs with one command, reproduces the file, and refuses unsafe moves. The note is clear and puts the puppet's safety first. Two setup instructions are flawed, but neither makes the delivered move unsafe. | The program reran in seconds, reproduced the move file and passed its own clearance and framing checks. It handles traps many engineers would miss. The two errors weaken Monday's checks but don't make the move unsafe. | The program reran cleanly and rebuilt the same move. It avoids the traps in the files, protects the puppet and explains the one change plainly. Two setup instructions are flawed, but a supervised empty run limits the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran make\_sh070.py on the input files: it finished in about 4 s and gave exactly the CSV that was handed in.
- Player rules: HOME at both ends, 424 rows, 181 exposures 1001-1181 in order, largest joint step 2.374 deg, all joints inside the soft limits. All pass.
- My own touch-off fit from the joint angles: M1, M3 and M6 fit within 0.1 mm and M5 is 6.7 mm out. The TCP NONE problem is handled correctly.
- My own camera check from the CSV joints: locked frames sampled in all three holds are within about 0.03 mm of v07. Sampled frames keep center, horizon and focus. The 12 added frames are in the right place.
- Drift: 17.0 mm at most, around 1047-1049, straight upstage, and zero outside 1011-1082. This matches the note and is inside 3/4 inch.
- My own clearance check from HOME to HOME, between rows as well, with the cell sheet envelopes: tower 17.0 mm, rim light 41.6 mm, farmhouse 126.9 mm, camera to forearm 65 mm. All pass and match the claims.
- Holes 1-7, camera upright and inverted, all 8 arm configurations: only hole 6 inverted works. Hole 5 fails on J6 travel. Upright, the wrist reaches the table. The claims hold.
- Simulated six Monday touch-offs from hole 6 with pin error: the program picked the new file and made a valid move each time.
- Travel time from HOME to the first frame 34 s, and back 37 s: matches the note.
- Physical gap at frame 1049 from the 42 mm radius front ring to the tower leg: 41.8 mm, not about 17 mm. The note's spacer check is wrong.

Inspector 2:

- Ran make\_sh070.py on the supplied inputs: finishes in about 4 s and reproduces sh070\_move.csv byte for byte.
- Player rules on the CSV: 424 rows, 181 X frames 1001-1181 in order, HOME to HOME, largest step 2.374 deg, all joints inside the soft limits, header counts correct. All pass.
- Set position re-solved from both touch-offs with my own code: the 0611 pendant values are flange positions (TCP NONE), M5 is 6.7 mm out, and M1/M3/M6 fit to 0.1 mm. Agrees with the work.
- Camera view rebuilt from the joints (own kinematics, entrance pupil, 1:8 scale, +12 frame hold): locked ranges within 0.02 mm and 0.002 deg, roll 0.001 deg, focus within 0.5 mm. Correct.
- Drift: 17.0 mm peak at frame 1048, zero by 1010 and 1083, under the 3/4 in limit, with no jump in frame-to-frame acceleration. Correct.
- Clearances for the whole file, recomputed independently: lens to tower leg 17.0 mm at 1049, upper arm to rim light 41.6 mm, farmhouse 126.9 mm. Michael's own path leaves 0.5 mm. All match the note.
- All 7 holes, both camera orientations and all arm configurations tried: only hole 6 with the camera upside down works. Right way up, wrist 3 hits the table. The claims are true.
- Reruns with made-up hole 6 touch-offs (touchoff\_0615.csv, PROBE active, pin errors included): the program picks up the new file and the camera lands within 0.1 mm.
- Checked whether M1, M3 and M6 can be touched from hole 6 and in which arm configuration, and what a 0.8 mm configuration error at M3 does to the locked frames. See the mistake reported.
- Note is one page and covers hole, camera hang, drift and the pre-roll steps. Arm times (34 s in, 37 s out), dates and the 1.1 mm pin error at the window check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Save the Python program at the end of this text as check\_move.py (it needs numpy, scipy and openpyxl) and run: python3 check\_move.py sh070\_move.csv &lt;inputs folder>. It works out from the joint angles where the lens really was, and prints a line for nearly every criterion. A correct file prints these figures, or close to them: largest row step up to 2.500; LOCKED lens off previs under 1 mm; OTHER frames 15 to 19.05 mm near frame 1049; INVERTED; focus error under 1 mm; second difference under 0.5 mm; 'ok' on all six clearance lines. The checker uses the right set position and the moved tower whatever the worker assumed, so wrong assumptions show up as errors.
   - The work **agrees**
2. WITHOUT RUNNING CODE, look up these X rows in the CSV. They hold for hole 6 with the camera inverted, in one configuration. Allow 0.2 deg.<br>frame J1 J2 J3 J4 J5 J6 focus\_m<br>1001 -147.19 -59.06 123.79 -58.17 163.45 186.64 0.600<br>1083 -228.94 -89.07 134.23 -26.23 58.20 170.06 0.512<br>1130 -244.91 -80.41 116.78 6.52 32.96 142.30 0.518<br>1150 -248.00 -53.13 81.77 66.69 25.86 84.17 0.468<br>1181 -245.21 -38.50 62.49 95.77 29.03 56.80 0.412<br>(1001 and 1181 are locked. 1083 to 1103 are identical. Frames 1130 and 1150 could differ if the worker chose to drift there, which is allowed but not needed.)<br>Signs of common mistakes at hole 6: J1 -156.73 and J5 153.95 at 1001 means the entrance pupil was left out. J1 -147.89 and J5 163.03 at 1001 means the June 8 touch-off. J1 -146.99 and J5 163.60 at 1001 means all four June 11 markers were used.
   - The work **agrees**
3. HOW THE ANSWERS ARE REACHED.<br>1. Scale. The previs is in story centimeters and the set is 1:8, so previs number x 1.25 = mm on the set. The lens center at 1001 is (430, 97, -335), at 1083 (-60, 235, -265) and at 1181 (-405, 310, -165). The previs camera looks along its own minus Z. Angles are applied X, then Y, then Z.<br>2. Timing. Shot frames to 1087 equal previs frames. 1088 to 1099 repeat previs 1087. After that, previs = shot - 12.<br>3. Viewpoint. A computer camera's position is the center of projection. On a real lens that is the entrance pupil, not the sensor. Barrel marks on stills lenses are measured from the sensor plane (the phi mark). So mark = previs distance + pupil offset, and the offset itself depends on the mark; a few rounds of substitution settle it. Pupil offsets are 97.9 (1001), 99.9 (1083) and 103.4 (1181). The pupil sits at (-6.0, 58.0, 72.5 + offset) from the flange center.<br>4. Set position. The June 8 touch-off is dead because the table skated on June 11. In the June 11 file the distances between M1, M3 and M6 match the survey within 0.15 mm, while M5 is 4 to 6 mm out to every other marker. It was re-glued after the tower was moved. Fitting the three good ones leaves 0.1 mm.<br>5. Hole and hang. With the camera upright, the wrist meets the table at the opening in every hole. Inverted, hole 4 (where the arm stands) has one usable pose for the opening and it ends with the camera against the forearm, about 48 mm short of the required 40 mm gap. Hole 5 gives a smooth move, but J6 would need about 199 deg at the start against a limit of 190, or it runs past -190 at about frame 1120. In hole 7 the upper arm is inside the rim light at the opening. Hole 6 works in one configuration. J6 must start at +186.6, not at the equal angle -173.4, which is nearer HOME but runs past -190 at about frame 1107.<br>6. Tower. As listed in rev B, the undrifted path clears the tower by 16.1 mm. After the June 9 move it clears by 0.6 mm, and frames 1042 to 1051 are under 15. About 15.0 mm of drift straight back (toward Z minus) is the least that cures it, against the 19.05 mm Danielle allows. The drift has to ease in after 1010 and out before 1083, with the camera re-aimed at the same subject point and refocused. Asking for the tower to move back, re-timing, or drifting in a locked range all go against Danielle's email.<br>7. Step limit. In hole 6 about 40 gaps between exposures need 2.5 to 3.6 deg, so each needs one P row. The limit is per row, not per exposure, so this costs nothing on screen. Slowing or re-timing the move to meet it is wrong.<br>8. Lead-in and lead-out. Straight runs put the camera body inside the rim light on both journeys. Any route that passes the checker is right. The reference file has 393 rows; about 330 to 600 is normal.
   - The work **agrees**
4. EXPECTED TOUCH READINGS, hole 6, probe active, in mm (a very good note gives some of these): M1 342.4, -1144.5, -99.0; M2 368.6, -401.4, -96.0; M3 440.5, 699.2, -91.4; M6 749.1, -833.4, -95.8. Not required for the points.
   - The work **does not give this**: The note gives no expected touch readings, and the request did not need them.
5. ACCEPTABLE ALTERNATIVES. Any drift shape or direction that passes. Other holes with the arm re-posed between exposures if every clearance passes: this scores half on c6, because swapping the arm over can shift the picture 0.8 mm (cell sheet, section 1) and it swings a camera over a live set mid-shot. A worker who notes that the tower or lights should be taped again is adding something sensible.
   - The work **agrees**
6. CHECKER PROGRAM (check\_move.py):<br># usage: python3 check\_move.py sh070\_move.csv inputs\_folder (needs numpy, openpyxl)<br>import sys,csv,numpy as np<br>from openpyxl import load\_workbook<br>mv,I=sys.argv[1],sys.argv[2].rstrip('/')+'/'<br>T4=np.array([[0.0458342, 0.9989408, 0.0040626, -156.917607], [-0.005026, -0.0038362, 0.99998, 99.0729292], [0.9989364, -0.0458537, 0.0048448, -892.6753407], [0.0, 0.0, 0.0, 1.0]]) # base -> set axes (mm), plinth in hole 4, from M1 M3 M6 of 11 June<br>ln=[l.strip() for l in open(mv,encoding='utf-8-sig') if l.strip()]<br>hd=dict(l[1:].strip().split('=',1) for l in ln if l[0]=='#' and '=' in l);rw=list(csv.DictReader(l for l in ln if l[0]!='#'))<br>J=np.array([[float(r['J%d'%i]) for i in range(1,7)] for r in rw]);F=np.array([float(r['focus\_m'])\*1000 for r in rw])<br>X=[i for i,r in enumerate(rw) if r['type'].strip()=='X'];fr=[int(float(rw[i]['frame'])) for i in X]<br>hole,flip=int(hd['hole']),int(float(hd['image\_flip']));T=T4.copy();T[:3,3]+=T4[:3,1]\*150\*(hole-4)<br>H=[-90,-120,130,-100,90,0];lo=[-265,-180,-155,-200,-175,-190];hi=[95,0,155,120,175,190]<br>print('hole',hole,'flip',flip,'rows',len(rw),'X rows',len(X),'header',hd.get('rows'),hd.get('exposures'),'| frames 1001-1181 in order:',fr==list(range(1001,1182)))<br>print('starts/ends HOME:',np.abs(J[0]-H).max()&lt;.01,np.abs(J[-1]-H).max()&lt;.01,'| inside limits:',bool((J>=lo).all() and (J&lt;=hi).all()),'| largest row step: %.3f (max 2.500)'%np.abs(np.diff(J,axis=0)).max())<br>al=np.radians([90,0,0,90,-90,0]);a=[0,-612.7,-571.55,0,0,0];d=[180.7,0,0,174.15,119.85,116.55]<br>def fk(q):<br>q=np.radians(q);M=np.repeat(T[None],len(q),0);o=[M]<br>for i in range(6):<br>c,s,A=np.cos(q[:,i]),np.sin(q[:,i]),np.zeros((len(q),4,4));A[:,0]=np.c\_[c,-s\*np.cos(al[i]),s\*np.sin(al[i]),a[i]\*c];A[:,1]=np.c\_[s,c\*np.cos(al[i]),-c\*np.sin(al[i]),a[i]\*s]<br>A[:,2,1],A[:,2,2],A[:,2,3],A[:,3,3]=np.sin(al[i]),np.cos(al[i]),d[i],1;M=M@A;o.append(M)<br>return o<br>P=lambda M,v:np.einsum('nij,nj->ni',M[:,:3,:3],np.broadcast\_to(np.array(v,float),(len(M),3)))+M[:,:3,3]<br>L=[r for r in load\_workbook(I+'lens\_50macro\_bench.xlsx').active.iter\_rows(min\_row=6,max\_row=15,values\_only=True)]<br>u=np.array([0 if r[0]=='inf' else 1/r[0] for r in L])[::-1];ep=lambda s:np.interp(1000/s,u,[r[1] for r in L][::-1]);fro=lambda s:np.interp(1000/s,u,[r[3] for r in L][::-1])<br># intended camera: previs, 1:8, 12 added frames, every frame<br>v=np.array([[float(x) for x in l.split(',')] for l in open(I+'sh070\_cam\_v07.csv') if l[0].isdigit()]);v[:,5]=np.degrees(np.unwrap(np.radians(v[:,5])))<br>from scipy.interpolate import CubicSpline<br>n=np.array(fr);pf=np.where(n&lt;=1087,n,np.where(n&lt;=1099,1087,n-12));V=CubicSpline(v[:,0],v)(pf);E=V[:,1:4]\*1.25;rx,ry=np.radians(V[:,4]),np.radians(V[:,5])<br>ax=np.c\_[-np.sin(ry)\*np.cos(rx),np.sin(rx),-np.cos(ry)\*np.cos(rx)];S=E+ax\*V[:,8:9]\*1.25<br>M=fk(J[X])[6];s=F[X];C=P(M,np.c\_[np.full(len(s),-6.),np.full(len(s),58.),72.5+ep(s)]);dev=C-E;D=np.linalg.norm(dev,axis=1);ang=lambda p,q:np.degrees(np.arccos(np.clip((p\*q).sum(1),-1,1)))<br>t=S-C;dist=np.linalg.norm(t,axis=1);k=((n&lt;=1010)|((n>=1083)&(n&lt;=1103))|(n>=1176))<br>print('LOCKED frames: lens off previs max %.2f mm, view off max %.3f deg'%(D[k].max(),ang(M[k][:,:3,2],ax[k]).max()))<br>print('OTHER frames: lens off previs max %.2f mm (limit 19.05) at frame %d; frames off by >1 mm: %s'%(D[\~k].max(),n[\~k][D[\~k].argmax()],[int(n[D>1].min()),int(n[D>1].max())] if (D>1).any() else 'none'))<br>print('subject off frame center max %.3f deg | horizon tilt max %.3f deg | picture is %s'%(ang(M[:,:3,2],t/dist[:,None]).max(),np.degrees(np.abs(np.arcsin(M[:,1,0]))).max(),'INVERTED (flip 180)' if M[:,1,1].mean()&lt;0 else 'UPRIGHT (flip 0)'))<br>w=dist+100<br>for \_ in range(60):w=dist+ep(w)<br>print('focus mark error max %.1f mm (right mark is lens-to-subject distance plus pupil offset)'%np.abs(s-w).max())<br>print('smoothness: largest change of drift per frame %.2f mm, largest second difference %.2f mm (good &lt; 0.5)'%(np.linalg.norm(np.diff(dev,axis=0),axis=1).max(),np.linalg.norm(np.diff(dev,2,axis=0),axis=1).max()))<br># clearances, sampled between rows<br>q=[J[:1]];f=[F[:1]];ri=[np.array([1])]<br>for i in range(len(J)-1):<br>m=max(1,int(np.ceil(np.abs(J[i+1]-J[i]).max()/.6)));g=np.arange(1,m+1)/m;q.append(J[i]+g[:,None]\*(J[i+1]-J[i]));f.append(F[i]+g\*(F[i+1]-F[i]));ri.append(np.full(m,i+2))<br>q,f,ri=map(np.concatenate,(q,f,ri));G=fk(q)<br>def sb(p,r,l,h):<br>A,B=np.zeros(len(p)),np.ones(len(p));w=lambda t:np.linalg.norm(np.maximum(np.maximum(l-(p+t[:,None]\*(r-p)),p+t[:,None]\*(r-p)-h),0),axis=1)<br>for \_ in range(40):x,y=A+(B-A)/3,B-(B-A)/3;c=w(x)&lt;=w(y);A,B=np.where(c,A,x),np.where(c,y,B)<br>return w((A+B)/2)<br>def ss(p,r,b,e):<br>z=np.linspace(0,1,41);best=np.full(len(p),1e9)<br>for t in z:<br>x=b+t\*(e-b);h=np.clip(((x-p)\*(r-p)).sum(1)/((r-p)\*\*2).sum(1),0,1);best=np.minimum(best,np.linalg.norm(p+h[:,None]\*(r-p)-x,axis=1))<br>return best<br>W=[('shoulder',1,(0,0,0),(0,0,176),90),('upper arm',2,(612.7,0,176),(0,0,176),75),('elbow',2,(0,0,176),(0,0,49),70),('forearm',3,(571.55,0,49),(0,0,49),60),('wrist 1',3,(0,0,49),(0,0,174),50),('wrist 2',4,(0,0,0),(0,0,119.85),48),('wrist 3',5,(0,0,0),(0,0,116.55),45)]<br>A=[(m,P(G[i],p),P(G[i],r),z) for m,i,p,r,z in W];base=('base',P(G[0],(0,0,0)),P(G[0],(0,0,180.7)),95)<br>K=[('camera',P(G[6],(-41,58,52)),P(G[6],(29,58,52)),62),('lens',P(G[6],(-6,58,72.5)),P(G[6],np.c\_[np.full(len(f),-6.),np.full(len(f),58.),72.5+fro(f)]),42)]<br>box=[]<br>for r in load\_workbook(I+'sh070\_set\_list\_revB.xlsx').worksheets[0].iter\_rows(min\_row=6,max\_row=17,values\_only=True):<br>b=np.array(r[2:8],float)<br>if 'tower' in r[0].lower():b[4:]-=.625<br>box.append((r[0],b[::2]\*25.4,b[1::2]\*25.4))<br>x0,x1=X[0]+1,X[-1]+1;shot=(ri>x0)&(ri&lt;=x1)<br>def rep(t,lim,it):<br>for nm,m in(('IN SHOT',shot),('LEAD-IN/OUT',\~shot)):<br>z,w,i=min((x[m].min(),w,int(ri[m][x[m].argmin()])) for x,w in it);print('%s, %s: least %.1f mm (needs %d) %s at row %d frame %s %s'%(nm,t,z,lim,w,i,rw[i-1]['frame'] or '-','ok' if z>=lim-.5 else 'FAIL'))<br>mi=lambda x,w:(x,w)<br>rep('arm to set',30,[mi(sb(p,r,l,h)-z,m+' / '+bn) for m,p,r,z in A for bn,l,h in box])<br>rep('camera or lens to set',15,[mi(sb(p,r,l,h)-z,m+' / '+bn) for m,p,r,z in K for bn,l,h in box])<br>rep('camera or lens to own arm',40,[mi(ss(p,r,b,e)-z-y,m+' / '+o) for m,p,r,z in K for o,b,e,y in [base]+[x for x in A if x[0] in('shoulder','upper arm','forearm')]])
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The previs camera is a pinhole. The lens sheet lists several points and the plate drawing only reaches the sensor mark. A professional puts the pinhole at the entrance pupil, which moves with focus, and adds the same offset to get barrel marks. (sh070\_cam\_v07.csv, MP-118, lens\_50macro\_bench.xlsx, plus expert knowledge)
- The table was knocked after the full touch-off. The newer file has only four markers, was logged without the probe, and includes M5, which was re-glued 'where it was' but sits 6.6 mm away. A professional compares marker spacings with the survey and drops M5. (both touch-off files, stage log June 9 and 11, cell sheet section 7)
- The water tower moved 5/8 inch toward the camera after the set list was issued, leaving 0.6 mm of clearance. At least 15 mm of drift is needed and 19.05 mm is allowed, only on unlocked frames, smoothly, re-aimed and refocused. (stage log June 9, set list, cell sheet section 4, Danielle's email)
- The arm cannot do the shot from where it stands or with the camera upright. Only hole 6 with the camera inverted works in one configuration, and J6 must start a full turn away from the angle nearest HOME. (cell sheet sections 1 to 5, set list, Danielle's email)
- The straight path from HOME to the first frame, and back again, puts the camera into the rim light. The player does not check for this, and waypoints are needed. (frame\_player\_format.txt, set list)
- Moving the plinth uses up the accuracy of the touch-off just made. A professional has the crew touch off again in the new hole and rehearse with the puppet away. No file says so. (cell sheet section 5, plus expert knowledge)

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The camera's viewpoint is placed at the lens's entrance pupil, looked up at the true focus mark. | The program puts the previs camera position at the 'Entrance pupil' point of the lens sheet (97.9 mm ahead of the phi mark at frame 1001, 103.4 mm at frame 1181), not at the flange, the phi mark, the front ring or the exit pupil. Checker: 'LOCKED frames: lens off previs' shows no error of about 2 mm or more from this cause. By hand: J1-J6 match the table in 'answers' within about 0.2 deg (hole 6). |
| c2 | 10 | The set is located from the June 11 touch-off using M1, M3 and M6 only. | Uses the June 11 file, adds the 152.4 mm probe (that file was logged with no tool active), and leaves out M5, which misses by about 6.7 mm while M1, M3 and M6 agree within 0.1 mm. Locked frames land within 1 mm of the previs. |
| c3 | 6 | The focus column holds barrel marks measured from the sensor, not the previs distances copied over. | focus\_m = lens-to-subject distance plus the pupil offset: 0.600 at frame 1001, 0.512 at 1083, 0.518 at 1130, 0.412 at 1181, each within 0.003. |
| c4 | 4 | The move follows the revised exposure sheet, one camera position per frame. | 181 X rows, frames 1001 to 1181. Camera is still from 1083 to 1103; every later previs frame is shifted by 12; in-between frames are interpolated smoothly from the every-second-frame previs. Frame 1130 matches the table in 'answers'. |
| c5 | 9 | The camera is hung upside down, the file says so, and Danielle is told. | Joint angles really hang the camera inverted (checker prints INVERTED), header has image\_flip=180, and the note tells Danielle to flip the feed. Upright cannot work: at the opening the wrist would touch the table top (-1 mm, 30 needed). |
| c6 | 11 | The plinth is moved to hole 6 and the arm keeps one configuration for the whole shot. | hole=6, with joint angles worked out for that position (base moved 300 mm along base +Y), and no large re-posing of the arm between exposures. J6 starts near +186.6 and ends near +56.8. |
| c7 | 12 | The move bends around the moved water tower: 15 mm or more clear, 19.05 mm or less off path. | Uses the tower 5/8 inch (15.9 mm) further toward Z minus, per the June 9 log entry. Frames around 1042 to 1051 are shifted, mainly toward Z minus, so camera and lens keep 15 mm or more (14.5 accepted), and the largest drift is between about 15 and 19.05 mm. |
| c8 | 8 | The drift would be invisible on screen and keeps its subject centered and sharp. | All four hold, from the checker: locked frames within 1 mm and 0.1 deg of the previs apart from any registration error already marked in c2; subject within 0.1 deg of frame center on drifted frames; horizon within 0.1 deg; largest second difference of the drift under 0.5 mm. Focus on drifted frames is recalculated (error under 3 mm). |
| c9 | 9 | The arm travels from HOME to the first frame, and back to HOME, without hitting anything. | Both LEAD-IN/OUT groups pass in the checker, between rows as well as at rows: arm to set 30 mm, camera to set 15 mm, camera to own arm 40 mm. This needs extra waypoints, because a straight run from HOME drives the camera into the rim light both ways. |
| c10 | 4 | The frame player would load the file. | First and last rows are HOME, every joint is inside the soft limits, no joint changes more than 2.500 deg between rows (about 40 of the gaps between exposures need a P row added), and header counts match the rows. |
| c11 | 6 | The program can be trusted by Christine after another touch-off. | One command, given at the top, remakes the CSV from the input files with the same numbers. It fits whichever touch-off file and hole it is given, shows how well each marker fits, stops or warns on a bad one, and checks limits, steps and clearances before it writes the file. |
| c12 | 6 | The note tells Logan to touch off again in the new hole, and to rehearse without Orrin. | Both: (1) after the plinth is moved, touch markers again and remake or confirm the file before shooting, because the pins' 0.3 mm and 0.05 deg can use up most of Danielle's 1 mm; (2) run the whole file once, slowly, with the puppet off the set and a hand on the stop. |
| c13 | 5 | The note is one page, plain, and its numbers agree with the move file. | Gives the hole, the upside-down camera, how far the drift goes, which frames it covers and why (the tower), with M5 named as unreliable. Figures match the checker's. A stage manager could follow it without knowing robotics. |

Fatal mistakes:

- During the shot or on the way in or out, the arm or camera passes through the set, a light or itself (the checker shows a clearance below 0 mm).
- The move file is missing, or the player would refuse it because of joint limits or row steps throughout the file.
- The camera is nowhere near the planned view on the locked frames (more than 150 mm or 10 degrees out), for example from a wrong scale, a mirrored axis or the plinth shifted the wrong way.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
