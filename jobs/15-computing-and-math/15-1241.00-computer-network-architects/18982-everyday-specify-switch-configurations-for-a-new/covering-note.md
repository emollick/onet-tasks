Dear Ms. Hunter,

The Fridley site specification package is complete: four configuration files, the port and address schedule, and the network diagram. I compared the configurations with the schedule port by port, and checked both against your standard, the drop schedule and your Northeast core. They agree. The diagram comes from the same data. The configurations have not been loaded on a switch, so Mr. Duncan's bench load on January 4 will be their first test.

**Results**
- **Drops:** Of the 149 drops, 141 are patched, including the 15 access points. The other eight are spares with no switch port: M-014, M-032, M-038, A-020, A-021, A-022, B-015 and B-040.
- **PoE:** The highest load is 388 W on FRD-IDFB-AS03, against the 592 W limit.
- **WAN:** Both Fridley ports match your Northeast settings for cost, authentication, network type, BFD and shaping.
- **Conflicts:** I found none among the documents you sent.

**For Mr. Duncan**
- **Fixed-speed ports:** Three ports are set to 100/full to match their devices:

| Drop | Device | Switch | Port |
|---|---|---|---|
| M-034 | CTP-02 plate processor | FRD-MDF-AS01 | Gi1/0/29 |
| A-033 | BND-01 cutter 1 | FRD-IDFA-AS02 | Gi1/0/27 |
| B-006 | MAL-01 inserter 1 | FRD-IDFB-AS03 | Gi1/0/6 |

- **Differences from the Northeast build:** The login banner uses # as its delimiter, because a typed ^C does not load cleanly from a text file. The unused management port Gi0/0 is labeled UNUSED, as NS-07 section 2 requires.
- **SSH access:** MGMT-IN is identical to Northeast's, as NS-07 requires, so it admits only Northeast addresses. Nobody can open SSH to a switch from inside Fridley. If both circuits fail, access is by console only.

**To confirm at Northeast before January 11** (I could not see these in the files)
1. The firewall has a return route and internet policy for 10.24.0.0/20. Without them, Fridley will have no internet access.
2. The TACACS+, syslog and SNMP servers accept 10.24.15.1, 10.24.0.11, 10.24.0.12 and 10.24.0.13.
3. The DHCP scopes exist for VLANs 15, 20, 30, 40, 60 and 65.

I left "Drawn" and "Checked" blank in the diagram's title block, to be filled in on our side. I also gave the diagram no drawing number.

Files are in output/:
- FRD-MDF-CS01.txt
- FRD-MDF-AS01.txt
- FRD-IDFA-AS02.txt
- FRD-IDFB-AS03.txt
- 26-0417_Fridley_Port_and_Address_Schedule.xlsx
- 26-0417_Fridley_Network_Diagram.pdf
