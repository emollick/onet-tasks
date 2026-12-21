STAGE RIG: HOW FILES GET PLAYED
Edward Crabtree, rev. October 5, 2026. Goes with template map r14.

The short version: your MIDI file goes in, the rig plays it, Amy records what
comes out. Nobody opens it and fixes it in between.

FILE
  Standard MIDI File, type 1, 960 ticks per quarter.
  Conductor track first (tempo, meter, markers), then one track per instrument,
  named and channelled as on the Tracks tab. One port.
  Tick zero is 01:00:00:00 of the picture, whatever bar the music starts in.
  Fill the space before the first bar however suits you.

PLAYBACK
  The sampler host follows the tempo map in the file. It starts at tick zero
  with the first frame of picture and free-runs from there.
  Track delays are all at zero and stay there, because three shows share
  this template. No quantise, no humanise, no groove on the way in.
  Nothing is chased. If a patch needs a controller or a keyswitch, send it.

KEYS
  Key names on the map are the names each maker prints on the panel:
    Aldergrove Strings    middle C is C3
    Room B Percussion     middle C is C3
    Bexley Winds          middle C is C4
    Foundry Brass         middle C is C4
  Keyswitches latch. Give them 10 ms or more before the note they are for.
  All patches play at sounding pitch.

ROOM
  The samples have the room in them. From the last key up it takes
  1.8 seconds to get to silence.

Problems: edward.crabtree@southerncrescentair.com, or the rig room, B2-114.
