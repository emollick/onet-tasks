BL04 is cut: 54 items and 46 shots, dated June 12. The register and the lock file agree with each other. The lock matches the BL03 layout, but I couldn't run the farm preflight here.

**Raul: 24,330 frames to re-render**, across 25 shots. That includes 480 for 060_0045, which is new, and 050_0040 at its trimmed 1,200.

**Pick-ups (Agnieszka, Douglas, William, Joshua)**
The `Pickups BL04` tab has 49 rows over 28 shots. Three of those shots (020_0020, 020_0030 and 050_0050) only need a repath, so they show 0 frames.

- **Kelp rollbacks, Agnieszka:** lookdev goes back to v009 in 030_0010, 030_0030, 030_0040 and 030_0070.
- **Seal rollbacks, Agnieszka:** 030_0040 and 060_0045 go back to rig v006 and lookdev v009. Both need a new cache first.
- **Other rollbacks:**
  - 030_0060: shark rig to v003 and bay floor to v004.
  - 040_0030: bay floor to v004.
  - 040_0050: whale lookdev to v008.
  - 040_0060: whale lookdev to v008 and bay floor to v004.
- **Recaches, William:** 030_0040, 040_0040, 060_0030, 060_0045 and 070_0040. 060_0030 goes to diver rig v008, so the old animation needs the fin_ctl remap script.
- **Recache, Joshua:** 030_0060.

**Kayla, please check these**
- **Harbor seal stays on the old model.** Model v006 and lookdev v010 are approved, but they only work with the rig that was sent back for the jaw pop. BL04 keeps model v005 and rig v006, with lookdev v009. CR-051 and CR-056 are marked "Held for BL05".
- **This morning's whale lookdev v009 is not in BL04.** CR-079 hasn't been reviewed, so it stays Open. The baseline is v008.
- **Three BL03 pick-ups were never closed,** and the scan shows they still aren't fixed: 010_0030 ocean, 030_0020 kelp and 070_0040 pelican cache. They are marked "Rolled to BL04" and appear again on the new tab.
- **Some register text is mine.** I wrote the BL04 baseline note, the W-04 reason, and the descriptions for 060_0045, the buoy and the splash, based on the CRs and review notes. The retired lantern rows stay, with BL04 and the file path left blank.

Files are in /work/output:
- UTW_config_register.xlsx
- UTW_BL04_lock.json
