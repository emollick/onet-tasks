Rachel, the four corrected programs and your change list are ready. I checked the logic in a desk simulation, but nothing has been run on a robot.

I found six faults across the four programs:
- **25s going on top of #3:** the layer was figured on 5 bags for both sizes.
- **25s past the first layer:** the 25 lb recipe never set its bag height, so the robot was still using the 50 lb height. By layer 12 it would have been letting go over 10 inches too high. Nobody has seen this one yet.
- **Crooked bags:** the robot was letting go before it reached the drop point. It now stops there first.
- **Bumped forks and NO BAG IN GRIP:** the next bag was called while the forks were still in the rollers.
- **B never used, or overfilled:** the "is B full" check was reading A's count.
- **Bag one spot over after a restart:** bags were counted before they were placed.

All of Dennis's speeds are still in, and I left the taught points and slots alone. The only cycle cost should be a brief stop at each drop.

For Friday:
- **Load all four together.** The bag count moved from PALMAIN to PLACEBAG, so a mix of old and new counts every bag twice or not at all.
- **Zero both counts first.** On Tuesday, A was left with six bags on it and a count of 6.
- **T1 won't prove the crooked-bag fix.** It's slow enough to hide the old problem, so watch the first couple of layers in Auto at full speed.

There's one thing I left unchanged because nobody has logged it. If someone lifts a called bag off the pick rollers, as at a size change, the robot can sit waiting with no beacon. Turning DO[1] off gets it going again, and the one-line fix is in the change list if you want it.

Also ask Beverly about the 7/10 pallet that Tuan counted at 49 bags, in case it shipped short.

Files are in output/:
- PALMAIN.LS
- CALCPLC.LS
- PICKBAG.LS
- PLACEBAG.LS
- Palletizer change list.pdf
