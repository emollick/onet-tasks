HARBOR_MUSIC drive scan                                   W. Bowman, Fri 9 Jan 2026

Copied the music folder off each booth laptop Thursday night, then ran the scan on
my Mac Friday. Audio files only. Mounts as /Volumes/HARBOR_MUSIC.

Where things were and where they are now (folders underneath are unchanged):

  M/V Gansevoort     /Users/boothgans/Music/DJ/                   -> GANSEVOORT/
  M/V Peck Slip      C:\Users\Booth\Music\DJ Library\            -> PECK_SLIP/
  M/V Schermerhorn   Macintosh HD /Users/ruthsingh/Music/
                     Traktor Library/                             -> SCHERMERHORN/

Nothing left on the laptops. If it isn't in the scan it wasn't in the folder.

Columns
  path               full path on the drive
  size_bytes, modified
  codec, sample_rate, bit_depth, bitrate_kbps    from ffprobe
  duration_s         from the file header
  decoded_s          how much audio actually came out when decoded end to end
  decode_errors      errors while doing that
  lead_silence_ms    silence before the first sound (below -60 dB)
  cutoff_khz         where the top end stops
  cutoff_shape       hard = drops off a cliff, soft = tails away, none = runs to the top
  lufs_i, true_peak_db
  pcm_md5            checksum of the decoded audio, tags not included
  fp_cluster         fpcalc fingerprint on the first 120 s, files that match get the
                     same number. Six came back blank, didn't chase them.

Exports (both rekordbox XMLs and Ruth's collection.nml) were taken Thursday 8 Jan
before the copy.
