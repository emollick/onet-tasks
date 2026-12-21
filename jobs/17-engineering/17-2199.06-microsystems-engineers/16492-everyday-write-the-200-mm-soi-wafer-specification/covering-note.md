Rebecca,

MS-0147 Rev A and its basis sheet are ready for Friday's change board. Signatures, effective date and the Rev A history date are blank. MS-0112 Rev C is unchanged. The spec can go to both wafer houses once it is released. The basis sheet has prices and design numbers, so keep it in the building.

**For Marisol: neither house meets the spec with its standard product**

| Source | Limit | Option for the RFQ | Charge |
|---|---|---|---|
| Laurentide | Back surface data matrix ID (R30) | -DM | US$650 setup |
| Laurentide | Nine thickness sites per wafer (R15, R16) | -9S | None, must be on the order |
| Hokuei | Handle 725 ±10 µm (R8), which also keeps total thickness within 800 µm (R18) | -T10 | +4 % |
| Hokuei | Handle resistivity 1 to 20 Ω·cm (R6) | -R20 | None, must be on the order |
| Both | Back surface oxide kept, not stripped (R23) | State it on the order | None |

The RFI did not ask about some items, mainly wafer-by-wafer buried oxide and resistivity data. The "RFQ options" tab lists what each house should confirm in its quote.

**Limits that changed most from Rev C**
- **Device layer:** 60.0 ±0.6 µm at every site, with a range of 1.0 µm maximum within a wafer.
- **Buried oxide:** 2.00 ±0.10 µm. Tuan's capacitance budget sets the bottom and Cedar Mill's release process sets the top. Laurentide's standard tolerance just fits.
- **Back oxide:** now kept, where Rev C had it stripped. Stripped wafers would fail Cedar Mill's 60 µm bow limit.
- **No margin on spring alignment:** notch error plus bond rotation uses all of Tuan's 2.0°.

All of Victoria's open NCR actions and her five notes are in. The "Trace" tab shows where each one went.

**Please have these confirmed before release**
1. **Victoria:** Are "LS" and "HW" acceptable as supplier codes at the start of wafer IDs? LS follows Rev C; I made up HW for Hokuei.
2. **Victoria:** Can the certificate go to Cedar Mill as well as to us? I assumed yes, because it carries the surface metals results they need for each lot.
3. **Victoria:** Are the inspection frequencies for edge profile, chips, cracks and surface condition right? Rev C gave none, so I set them.
4. **Tuan:** Do the site angles run counterclockwise from the notch, viewed from the device side? His memo doesn't say.
5. **Henry, with Cedar Mill:** Are thickness variation, bow and warp read inside the 95 mm radius? I assumed so.
6. **Peggy:** Are the titles of SEMI T7 and MF1152 correct? They are new to this spec and I had no catalog to check against.

I dated the basis sheet 12 Feb; change it if you file on another day.

Ben

Files are in /work/output:
- MS-0147_RevA.docx
- MS-0147_RevA_Basis.xlsx
