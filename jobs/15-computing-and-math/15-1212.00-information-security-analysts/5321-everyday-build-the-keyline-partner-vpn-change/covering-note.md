Keoni,

The change script and our half of Keyline's parameter sheet are both done, ready for Tamika and Tuesday's board.

**For the NAT register:** I used **172.31.240.208/28**, the lowest block marked Free, and crypto map entry 80.

| NAT address | Our host |
|---|---|
| 172.31.240.209 | SRV-IMGVIEW |
| 172.31.240.210 | SRV-IBMI-PROD |
| 172.31.240.211 | SRV-IMGEXP01 |
| 172.31.240.212 | SRV-B2B-SFTP |
| 172.31.240.213 | SRV-NMS01 |

- **Crypto:** Keyline supports everything in the preferred column, so no CISO exception is needed.
- **Flows:** The script builds request lines 1, 2, 3, 5 and 6. Line 4, the file share, was withdrawn, so it isn't built.
- **Keyline's sheet:** It shows only our NAT addresses and public peer IP, and I left Victoria's entries as they were. The script has real internal addresses, so keep that one in house.

**How it was checked:** I had no ASA to run it on. I checked it offline against a model of Wednesday's config:
- The rules land above the deny lines.
- Each approved flow matches its rule, NAT and route.
- The backout returns the config to exactly where it started.

That doesn't prove the ASA accepts every command, so have a second engineer read it before Thursday.

**Before Thursday:**
1. **Author line:** It's blank in the script header. Please fill it in.
2. **Key:** Kwame edits only block 3.3, replacing `<PSK>` on both lines. If he pastes it unedited, the firewall takes the text `<PSK>` as the key.
3. **Testing:** Victoria needs a workstation and a login on KDSBATCH2 that night, because three of the five flows start on her side. The sheet asks for both. Kwame needs to be able to ping from SRV-NMS01.

**Before January 4:** Keyline's clerks will reach the image viewer and the IBM i at .209 and .210. If those certificates are checked by name, Keyline will need DNS or hosts entries for them. The request doesn't mention this, so it's worth asking Jorge and Tuan.

Files are in output/:
- CHG0049377_rke-edge-fw01_KEYLINE.txt
- Keyline_VPN_parameter_sheet.xlsx
