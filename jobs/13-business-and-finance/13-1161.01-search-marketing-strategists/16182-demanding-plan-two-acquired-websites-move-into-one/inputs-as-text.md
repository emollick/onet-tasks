# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## budget\_for\_site\_moves.eml

[Open the file](inputs/budget_for_site_moves.eml) · email, 1 KB

```
From: Raul Elliott <relliott@manakinfuel.com>
To: Leticia Wang <lwang@manakinfuel.com>
Cc: Michelle Wright <mwright@manakinfuel.com>
Date: Tue, 20 Jan 2026 07:58:14 -0500
Subject: Re: Money for the two website moves

Leticia,

I can set aside $24,000 for this in calendar 2026. That is both sites together and it has to cover everything outside the regular budget: extra advertising to fill in while the sites settle, fees to anybody, any hosting we keep paying for. Writers' and Dmitri's time is already in the budget, so don't count that.

I don't have any more to give you before next January, so please bring the committee something that fits. If you don't need it all I won't be upset.

The existing search campaigns and the $900 a month for our own names are untouched by this.

Raul

On Fri, Jan 16, 2026 at 4:55 PM Leticia Wang <lwang@manakinfuel.com> wrote:
> Raul, before Michelle starts on the plan for moving the two websites, can you
> tell me what we have to spend on it? Last time we leaned on paid search for a
> couple of months to cover the dip and I'd expect to again.
> Thanks, Leticia
```

## dns\_registrar\_printout\_2026-01-13.txt

[Open the file](inputs/dns_registrar_printout_2026-01-13.txt) · text, 2 KB

```
DNS / REGISTRAR PRINTOUT                                     pulled 2026-01-13 15:22 by djordan
==========================================================================================

DOMAIN  nansemondgas.com
  Registrant ........ Nansemond Holdings, Inc.      (admin delegated to Manakin per agreement)
  Registrar ......... registrar account "manakin-web"
  Created ........... 1998-06-11
  Expires ........... 2027-06-11      auto-renew ON

  ; zone
  @                3600  A       203.0.113.40            ; Manakin web server
  www              3600  CNAME   nansemondgas.com.
  pay              3600  CNAME   nansemond.paybill.example.  ; bill-pay vendor
  tanks            300   CNAME   gw4.tankwatch.example.      ; tank monitors report here
  mail             3600  A       203.0.113.52
  autodiscover     3600  CNAME   mail.nansemondgas.com.
  @                3600  MX 10   mail.nansemondgas.com.
  @                3600  TXT     "v=spf1 mx ip4:203.0.113.52 -all"
  @                3600  TXT     "google-site-verification=9tq-NGO-owner-seller"
  @                3600  TXT     "google-site-verification=Xw2-MFP-webteam"

  TLS certificate (web server)
    Names ........... nansemondgas.com, www.nansemondgas.com
    Issued .......... 2025-08-19
    Expires ......... 2026-08-19      one-year paid cert, installed by hand, no auto-renew
    Site forces https: yes  (HSTS max-age=31536000)

------------------------------------------------------------------------------------------

DOMAIN  rockfishoil.com
  Registrant ........ Nancy Alexander
  Registrar ......... her own account, not yet moved to ours
  Created ........... 2001-08-30
  Expires ........... 2026-08-30      auto-renew OFF

  ; zone (run by the old web shop)
  @                14400 A       198.51.100.17           ; old web shop shared server
  www              14400 A       198.51.100.17
  @                14400 MX 0    mx.oldhost.example.     ; 3 mailboxes, forwarding to manakinfuel.com

  TLS certificate .... none. Site is http only.
  Search Console ..... not verified by anyone here. Nancy thinks her nephew set it up in 2016.

------------------------------------------------------------------------------------------

DOMAIN  goochlandoil.com   (moved 2023-03-07, for reference)
  Expires ........... 2027-01-22      auto-renew ON
  @                3600  A       203.0.113.40

end
```

## goochland\_move\_weekly\_clicks.csv

[Open the file](inputs/goochland_move_weekly_clicks.csv) · CSV table, 1 KB

| week\_starting\_2023 | organic\_clicks\_2023 | organic\_clicks\_same\_week\_2022 |
|---|---|---|
| 2023-01-10 | 1378 | 1284 |
| 2023-01-17 | 1352 | 1262 |
| 2023-01-24 | 1381 | 1291 |
| 2023-01-31 | 1308 | 1240 |
| 2023-02-07 | 1293 | 1205 |
| 2023-02-14 | 1234 | 1168 |
| 2023-02-21 | 1225 | 1139 |
| 2023-02-28 | 1162 | 1082 |
| 2023-03-07 | 744 | 1018 |
| 2023-03-14 | 668 | 941 |
| 2023-03-21 | 654 | 872 |
| 2023-03-28 | 632 | 801 |
| 2023-04-04 | 611 | 733 |
| 2023-04-11 | 591 | 668 |
| 2023-04-18 | 560 | 611 |
| 2023-04-25 | 538 | 566 |
| 2023-05-02 | 518 | 528 |
| 2023-05-09 | 504 | 497 |
| 2023-05-16 | 488 | 471 |
| 2023-05-23 | 483 | 455 |
| 2023-05-30 | 476 | 446 |
| 2023-06-06 | 468 | 438 |
| 2023-06-13 | 470 | 441 |
| 2023-06-20 | 481 | 449 |
| 2023-06-27 | 464 | 437 |
| 2023-07-04 | 475 | 444 |

## locations\_listings\_and\_signs.xlsx

[Open the file](inputs/locations_listings_and_signs.xlsx) · Excel workbook, 9 KB

**Sheet: Google profiles 1-13-26**

| Store code | Business name | Address | Phone | Primary category | Hours | Rating | Reviews | Website | Status | Owner login |
|---|---|---|---|---|---|---|---|---|---|---|
| MK-01 | Manakin Fuel &amp; Propane | 4118 Deepwater Terminal Rd, Richmond, VA 23234 | (804) 555-0110 | Propane supplier | Mon-Fri 7:30-5:00; Sat 8:00-12:00 | 4.6 | 522 | https://www.manakinfuel.com/ | Verified | marketing@manakinfuel.com |
| MK-02 | Manakin Fuel &amp; Propane | 11206 Washington Hwy, Ashland, VA 23005 | (804) 555-0124 | Propane supplier | Mon-Fri 8:00-5:00 | 4.7 | 188 | https://www.manakinfuel.com/service-areas/hanover-va/ | Verified | marketing@manakinfuel.com |
| MK-03 | Manakin Fuel &amp; Propane | 1340 Broad Street Rd, Oilville, VA 23129 | (804) 555-0131 | Heating oil supplier | Mon-Fri 8:00-5:00 | 4.8 | 241 | https://www.manakinfuel.com/service-areas/goochland-va/ | Verified | marketing@manakinfuel.com |
| MK-04 | Manakin Fuel &amp; Propane | 6520 Mooretown Rd, Williamsburg, VA 23188 | (757) 555-0142 | Propane supplier | Mon-Fri 8:00-5:00 | 4.4 | 41 | https://www.manakinfuel.com/service-areas/williamsburg-james-city-va/ | Verified | marketing@manakinfuel.com |
| MK-05 | Manakin Fuel &amp; Propane | 2215 Puddledock Rd, Prince George, VA 23875 | (804) 555-0157 | Propane supplier | Mon-Fri 8:00-5:00 | 4.5 | 136 | https://www.manakinfuel.com/service-areas/tri-cities-va/ | Verified | marketing@manakinfuel.com |
| NG-01 | Nansemond Gas &amp; Oil | 817 Carolina Rd, Suffolk, VA 23434 | (757) 555-0163 | Propane supplier | Mon-Fri 7:30-5:00; Sat 8:00-12:00 | 4.7 | 386 | https://www.nansemondgas.com/ | Verified | web@nansemondgas.com |
| NG-02 | Nansemond Gas &amp; Oil - Chesapeake | 1609 S Military Hwy, Chesapeake, VA 23320 | (757) 555-0168 | Propane supplier | Mon-Fri 8:00-5:00 | 4.6 | 214 | https://www.nansemondgas.com/propane-delivery-chesapeake-va | Verified | web@nansemondgas.com |
| NG-03 | Nansemond Gas &amp; Oil - Generators, Gas Logs &amp; Grills | 3344 Virginia Beach Blvd, Virginia Beach, VA 23452 | (757) 555-0171 | Fireplace store | Tue-Sat 10:00-5:00 | 4.8 | 171 | https://www.nansemondgas.com/gas-logs | Verified | web@nansemondgas.com |
| NG-04 | Nansemond Gas &amp; Oil | 1915 Merrimac Trl, Williamsburg, VA 23185 | (757) 555-0175 | Propane supplier | Mon-Fri 8:00-5:00 | 4.6 | 97 | https://www.nansemondgas.com/propane-delivery-williamsburg-va | Verified | web@nansemondgas.com |
| NG-05 | Nansemond Gas &amp; Oil | 202 Armory Dr, Franklin, VA 23851 | (757) 555-0163 | Propane supplier | Mon-Fri 8:00-5:00 | 3.9 | 12 | https://www.nansemondgas.com/propane-delivery-franklin-va | Verified | web@nansemondgas.com |
| NG-06 | Nansemond Gas &amp; Oil | 6911 George Washington Mem Hwy, Gloucester, VA 23061 | (804) 555-0182 | Propane supplier | Mon-Fri 8:00-4:30 | 4.7 | 133 | https://www.nansemondgas.com/propane-delivery-gloucester-va | Verified | web@nansemondgas.com |
| NG-07 | Nansemond Marine Fuel Dock | 50 Bennetts Creek Landing, Suffolk, VA 23435 | (757) 555-0188 | Marine fuel dock | Daily 7:00-7:00 (seasonal) | 4.5 | 208 | https://www.nansemondgas.com/dock | Verified | web@nansemondgas.com |
| NG-08 | Nansemond Gas &amp; Oil - Eastern Shore | 230 Mason Ave, Cape Charles, VA 23310 | (757) 555-0191 | Propane supplier | Mon-Fri 8:00-4:30 | 4.6 | 74 | https://www.nansemondgas.com/shore | Verified | web@nansemondgas.com |
| RV-01 | Rockfish Valley Oil Co. | 2790 Rockfish Valley Hwy, Nellysford, VA 22958 | (434) 555-0144 | Heating oil supplier | Mon-Fri 8:00-5:00 | 4.9 | 263 | http://www.rockfishoil.com/ | Verified | (owner's personal account) |
| RV-02 | Rockfish Valley Oil Co. | 418 W Broad St, Waynesboro, VA 22980 | (540) 555-0129 | Heating oil supplier | Mon-Fri 8:00-5:00 | 4.8 | 119 | http://www.rockfishoil.com/page.php?id=53 | Verified | (owner's personal account) |
| RV-03 | Rockfish Valley Oil - Charlottesville | 977 Seminole Trl #214, Charlottesville, VA 22901 | (434) 555-0144 | Heating oil supplier | Open 24 hours | 4.2 | 33 | http://www.rockfishoil.com/page.php?id=47 | Verified | (owner's personal account) |
| RV-04 | Rockfish Valley Oil Co. | 61 Old Buena Vista Rd, Lexington, VA 24450 | (540) 555-0137 | Heating oil supplier | Mon-Fri 8:00-12:00 | 4.7 | 58 | http://www.rockfishoil.com/page.php?id=59 | Verified | (owner's personal account) |

**Sheet: Offices and signs**

| Sites and sign schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| W. Ortiz, 1/12/2026. New signs all read MANAKIN FUEL &amp; PROPANE |   |   |   |   |   |   |
| Store code | Site | What it is | Staff on site | Public access | New sign goes up | Note |
| MK-01 | Richmond | Headquarters, office and counter | 14 | Counter, showroom | - |   |
| MK-02 | Ashland | Office and counter | 5 | Counter | - |   |
| MK-03 | Oilville | Office and bulk plant | 6 | Counter | - |   |
| MK-04 | Williamsburg (Mooretown) | Office and counter | 4, going to 9 on 3/30 | Counter | - | Takes the Merrimac Trl people |
| MK-05 | Prince George | Bulk plant with counter | 5 | Counter | - |   |
| NG-01 | Suffolk | Main office, counter, plant | 17 | Counter | 4/14/2026 | Pylon and building sign same day |
| NG-02 | Chesapeake | Office and cylinder dock | 8 | Counter | 4/28/2026 |   |
| NG-03 | Virginia Beach | Showroom | 4 | Showroom | 6/17/2026 | Landlord's sign vendor, could not get an earlier date |
| NG-04 | Williamsburg (Merrimac) | Office | 5 | Counter | none | Lease up. Doors close Fri 3/27, everyone moves to Mooretown |
| NG-05 | Franklin | Two 30,000-gal tanks | 0 | None. Locked gate, drivers only | none | Fence placards only |
| NG-06 | Gloucester | Office and counter | 5 | Counter | 7/8/2026 | Crew is free earlier; this was just the order they were booked |
| NG-07 | Bennetts Creek dock | - | - | - | - | Not ours |
| NG-08 | Cape Charles | - | - | - | - | Not ours |
| RV-01 | Nellysford | Main office, counter, plant | 11 | Counter | 7/21/2026 |   |
| RV-02 | Waynesboro | Office and counter | 6 | Counter | 7/23/2026 |   |
| RV-03 | Charlottesville | Mailbox at a shipping store | 0 | None | none | Nancy kept it for checks. Box paid through June |
| RV-04 | Lexington | Counter and tank yard | 2 | Counter, mornings | 7/28/2026 |   |

## manakinfuel\_url\_inventory.xlsx

[Open the file](inputs/manakinfuel_url_inventory.xlsx) · Excel workbook, 14 KB

**Sheet: Pages**

| URL | Page title | Section | Status | Robots | Places covered | Release / notes | Last updated |
|---|---|---|---|---|---|---|---|
| https://www.manakinfuel.com/ | Propane, Heating Oil &amp; Generators in Central Virginia \| Manakin Fuel &amp; Propane | Home | Live | index |   |   | 2025-04-19 |
| https://www.manakinfuel.com/about/ | About Manakin Fuel &amp; Propane | About | Live | index |   |   | 2025-09-20 |
| https://www.manakinfuel.com/about/careers/ | Careers: Drivers, Technicians, Office | About | Live | index |   |   | 2025-08-20 |
| https://www.manakinfuel.com/about/community/ | In the Community | About | Live | index |   |   | 2025-03-12 |
| https://www.manakinfuel.com/about/history/ | Our History | About | Live - retiring | index |   | Comes down in the 3/20 release; forwards to /about/ | 2022-09-12 |
| https://www.manakinfuel.com/about/reviews/ | Customer Reviews | About | Live | index |   |   | 2025-06-06 |
| https://www.manakinfuel.com/account/ | MyManakin: Pay a Bill, Check Your Tank | Account | Live | index |   |   | 2025-02-25 |
| https://www.manakinfuel.com/account/auto-delivery/ | Sign Up for Automatic Delivery | Account | Live | index |   |   | 2025-04-21 |
| https://www.manakinfuel.com/account/energy-assistance/ | Fuel Assistance &amp; Help With Bills | Account | Live | index |   |   | 2025-05-11 |
| https://www.manakinfuel.com/account/payment-plans/ | Monthly Payment Plans | Account | Live | index |   |   | 2025-05-05 |
| https://www.manakinfuel.com/account/request-delivery/ | Request a Delivery | Account | Live | index |   |   | 2025-05-19 |
| https://www.manakinfuel.com/become-a-customer/ | Become a Customer | Contact | Live | index |   |   | 2025-10-08 |
| https://www.manakinfuel.com/builders-realtors/ | For Builders &amp; Realtors | Business | Live | index |   |   | 2025-04-09 |
| https://www.manakinfuel.com/contact/ | Contact &amp; Office Hours | Contact | Live | index |   |   | 2025-02-10 |
| https://www.manakinfuel.com/diesel/ | Diesel Fuel | Diesel | Live | index |   |   | 2025-04-26 |
| https://www.manakinfuel.com/diesel/jobsite-fueling/ | Jobsite &amp; Fleet Wet-Hose Fueling | Diesel | Live | index |   |   | 2025-05-11 |
| https://www.manakinfuel.com/diesel/off-road/ | Off-Road Diesel Delivery | Diesel | Live | index |   |   | 2025-05-01 |
| https://www.manakinfuel.com/gas-appliances/ | Gas Appliances &amp; Hookups | Appliances | Live | index |   |   | 2025-03-02 |
| https://www.manakinfuel.com/gas-appliances/fireplaces-logs/ | Gas Logs &amp; Fireplaces | Appliances | Live | index |   |   | 2025-07-23 |
| https://www.manakinfuel.com/gas-appliances/grills-outdoor/ | Grills, Fire Pits &amp; Outdoor Living | Appliances | Live - retiring | index |   | Comes down in the 3/20 release; forwards to /gas-appliances/ | 2022-03-27 |
| https://www.manakinfuel.com/gas-appliances/water-heaters/ | Gas Water Heaters | Appliances | Live | index |   |   | 2025-03-05 |
| https://www.manakinfuel.com/generators/ | Standby Generators | Generators | Live | index |   |   | 2025-11-18 |
| https://www.manakinfuel.com/generators/installation/ | Standby Generator Installation | Generators | Live | index |   |   | 2025-02-28 |
| https://www.manakinfuel.com/generators/maintenance/ | Generator Service Plans | Generators | Live | index |   |   | 2025-09-02 |
| https://www.manakinfuel.com/heating-oil/ | Heating Oil | Heating Oil | Live | index |   |   | 2025-09-26 |
| https://www.manakinfuel.com/heating-oil/budget-plans/ | Heating Oil Budget Plans | Heating Oil | Live - retiring | index |   | Comes down in the 3/20 release; forwards to /account/payment-plans/ | 2022-10-08 |
| https://www.manakinfuel.com/heating-oil/burner-service/ | Oil Burner Service &amp; Tune-Ups | Heating Oil | Live | index |   |   | 2025-03-19 |
| https://www.manakinfuel.com/heating-oil/delivery/ | Home Heating Oil Delivery | Heating Oil | Live | index |   |   | 2025-06-06 |
| https://www.manakinfuel.com/heating-oil/kerosene/ | Kerosene Delivery | Heating Oil | Live | index |   |   | 2025-08-15 |
| https://www.manakinfuel.com/heating-oil/price-protection/ | Price Protection: Cap &amp; Fixed-Price Plans | Heating Oil | Live | index |   |   | 2025-12-28 |
| https://www.manakinfuel.com/heating-oil/tank-replacement/ | Oil Tank Replacement &amp; Removal | Heating Oil | Live | index |   |   | 2025-10-11 |
| https://www.manakinfuel.com/hvac/ | Heating &amp; Cooling | HVAC | Live | index |   |   | 2025-11-18 |
| https://www.manakinfuel.com/hvac/air-conditioning/ | Air Conditioning Repair &amp; Installation | HVAC | Live | index |   |   | 2025-04-06 |
| https://www.manakinfuel.com/hvac/furnace-repair/ | Furnace Repair &amp; Replacement | HVAC | Live | index |   |   | 2025-05-13 |
| https://www.manakinfuel.com/hvac/heat-pumps/ | Heat Pumps &amp; Ductless Mini-Splits | HVAC | Live | index |   |   | 2025-08-13 |
| https://www.manakinfuel.com/hvac/maintenance-plans/ | HVAC Maintenance Plans | HVAC | Live | index |   |   | 2025-08-24 |
| https://www.manakinfuel.com/privacy/ | Privacy Policy | Legal | Live | index |   |   | 2025-11-05 |
| https://www.manakinfuel.com/propane/ | Propane for Home, Farm &amp; Business | Propane | Live | index |   |   | 2025-10-25 |
| https://www.manakinfuel.com/propane/autogas/ | Propane Autogas for Fleets | Propane | Live | index |   |   | 2025-07-24 |
| https://www.manakinfuel.com/propane/commercial/ | Commercial Propane Service | Propane | Live | index |   |   | 2025-11-24 |
| https://www.manakinfuel.com/propane/cylinder-refill/ | Cylinder Refills at Our Offices | Propane | Live | index |   |   | 2025-03-05 |
| https://www.manakinfuel.com/propane/farm/ | Propane for Farms: Grain Drying, Greenhouses, Barns | Propane | Live | index |   |   | 2025-09-06 |
| https://www.manakinfuel.com/propane/forklift-cylinders/ | Forklift Cylinder Exchange | Propane | Live | index |   |   | 2025-09-11 |
| https://www.manakinfuel.com/propane/home-delivery/ | Home Propane Delivery | Propane | Live | index |   |   | 2025-02-14 |
| https://www.manakinfuel.com/propane/tank-installation/ | Propane Tank Installation, Anchoring &amp; Relocation | Propane | Live | index |   |   | 2025-04-04 |
| https://www.manakinfuel.com/propane/temporary-heat/ | Temporary Heat for Construction Sites | Propane | Live | index |   |   | 2025-05-06 |
| https://www.manakinfuel.com/property-managers/ | For Property Managers | Business | Live | index |   |   | 2025-03-21 |
| https://www.manakinfuel.com/refer-a-friend/ | Refer a Friend | Contact | Live | index |   |   | 2025-10-20 |
| https://www.manakinfuel.com/resources/ | Resource Library | Resources | Live | index |   |   | 2025-05-08 |
| https://www.manakinfuel.com/resources/80-percent-fill-rule/ | Why Propane Tanks Are Filled to 80 Percent | Resources | Live | index |   |   | 2025-05-16 |
| https://www.manakinfuel.com/resources/autogas-fleet-savings/ | Is Autogas Right for Your Fleet? | Resources | Live | index |   |   | 2024-04-13 |
| https://www.manakinfuel.com/resources/automatic-vs-will-call-delivery/ | Automatic Delivery or Will-Call? How to Choose | Resources | Live | index |   |   | 2023-06-17 |
| https://www.manakinfuel.com/resources/bioheat-explained/ | Bioheat Explained | Resources | Live | index |   |   | 2025-01-09 |
| https://www.manakinfuel.com/resources/can-i-paint-my-propane-tank/ | Can I Paint My Propane Tank? | Resources | Live | index |   |   | 2025-08-09 |
| https://www.manakinfuel.com/resources/chimney-liner-oil-heat/ | Chimney Liners and Oil Heat | Resources | Live | index |   |   | 2023-06-20 |
| https://www.manakinfuel.com/resources/dual-fuel-heat-pump-propane/ | Dual Fuel: Pairing a Heat Pump With Propane Backup | Resources | Live | index |   |   | 2024-10-20 |
| https://www.manakinfuel.com/resources/forklift-cylinder-change/ | How to Change a Forklift Cylinder | Resources | Live | index |   |   | 2024-03-03 |
| https://www.manakinfuel.com/resources/furnace-vs-boiler/ | Furnace or Boiler: What's the Difference? | Resources | Live | index |   |   | 2025-05-01 |
| https://www.manakinfuel.com/resources/garage-workshop-heaters/ | Choosing a Garage or Workshop Heater | Resources | Live | index |   |   | 2023-09-07 |

… (74 more rows in the original file)

## nansemond\_transition\_license\_agreement.pdf

[Open the file](inputs/nansemond_transition_license_agreement.pdf) · PDF, 35 KB

```
--- page 1 of 4 ---
TRANSITION, LICENSE AND RETAINED BUSINESS AGREEMENT
This Agreement is made as of October 1, 2025 (the "Closing Date") between MANAKIN FUEL & 
PROPANE, INC., a Virginia corporation with its principal office in Richmond, Virginia ("Buyer"), 
and NANSEMOND HOLDINGS, INC., a Virginia corporation formerly doing business as 
Nansemond Gas & Oil, with its principal office in Suffolk, Virginia ("Seller"). It is delivered under 
Section 6.4 of the Asset Purchase Agreement of the same date (the "APA"). Capitalized terms not 
defined here have the meanings given in the APA.
1.  DEFINITIONS
1.1  "Acquired Business" means the retail and commercial propane, heating oil, kerosene, diesel and 
generator business conducted by Seller in the Territory.
1.2  "Territory" means the Virginia localities listed in Schedule A. The Territory does not include 
Accomack County or Northampton County.
1.3  "Retained Business" means (a) the sale of fuel, lubricants and supplies to vessels, marinas and 
commercial watermen, including the fuel dock at Bennetts Creek, and (b) the propane and heating oil 
business conducted in Accomack County and Northampton County.
1.4  "Licensed Marks" means the names NANSEMOND, NANSEMOND GAS & OIL and 
NANSEMOND GAS, the sailboat-and-flame logo, and any confusingly similar name.
1.5  "Licensed Domain" means nansemondgas.com and every hostname beneath it.
1.6  "License End Date" means May 31, 2026, or, if extended under Section 2.3, June 30, 2026.
1.7  "Tail Period" means the one hundred eighty (180) days following the License End Date.
1.8  "Site Content" means all text, photographs, calculators, tables and documents published at the 
Licensed Domain on the Closing Date.
2.  LICENSE OF NAME
2.1  Grant. Seller grants Buyer an exclusive, royalty-free license to use the Licensed Marks in the 
Territory for the Acquired Business from the Closing Date through the License End Date.
2.2  Reservation. Seller will continue to use the Licensed Marks in the Retained Business and reserves 
all rights not expressly granted. Seller has not sold and is not obligated to sell the Licensed Marks or 
the Licensed Domain.
2.3  Extension. Buyer may extend the License End Date one time, to June 30, 2026, by written notice 
received by Seller not fewer than forty-five (45) days before the then-current License End Date, 
accompanied by payment of Seven Thousand Five Hundred Dollars ($7,500). No other extension is 
available except by written amendment.
2.4  Quality. Buyer will maintain standards of delivery and safety no lower than those of Seller on the 
Closing Date.
2.5  Hostnames. The operation of any website, customer portal, payment page, telemetry service or 
mailbox at a hostname beneath the Licensed Domain is a use of the Licensed Marks.
Transition, License and Retained Business Agreement  |  MFP / NHI  |  Document 2025-0917-04  |  Execution version

--- page 2 of 4 ---
3.  LICENSED DOMAIN
3.1  Control. Seller has delegated administration of the Licensed Domain to Buyer through the end of 
the Tail Period. Seller remains the registrant.
3.2  Tail Period. During the Tail Period Buyer may use the Licensed Domain solely to forward visitors 
from web addresses beneath it to web addresses of Buyer's choosing, and, for the Retained Business, 
as provided in Section 4. No content, mail or application may be operated at the Licensed Domain 
during the Tail Period.
3.3  Return. On the first day after the Tail Period Buyer will return administration of the Licensed 
Domain to Seller, after which Seller may use it as Seller sees fit. Seller will consider in good faith a 
request to lengthen the Tail Period but is under no obligation to agree to one.
3.4  Records. Buyer will not alter the registrant record or allow the registration to lapse.
4.  RETAINED BUSINESS MATERIAL ON THE SITE
4.1  Pages, posts and documents at the Licensed Domain whose principal subject is the Retained 
Business ("Retained Material") belong to Seller. Buyer will not republish Retained Material on its own 
website.
4.2  When Buyer first forwards the Licensed Domain to its own website, Buyer will at the same time 
forward each address carrying Retained Material to the address Seller has designated in Schedule C.
4.3  All other Site Content was conveyed to Buyer under the APA. Buyer may republish it, provided 
the Licensed Marks are removed on or before the License End Date.
5.  END OF USE
5.1  On or before the License End Date Buyer will cease all use of the Licensed Marks, including:
(a)  on signs, vehicles, uniforms, tanks, invoices and stationery;
(b)  in the names of business listings, directory profiles and social media accounts;
(c)  in the text of advertisements and as purchased search terms; and
(d)  in web page titles, headings, descriptions and copy, except as Section 5.2 allows.
5.2  Statement of succession. Through December 31, 2026 Buyer may state, truthfully and without use 
of the logo, on one page of its website and in direct correspondence with existing customers, that it 
acquired the propane and heating oil business of Nansemond Gas & Oil in the Territory.
6.  LISTINGS AND ACCOUNTS
6.1  Seller has given Buyer administrative access to the directory, map and review profiles listed in 
APA Schedule 2.1(k), some of which concern the Retained Business.
6.2  Buyer will transfer ownership of profiles concerning the Retained Business to Seller on or before 
the License End Date and will not alter their names, reviews or contents in the meantime.
6.3  Social media accounts in the name of the Licensed Marks are Retained Business property. Buyer 
may post to them through the License End Date.
Transition, License and Retained Business Agreement  |  MFP / NHI  |  Document 2025-0917-04  |  Execution version

--- page 3 of 4 ---
7.  REMEDIES; NOTICES
7.1  The parties agree that use of the Licensed Marks after the License End Date would cause harm not 
readily measured in money. Seller may seek injunctive relief in the Circuit Court of the City of 
Suffolk, and Buyer will pay liquidated damages of $1,000 for each day such use continues after five 
(5) days' written notice.
7.2  Notices are effective when received, by hand, by overnight courier, or by certified mail, at Seller's 
office, 817-B Carolina Road, Suffolk, Virginia 23434, Attention: President. Electronic mail is not 
notice.
7.3  This Agreement is governed by the laws of the Commonwealth of Virginia.
NANSEMOND HOLDINGS, INC.
By:  [signed]   Its: President   Date: 10/1/2025
MANAKIN FUEL & PROPANE, INC.
By:  [signed]   Sean Matthews, President   Date: 10/1/2025
Transition, License and Retained Business Agreement  |  MFP / NHI  |  Document 2025-0917-04  |  Execution version

--- page 4 of 4 ---
SCHEDULE A  -  TERRITORY
Cities of Chesapeake, Franklin, Hampton, Newport News, Norfolk, Poquoson, Portsmouth, Suffolk, 
Virginia Beach and Williamsburg; counties of Gloucester, Isle of Wight, James City, Mathews, 
Southampton, Surry, Sussex and York.
SCHEDULE B  -  LICENSED DOMAIN: HOSTNAMES IN USE AT CLOSING
Hostname
Use
nansemondgas.com, www
Public website
pay
Customer bill payment (hosted by vendor)
tanks
Tank monitor gateway
mail, autodiscover
Staff mail
SCHEDULE C  -  ADDRESSES DESIGNATED BY SELLER (Section 4.2)
Retained Material concerning
Forward to
Section 1.3(a), vessels, marinas, watermen, fuel 
dock
https://www.nansemondmarine.com/
Section 1.3(b), Accomack and Northampton 
Counties
https://www.nansemondshore.com/
Transition, License and Retained Business Agreement  |  MFP / NHI  |  Document 2025-0917-04  |  Execution version
```

## nansemondgas\_crawl\_2026-01-12.csv

[Open the file](inputs/nansemondgas_crawl_2026-01-12.csv) · CSV table, 39 KB

| Address | Status Code | Status | Redirect URL | Title 1 | H1-1 | Indexability | Indexability Status | Content Type | Word Count | Crawl Depth | Inlinks | Referring Domains | Organic Clicks 2025 | Organic Leads 2025 | Last Modified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| https://www.nansemondgas.com/ | 200 | OK |   | Propane, Heating Oil &amp; Generators in Hampton Roads \| Nansemond Gas &amp; Oil | Keeping Hampton Roads Warm Since 1951 | Indexable |   | text/html | 420 | 0 | 38 | 118 | 24380 | 402 | 2022-04-11 |
| https://www.nansemondgas.com/about-us | 200 | OK |   | Our Story \| Nansemond Gas &amp; Oil | Three Generations in Suffolk | Indexable |   | text/html | 1226 | 3 | 17 | 3 | 230 | 22 | 2019-11-25 |
| https://www.nansemondgas.com/ac-repair-chesapeake-va | 200 | OK |   | AC Repair in Chesapeake, VA \| Nansemond Gas &amp; Oil | AC Repair in Chesapeake, VA | Indexable |   | text/html | 339 | 4 | 4 | 1 | 130 | 7 | 2022-01-31 |
| https://www.nansemondgas.com/ac-repair-smithfield-va | 200 | OK |   | AC Repair in Smithfield, VA \| Nansemond Gas &amp; Oil | AC Repair in Smithfield, VA | Indexable |   | text/html | 275 | 2 | 35 | 1 | 238 | 14 | 2018-01-02 |
| https://www.nansemondgas.com/ac-repair-suffolk-va | 200 | OK |   | AC Repair in Suffolk, VA \| Nansemond Gas &amp; Oil | AC Repair in Suffolk, VA | Indexable |   | text/html | 1150 | 2 | 13 | 2 | 200 | 10 | 2019-09-22 |
| https://www.nansemondgas.com/ac-repair-virginia-beach-va | 200 | OK |   | AC Repair in Virginia Beach, VA \| Nansemond Gas &amp; Oil | AC Repair in Virginia Beach, VA | Indexable |   | text/html | 764 | 4 | 31 | 2 | 215 | 9 | 2025-06-19 |
| https://www.nansemondgas.com/ac.html | 301 | Moved Permanently | https://www.nansemondgas.com/air-conditioning |   |   | Non-Indexable | Redirected | text/html | 0 | 3 | 2 | 0 | 0 | 0 |   |
| https://www.nansemondgas.com/air-conditioning | 200 | OK |   | Air Conditioning Repair &amp; Replacement \| Nansemond Gas &amp; Oil | Air Conditioning Repair &amp; Replacement | Indexable |   | text/html | 326 | 2 | 23 | 9 | 169 | 6 | 2024-03-05 |
| https://www.nansemondgas.com/appliances | 200 | OK |   | Gas Ranges, Dryers &amp; Hookups \| Nansemond Gas &amp; Oil | Appliance Hookups | Indexable |   | text/html | 1166 | 3 | 31 | 8 | 306 | 27 | 2019-12-21 |
| https://www.nansemondgas.com/areas | 200 | OK |   | Where We Deliver \| Nansemond Gas &amp; Oil | Our Service Area | Indexable |   | text/html | 1234 | 3 | 39 | 6 | 145 | 16 | 2017-11-12 |
| https://www.nansemondgas.com/auto-fill | 200 | OK |   | Keep-Full Automatic Delivery \| Nansemond Gas &amp; Oil | Keep-Full Delivery | Indexable |   | text/html | 861 | 3 | 43 | 4 | 242 | 35 | 2022-11-06 |
| https://www.nansemondgas.com/autopay | 200 | OK |   | Set Up AutoPay \| Nansemond Gas &amp; Oil | Set Up AutoPay | Indexable |   | text/html | 430 | 3 | 56 | 2 | 1060 | 0 | 2025-07-15 |
| https://www.nansemondgas.com/billpay.html | 301 | Moved Permanently | https://www.nansemondgas.com/pay-my-bill |   |   | Non-Indexable | Redirected | text/html | 0 | 1 | 1 | 1 | 0 | 0 |   |
| https://www.nansemondgas.com/blog | 200 | OK |   | The Pilot Light Blog \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 1158 | 4 | 38 | 6 | 57 | 6 | 2017-03-10 |
| https://www.nansemondgas.com/blog/2017/flood-anchors | 301 | Moved Permanently | https://www.nansemondgas.com/blog/flood-zone-tanks |   |   | Non-Indexable | Redirected | text/html | 0 | 1 | 1 | 2 | 0 | 0 |   |
| https://www.nansemondgas.com/blog/75-years | 200 | OK |   | Looking Back on 70-Plus Years \| Nansemond Gas &amp; Oil | Looking Back on 70-Plus Years | Indexable |   | text/html | 343 | 3 | 11 | 5 | 43 | 0 | 2018-05-02 |
| https://www.nansemondgas.com/blog/80-percent | 200 | OK |   | The 80% Rule: Why We Never Fill It All the Way \| Nansemond Gas &amp; Oil | The 80% Rule: Why We Never Fill It All the Way | Indexable |   | text/html | 262 | 1 | 9 | 9 | 282 | 8 | 2017-11-11 |
| https://www.nansemondgas.com/blog/ac-tune-up-checklist | 200 | OK |   | Spring AC Tune-Up Checklist \| Nansemond Gas &amp; Oil | Spring AC Tune-Up Checklist | Indexable |   | text/html | 382 | 4 | 6 | 3 | 1310 | 11 | 2024-01-06 |
| https://www.nansemondgas.com/blog/bioheat | 200 | OK |   | What's Bioheat? \| Nansemond Gas &amp; Oil | What's Bioheat? | Indexable |   | text/html | 563 | 3 | 57 | 4 | 102 | 2 | 2023-11-30 |
| https://www.nansemondgas.com/blog/burner-keeps-tripping | 200 | OK |   | Burner Keeps Tripping? Read This Before You Hit the Red Button Again \| Nansemond Gas &amp; Oil | Burner Keeps Tripping? Read This Before You Hit the Red Button Again | Indexable |   | text/html | 708 | 3 | 60 | 3 | 294 | 5 | 2021-10-29 |
| https://www.nansemondgas.com/blog/cut-your-heating-bill | 200 | OK |   | Seven Ways to Cut Your Heating Bill \| Nansemond Gas &amp; Oil | Seven Ways to Cut Your Heating Bill | Indexable |   | text/html | 838 | 2 | 1 | 9 | 325 | 8 | 2023-08-03 |
| https://www.nansemondgas.com/blog/diesel-gelling | 200 | OK |   | Diesel Gelling in a Cold Snap \| Nansemond Gas &amp; Oil | Diesel Gelling in a Cold Snap | Indexable |   | text/html | 1362 | 3 | 2 | 2 | 470 | 10 | 2020-03-22 |
| https://www.nansemondgas.com/blog/driver-of-the-year | 200 | OK |   | Driver of the Year \| Nansemond Gas &amp; Oil | Driver of the Year | Indexable |   | text/html | 1059 | 1 | 31 | 1 | 47 | 0 | 2018-12-26 |
| https://www.nansemondgas.com/blog/dryer-showdown | 200 | OK |   | Dryer Showdown: Gas or Electric \| Nansemond Gas &amp; Oil | Dryer Showdown: Gas or Electric | Indexable |   | text/html | 448 | 2 | 12 | 4 | 430 | 11 | 2023-04-16 |
| https://www.nansemondgas.com/blog/electric-to-propane | 200 | OK |   | What It Costs to Switch From Electric to Propane \| Nansemond Gas &amp; Oil | What It Costs to Switch From Electric to Propane | Indexable |   | text/html | 1235 | 4 | 45 | 9 | 2240 | 39 | 2025-06-10 |
| https://www.nansemondgas.com/blog/fire-pit-btus | 200 | OK |   | How Many BTUs for a Fire Pit? \| Nansemond Gas &amp; Oil | How Many BTUs for a Fire Pit? | Indexable |   | text/html | 926 | 1 | 47 | 4 | 980 | 7 | 2018-10-10 |
| https://www.nansemondgas.com/blog/flood-zone-tanks | 200 | OK |   | Anchoring a Propane Tank in a Flood Zone \| Nansemond Gas &amp; Oil | Anchoring a Propane Tank in a Flood Zone | Indexable |   | text/html | 402 | 4 | 16 | 52 | 1960 | 27 | 2020-01-14 |
| https://www.nansemondgas.com/blog/food-bank-drive | 200 | OK |   | Our Holiday Food Bank Drive \| Nansemond Gas &amp; Oil | Our Holiday Food Bank Drive | Indexable |   | text/html | 750 | 4 | 57 | 1 | 52 | 0 | 2018-03-29 |
| https://www.nansemondgas.com/blog/food-truck-propane | 200 | OK |   | Food Trucks &amp; Pop-Ups: Propane Requirements \| Nansemond Gas &amp; Oil | Food Trucks &amp; Pop-Ups: Propane Requirements | Indexable |   | text/html | 927 | 4 | 53 | 8 | 1150 | 24 | 2020-12-14 |
| https://www.nansemondgas.com/blog/fuel-stabilizer-inboards | 200 | OK |   | Ethanol, Stabilizer and Your Inboard \| Nansemond Gas &amp; Oil | Ethanol, Stabilizer and Your Inboard | Indexable |   | text/html | 267 | 1 | 29 | 19 | 2050 | 12 | 2024-08-11 |
| https://www.nansemondgas.com/blog/furnace-or-heat-pump | 200 | OK |   | Propane Furnace or Heat Pump? Or Both? \| Nansemond Gas &amp; Oil | Propane Furnace or Heat Pump? Or Both? | Indexable |   | text/html | 1038 | 3 | 14 | 2 | 1050 | 9 | 2020-05-04 |
| https://www.nansemondgas.com/blog/gas-line-outdoor-kitchen | 200 | OK |   | Planning the Gas Line for an Outdoor Kitchen \| Nansemond Gas &amp; Oil | Planning the Gas Line for an Outdoor Kitchen | Indexable |   | text/html | 1135 | 4 | 31 | 3 | 259 | 7 | 2020-05-24 |
| https://www.nansemondgas.com/blog/generator-fuel-use | 200 | OK |   | How Much Propane Will My Generator Burn? (Calculator) \| Nansemond Gas &amp; Oil | How Much Propane Will My Generator Burn? (Calculator) | Indexable |   | text/html | 1261 | 3 | 41 | 41 | 6310 | 58 | 2017-06-15 |
| https://www.nansemondgas.com/blog/generator-oil-change | 200 | OK |   | How Often Does a Standby Generator Need Service? \| Nansemond Gas &amp; Oil | How Often Does a Standby Generator Need Service? | Indexable |   | text/html | 914 | 3 | 9 | 3 | 357 | 7 | 2020-01-06 |
| https://www.nansemondgas.com/blog/gunk-in-the-tank | 200 | OK |   | Gunk in the Oil Tank \| Nansemond Gas &amp; Oil | Gunk in the Oil Tank | Indexable |   | text/html | 889 | 4 | 46 | 1 | 392 | 10 | 2024-06-09 |
| https://www.nansemondgas.com/blog/heating-the-shop | 200 | OK |   | Heating the Garage or Shop \| Nansemond Gas &amp; Oil | Heating the Garage or Shop | Indexable |   | text/html | 943 | 1 | 25 | 5 | 173 | 4 | 2017-10-06 |
| https://www.nansemondgas.com/blog/help-paying-fuel | 200 | OK |   | Help Paying for Fuel This Winter \| Nansemond Gas &amp; Oil | Help Paying for Fuel This Winter | Indexable |   | text/html | 868 | 2 | 2 | 3 | 558 | 12 | 2020-09-10 |
| https://www.nansemondgas.com/blog/hide-the-tank | 200 | OK |   | Hide the Tank: Planting Ideas \| Nansemond Gas &amp; Oil | Hide the Tank: Planting Ideas | Indexable |   | text/html | 674 | 4 | 35 | 1 | 165 | 3 | 2025-05-21 |
| https://www.nansemondgas.com/blog/hot-water-gas-electric | 200 | OK |   | Hot Water: Gas or Electric? \| Nansemond Gas &amp; Oil | Hot Water: Gas or Electric? | Indexable |   | text/html | 1272 | 1 | 17 | 2 | 277 | 8 | 2024-02-07 |
| https://www.nansemondgas.com/blog/house-with-leased-tank | 200 | OK |   | Buying a House With a Leased Propane Tank \| Nansemond Gas &amp; Oil | Buying a House With a Leased Propane Tank | Indexable |   | text/html | 478 | 4 | 33 | 15 | 2890 | 36 | 2017-03-08 |
| https://www.nansemondgas.com/blog/how-cold-is-too-cold | 200 | OK |   | How Cold Is Too Cold for a Propane Tank? \| Nansemond Gas &amp; Oil | How Cold Is Too Cold for a Propane Tank? | Indexable |   | text/html | 1253 | 4 | 17 | 0 | 184 | 3 | 2025-03-14 |
| https://www.nansemondgas.com/blog/how-far-from-house | 200 | OK |   | How Far From the House? Tank Setback Distances \| Nansemond Gas &amp; Oil | How Far From the House? Tank Setback Distances | Indexable |   | text/html | 706 | 4 | 47 | 36 | 4480 | 22 | 2018-02-03 |
| https://www.nansemondgas.com/blog/how-long-will-it-last | 200 | OK |   | How Long Will 120, 250 or 500 Gallons Last? \| Nansemond Gas &amp; Oil | How Long Will 120, 250 or 500 Gallons Last? | Indexable |   | text/html | 1123 | 3 | 43 | 18 | 5120 | 44 | 2019-09-17 |
| https://www.nansemondgas.com/blog/hurricane-prep | 200 | OK |   | Hurricane Prep for Propane Customers \| Nansemond Gas &amp; Oil | Hurricane Prep for Propane Customers | Indexable |   | text/html | 544 | 3 | 60 | 63 | 3350 | 19 | 2023-04-20 |
| https://www.nansemondgas.com/blog/is-propane-green | 200 | OK |   | Is Propane Green? \| Nansemond Gas &amp; Oil | Is Propane Green? | Indexable |   | text/html | 1299 | 3 | 39 | 3 | 397 | 9 | 2020-12-16 |
| https://www.nansemondgas.com/blog/k1-heater-tips | 200 | OK |   | K-1 Heater Tips \| Nansemond Gas &amp; Oil | K-1 Heater Tips | Indexable |   | text/html | 1245 | 3 | 24 | 2 | 449 | 13 | 2021-05-13 |
| https://www.nansemondgas.com/blog/little-league-2024 | 200 | OK |   | Opening Day With Suffolk Little League \| Nansemond Gas &amp; Oil | Opening Day With Suffolk Little League | Indexable |   | text/html | 1210 | 1 | 37 | 4 | 31 | 0 | 2021-11-16 |
| https://www.nansemondgas.com/blog/new-homeowner | 200 | OK |   | Just Moved In? Your First Year With Propane \| Nansemond Gas &amp; Oil | Just Moved In? Your First Year With Propane | Indexable |   | text/html | 1082 | 1 | 2 | 4 | 378 | 8 | 2022-08-02 |
| https://www.nansemondgas.com/blog/page/2 | 200 | OK |   | The Pilot Light Blog - Page 2 \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 773 | 2 | 7 | 0 | 7 | 0 | 2022-09-24 |
| https://www.nansemondgas.com/blog/page/3 | 200 | OK |   | The Pilot Light Blog - Page 3 \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 906 | 1 | 49 | 0 | 7 | 0 | 2022-08-28 |
| https://www.nansemondgas.com/blog/page/4 | 200 | OK |   | The Pilot Light Blog - Page 4 \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 579 | 1 | 60 | 0 | 10 | 0 | 2021-04-07 |
| https://www.nansemondgas.com/blog/page/5 | 200 | OK |   | The Pilot Light Blog - Page 5 \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 705 | 1 | 45 | 0 | 16 | 0 | 2019-03-21 |
| https://www.nansemondgas.com/blog/page/6 | 200 | OK |   | The Pilot Light Blog - Page 6 \| Nansemond Gas &amp; Oil | The Pilot Light | Indexable |   | text/html | 1176 | 1 | 3 | 0 | 5 | 0 | 2018-11-26 |
| https://www.nansemondgas.com/blog/peanut-festival-weekend | 200 | OK |   | Peanut Festival Weekend: Parking, Parades &amp; Where to Eat \| Nansemond Gas &amp; Oil | Peanut Festival Weekend | Indexable |   | text/html | 1228 | 3 | 58 | 17 | 4210 | 2 | 2017-05-26 |
| https://www.nansemondgas.com/blog/pilot-out | 200 | OK |   | Pilot Out? Relighting It Safely \| Nansemond Gas &amp; Oil | Pilot Out? Relighting It Safely | Indexable |   | text/html | 1197 | 3 | 7 | 3 | 310 | 9 | 2019-12-19 |
| https://www.nansemondgas.com/blog/pool-heater-cost | 200 | OK |   | What a Propane Pool Heater Costs to Run \| Nansemond Gas &amp; Oil | What a Propane Pool Heater Costs to Run | Indexable |   | text/html | 1096 | 4 | 59 | 6 | 1720 | 33 | 2020-12-01 |
| https://www.nansemondgas.com/blog/portable-or-standby | 200 | OK |   | Portable or Standby? Picking a Generator \| Nansemond Gas &amp; Oil | Portable or Standby? Picking a Generator | Indexable |   | text/html | 846 | 1 | 7 | 5 | 114 | 3 | 2019-03-20 |
| https://www.nansemondgas.com/blog/poultry-house-heat | 200 | OK |   | Heating Poultry Houses in Accomack &amp; Northampton \| Nansemond Gas &amp; Oil | Heating Poultry Houses | Indexable |   | text/html | 834 | 4 | 28 | 13 | 1640 | 31 | 2019-09-06 |
| https://www.nansemondgas.com/blog/propane-tank-size-chart | 200 | OK |   | Propane Tank Sizes: Dimensions &amp; Capacity Chart \| Nansemond Gas &amp; Oil | Propane Tank Sizes: Dimensions &amp; Capacity Chart | Indexable |   | text/html | 492 | 2 | 46 | 74 | 9840 | 61 | 2023-12-16 |

… (151 more rows in the original file)

## rockfishoil\_crawl\_2026-01-12.csv

[Open the file](inputs/rockfishoil_crawl_2026-01-12.csv) · CSV table, 20 KB

| Address | Status Code | Status | Redirect URL | Title 1 | H1-1 | Indexability | Indexability Status | Content Type | Word Count | Crawl Depth | Inlinks | Referring Domains | Organic Clicks 2025 | Organic Leads 2025 | Last Modified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| http://www.rockfishoil.com/index.php | 200 | OK |   | Rockfish Valley Oil Co. - Nellysford, Virginia | Heating Oil, Propane &amp; Honest Service | Indexable |   | text/html | 819 | 0 | 11 | 71 | 16240 | 318 | 2019-10-23 |
| http://www.rockfishoil.com/budget.htm | 301 | Moved Permanently | http://www.rockfishoil.com/page.php?id=8 |   |   | Non-Indexable | Redirected | text/html | 0 | 1 | 4 | 1 | 0 | 0 |   |
| http://www.rockfishoil.com/cville.htm | 301 | Moved Permanently | http://www.rockfishoil.com/page.php?id=47 |   |   | Non-Indexable | Redirected | text/html | 0 | 4 | 0 | 1 | 0 | 0 |   |
| http://www.rockfishoil.com/docs/lp\_safety.pdf | 200 | OK |   | LP Gas Safety |   | Indexable |   | application/pdf |   | 2 | 15 | 19 | 55 | 0 | 2019-11-29 |
| http://www.rockfishoil.com/docs/msds\_fueloil.pdf | 200 | OK |   | MSDS Fuel Oil |   | Indexable |   | application/pdf |   | 3 | 30 | 4 | 117 | 0 | 2025-11-25 |
| http://www.rockfishoil.com/docs/prebuy\_terms\_2025.pdf | 200 | OK |   | 2025 Pre-Buy Terms |   | Indexable |   | application/pdf |   | 4 | 14 | 5 | 116 | 0 | 2019-07-14 |
| http://www.rockfishoil.com/firewood.htm | 301 | Moved Permanently | http://www.rockfishoil.com/page.php?id=28 |   |   | Non-Indexable | Redirected | text/html | 0 | 3 | 2 | 0 | 0 | 0 |   |
| http://www.rockfishoil.com/home.htm | 301 | Moved Permanently | http://www.rockfishoil.com/index.php |   |   | Non-Indexable | Redirected | text/html | 0 | 1 | 1 | 1 | 0 | 0 |   |
| http://www.rockfishoil.com/news/2012/oil-tank-cleanup-money | 301 | Moved Permanently | http://www.rockfishoil.com/news/2020/buried-tank-fund |   |   | Non-Indexable | Redirected | text/html | 0 | 2 | 3 | 0 | 0 | 0 |   |
| http://www.rockfishoil.com/news/2016/furnace-boiler | 200 | OK |   | Is It a Furnace or a Boiler? - Rockfish Valley Oil Co. | Is It a Furnace or a Boiler? | Indexable |   | text/html | 1184 | 3 | 24 | 3 | 718 | 11 | 2017-09-30 |
| http://www.rockfishoil.com/news/2016/k1-heaters | 200 | OK |   | Kerosene Heaters: A Few Rules - Rockfish Valley Oil Co. | Kerosene Heaters: A Few Rules | Indexable |   | text/html | 874 | 4 | 58 | 2 | 483 | 5 | 2020-05-04 |
| http://www.rockfishoil.com/news/2017/additives | 200 | OK |   | Oil Additives: Do You Need Them? - Rockfish Valley Oil Co. | Oil Additives: Do You Need Them? | Indexable |   | text/html | 500 | 2 | 44 | 2 | 651 | 10 | 2020-11-13 |
| http://www.rockfishoil.com/news/2017/k1-vs-no2 | 200 | OK |   | Kerosene vs. No. 2: Can I Mix Them? - Rockfish Valley Oil Co. | Kerosene vs. No. 2: Can I Mix Them? | Indexable |   | text/html | 1228 | 3 | 41 | 12 | 2350 | 21 | 2017-09-19 |
| http://www.rockfishoil.com/news/2017/summer-fill | 200 | OK |   | Fill It in August - Rockfish Valley Oil Co. | Fill It in August | Indexable |   | text/html | 1045 | 4 | 7 | 2 | 849 | 14 | 2023-10-30 |
| http://www.rockfishoil.com/news/2017/tank-bottoms | 200 | OK |   | Tank Bottoms: The Stuff at the Bottom - Rockfish Valley Oil Co. | Tank Bottoms: The Stuff at the Bottom | Indexable |   | text/html | 756 | 2 | 16 | 1 | 212 | 2 | 2021-03-27 |
| http://www.rockfishoil.com/news/2018/chimney | 200 | OK |   | Your Chimney and Your Oil Furnace - Rockfish Valley Oil Co. | Your Chimney and Your Oil Furnace | Indexable |   | text/html | 1393 | 4 | 16 | 4 | 914 | 10 | 2018-01-06 |
| http://www.rockfishoil.com/news/2018/ran-out-of-oil | 200 | OK |   | Ran Out of Oil? How to Bleed the Line and Restart - Rockfish Valley Oil Co. | Ran Out of Oil? How to Bleed the Line and Restart | Indexable |   | text/html | 1356 | 3 | 32 | 33 | 4870 | 49 | 2024-10-18 |
| http://www.rockfishoil.com/news/2018/save-on-heat | 200 | OK |   | Saving on Heat in an Old House - Rockfish Valley Oil Co. | Saving on Heat in an Old House | Indexable |   | text/html | 1421 | 1 | 60 | 1 | 284 | 4 | 2020-10-01 |
| http://www.rockfishoil.com/news/2018/season-your-firewood | 200 | OK |   | How Long to Season Firewood - Rockfish Valley Oil Co. | How Long to Season Firewood | Indexable |   | text/html | 679 | 3 | 7 | 6 | 2240 | 8 | 2018-09-07 |
| http://www.rockfishoil.com/news/2018/what-we-do-at-a-tune-up | 200 | OK |   | What We Do at a Tune-Up - Rockfish Valley Oil Co. | What We Do at a Tune-Up | Indexable |   | text/html | 1345 | 1 | 33 | 5 | 876 | 11 | 2025-11-11 |
| http://www.rockfishoil.com/news/2019/auto-or-call | 200 | OK |   | Automatic Delivery, or Call When You're Low? - Rockfish Valley Oil Co. | Automatic Delivery, or Call When You're Low? | Indexable |   | text/html | 1433 | 4 | 7 | 3 | 723 | 8 | 2024-09-02 |
| http://www.rockfishoil.com/news/2019/fall-color | 200 | OK |   | When Do the Leaves Peak on the Parkway? - Rockfish Valley Oil Co. | When Do the Leaves Peak on the Parkway? | Indexable |   | text/html | 563 | 4 | 23 | 38 | 6800 | 1 | 2025-04-12 |
| http://www.rockfishoil.com/news/2019/float-gauge | 200 | OK |   | Reading the Float Gauge on an Oil Tank - Rockfish Valley Oil Co. | Reading the Float Gauge on an Oil Tank | Indexable |   | text/html | 1245 | 3 | 15 | 21 | 3140 | 37 | 2023-07-02 |
| http://www.rockfishoil.com/news/2019/propane-gauge | 200 | OK |   | What Your Propane Gauge Is Telling You - Rockfish Valley Oil Co. | What Your Propane Gauge Is Telling You | Indexable |   | text/html | 626 | 4 | 54 | 1 | 432 | 6 | 2017-12-25 |
| http://www.rockfishoil.com/news/2019/when-to-replace-a-tank | 200 | OK |   | Signs Your Oil Tank Is Done - Rockfish Valley Oil Co. | Signs Your Oil Tank Is Done | Indexable |   | text/html | 721 | 4 | 2 | 9 | 818 | 14 | 2024-07-11 |
| http://www.rockfishoil.com/news/2020/buried-tank-fund | 200 | OK |   | Buried Oil Tanks and the State Cleanup Fund - Rockfish Valley Oil Co. | Buried Oil Tanks and the State Cleanup Fund | Indexable |   | text/html | 1306 | 1 | 23 | 44 | 2980 | 34 | 2018-11-07 |
| http://www.rockfishoil.com/news/2020/co | 200 | OK |   | Carbon Monoxide: What to Watch For - Rockfish Valley Oil Co. | Carbon Monoxide: What to Watch For | Indexable |   | text/html | 859 | 1 | 58 | 4 | 1104 | 15 | 2017-10-13 |
| http://www.rockfishoil.com/news/2020/pellets-or-oil | 200 | OK |   | Pellets or Oil: A Cost Comparison - Rockfish Valley Oil Co. | Pellets or Oil: A Cost Comparison | Indexable |   | text/html | 1333 | 4 | 49 | 9 | 1880 | 14 | 2019-05-13 |
| http://www.rockfishoil.com/news/2020/red-button | 200 | OK |   | The Red Button on Your Burner - Rockfish Valley Oil Co. | The Red Button on Your Burner | Indexable |   | text/html | 475 | 1 | 46 | 2 | 527 | 9 | 2023-02-10 |
| http://www.rockfishoil.com/news/2021/bioheat | 200 | OK |   | Bioheat Comes to the Valley - Rockfish Valley Oil Co. | Bioheat Comes to the Valley | Indexable |   | text/html | 871 | 1 | 29 | 2 | 433 | 7 | 2019-10-25 |
| http://www.rockfishoil.com/news/2021/farm-diesel | 200 | OK |   | Who Can Burn Dyed Diesel? - Rockfish Valley Oil Co. | Who Can Burn Dyed Diesel? | Indexable |   | text/html | 309 | 4 | 13 | 3 | 773 | 9 | 2018-07-30 |
| http://www.rockfishoil.com/news/2021/gallons-per-day | 200 | OK |   | How Many Gallons of Oil Do I Burn a Day? - Rockfish Valley Oil Co. | How Many Gallons of Oil Do I Burn a Day? | Indexable |   | text/html | 596 | 1 | 53 | 10 | 2640 | 28 | 2024-05-22 |
| http://www.rockfishoil.com/news/2021/power-out | 200 | OK |   | Power's Out: Running the Furnace Off a Generator - Rockfish Valley Oil Co. | Power's Out: Running the Furnace Off a Generator | Indexable |   | text/html | 315 | 4 | 3 | 2 | 347 | 4 | 2019-07-26 |
| http://www.rockfishoil.com/news/2022/151-breweries | 200 | OK |   | A Local's Guide to the 151 Breweries - Rockfish Valley Oil Co. | A Local's Guide to the 151 Breweries | Indexable |   | text/html | 1341 | 2 | 13 | 19 | 5400 | 2 | 2023-02-22 |
| http://www.rockfishoil.com/news/2022/cap-or-fixed | 200 | OK |   | Cap or Fixed? Picking a Pre-Buy Plan - Rockfish Valley Oil Co. | Cap or Fixed? Picking a Pre-Buy Plan | Indexable |   | text/html | 1085 | 3 | 10 | 5 | 1051 | 17 | 2023-09-14 |
| http://www.rockfishoil.com/news/2022/close-up-the-cabin | 200 | OK |   | Closing Up the Cabin for Winter - Rockfish Valley Oil Co. | Closing Up the Cabin for Winter | Indexable |   | text/html | 1249 | 2 | 32 | 7 | 1210 | 23 | 2018-03-28 |
| http://www.rockfishoil.com/news/2022/fuel-assistance | 200 | OK |   | Fuel Assistance: How to Apply - Rockfish Valley Oil Co. | Fuel Assistance: How to Apply | Indexable |   | text/html | 880 | 1 | 25 | 2 | 687 | 10 | 2021-02-01 |
| http://www.rockfishoil.com/news/2023/ductless-farmhouse | 200 | OK |   | Ductless in a 1900 Farmhouse - Rockfish Valley Oil Co. | Ductless in a 1900 Farmhouse | Indexable |   | text/html | 1101 | 1 | 3 | 5 | 499 | 8 | 2022-09-22 |
| http://www.rockfishoil.com/news/2023/parade | 200 | OK |   | Nelson County Christmas Parade - Rockfish Valley Oil Co. | Nelson County Christmas Parade | Indexable |   | text/html | 626 | 3 | 27 | 2 | 142 | 0 | 2019-04-30 |
| http://www.rockfishoil.com/news/2023/whole-house-or-portable | 200 | OK |   | Whole-House Generator or a Portable? - Rockfish Valley Oil Co. | Whole-House Generator or a Portable? | Indexable |   | text/html | 1102 | 3 | 11 | 2 | 343 | 4 | 2018-01-21 |
| http://www.rockfishoil.com/news/2024/fire-dept | 200 | OK |   | Supporting the Volunteer Fire Department - Rockfish Valley Oil Co. | Supporting the Volunteer Fire Department | Indexable |   | text/html | 682 | 1 | 57 | 1 | 27 | 0 | 2023-05-04 |
| http://www.rockfishoil.com/news/2025/new-truck | 200 | OK |   | Our New Delivery Truck - Rockfish Valley Oil Co. | Our New Delivery Truck | Indexable |   | text/html | 1147 | 4 | 46 | 1 | 47 | 0 | 2021-01-10 |
| http://www.rockfishoil.com/oil-tank-fund-help.htm | 404 | Not Found |   | Not Found | Not Found | Non-Indexable | Client Error | text/html | 0 | 2 | 3 | 16 | 0 | 0 |   |
| http://www.rockfishoil.com/oil.htm | 301 | Moved Permanently | http://www.rockfishoil.com/page.php?id=3 |   |   | Non-Indexable | Redirected | text/html | 0 | 3 | 4 | 2 | 0 | 0 |   |
| http://www.rockfishoil.com/page.php?id=10 | 200 | OK |   | Tank Replacement &amp; Removal - Rockfish Valley Oil Co. | Tank Replacement &amp; Removal | Indexable |   | text/html | 868 | 4 | 59 | 5 | 382 | 29 | 2024-10-09 |
| http://www.rockfishoil.com/page.php?id=11 | 200 | OK |   | Furnaces &amp; Boilers - Rockfish Valley Oil Co. | Furnaces &amp; Boilers | Indexable |   | text/html | 496 | 4 | 30 | 4 | 414 | 30 | 2019-08-25 |
| http://www.rockfishoil.com/page.php?id=12 | 200 | OK |   | Central Air - Rockfish Valley Oil Co. | Central Air | Indexable |   | text/html | 1192 | 4 | 45 | 9 | 565 | 26 | 2020-11-16 |
| http://www.rockfishoil.com/page.php?id=13 | 200 | OK |   | Ductless &amp; Heat Pumps - Rockfish Valley Oil Co. | Ductless &amp; Heat Pumps | Indexable |   | text/html | 1231 | 4 | 1 | 5 | 244 | 15 | 2022-05-24 |
| http://www.rockfishoil.com/page.php?id=14 | 200 | OK |   | Comfort Maintenance Agreement - Rockfish Valley Oil Co. | Comfort Maintenance Agreement | Indexable |   | text/html | 1427 | 4 | 19 | 6 | 307 | 21 | 2020-11-26 |
| http://www.rockfishoil.com/page.php?id=15 | 200 | OK |   | Generators - Rockfish Valley Oil Co. | Generators | Indexable |   | text/html | 1114 | 4 | 13 | 6 | 328 | 20 | 2022-08-29 |
| http://www.rockfishoil.com/page.php?id=16 | 200 | OK |   | Gas Logs &amp; Stoves - Rockfish Valley Oil Co. | Gas Logs &amp; Stoves | Indexable |   | text/html | 915 | 4 | 59 | 4 | 253 | 20 | 2024-04-07 |
| http://www.rockfishoil.com/page.php?id=17 | 200 | OK |   | Automatic Delivery - Rockfish Valley Oil Co. | Automatic Delivery | Indexable |   | text/html | 1283 | 2 | 24 | 1 | 665 | 32 | 2018-12-20 |
| http://www.rockfishoil.com/page.php?id=18 | 200 | OK |   | Order Fuel - Rockfish Valley Oil Co. | Order Fuel | Indexable |   | text/html | 940 | 4 | 52 | 12 | 581 | 40 | 2020-12-26 |
| http://www.rockfishoil.com/page.php?id=19 | 200 | OK |   | Pay Online - Rockfish Valley Oil Co. | Pay Online | Indexable |   | text/html | 1241 | 4 | 46 | 2 | 1596 | 0 | 2023-11-15 |
| http://www.rockfishoil.com/page.php?id=20 | 200 | OK |   | New Accounts - Rockfish Valley Oil Co. | New Accounts | Indexable |   | text/html | 394 | 4 | 43 | 8 | 949 | 76 | 2024-07-12 |
| http://www.rockfishoil.com/page.php?id=21 | 200 | OK |   | Who We Are - Rockfish Valley Oil Co. | Who We Are | Indexable |   | text/html | 664 | 1 | 25 | 2 | 284 | 16 | 2020-05-11 |
| http://www.rockfishoil.com/page.php?id=22 | 200 | OK |   | Our History on Route 151 - Rockfish Valley Oil Co. | Our History on Route 151 | Indexable |   | text/html | 1322 | 4 | 14 | 7 | 79 | 5 | 2018-03-20 |
| http://www.rockfishoil.com/page.php?id=23 | 200 | OK |   | Employment - Rockfish Valley Oil Co. | Employment | Indexable |   | text/html | 797 | 3 | 5 | 6 | 71 | 5 | 2018-06-18 |
| http://www.rockfishoil.com/page.php?id=24 | 200 | OK |   | Contact &amp; Directions - Rockfish Valley Oil Co. | Contact &amp; Directions | Indexable |   | text/html | 1152 | 4 | 50 | 4 | 264 | 18 | 2022-02-02 |

… (54 more rows in the original file)

## search\_performance\_2025.xlsx

[Open the file](inputs/search_performance_2025.xlsx) · Excel workbook, 8 KB

**Sheet: Organic by month**

| Organic search, calendar 2025 |   |   |   |   |
|---|---|---|---|---|
| Leads and margin leave out marine, Eastern Shore, HVAC (Nansemond) and firewood/pellets (Rockfish). Clicks are the whole site. Plan on 2026 looking like 2025. |   |   |   |   |
| Month | Site | Organic clicks | Leads (forms + calls) | First-year gross margin from those leads (\$) |
| Jan 2025 | nansemondgas.com | 14217 | 347 | 151200 |
| Feb 2025 | nansemondgas.com | 13258 | 309 | 133900 |
| Mar 2025 | nansemondgas.com | 11289 | 231 | 97400 |
| Apr 2025 | nansemondgas.com | 8285 | 112 | 45800 |
| May 2025 | nansemondgas.com | 9017 | 141 | 58300 |
| Jun 2025 | nansemondgas.com | 9497 | 160 | 66900 |
| Jul 2025 | nansemondgas.com | 9143 | 146 | 60700 |
| Aug 2025 | nansemondgas.com | 8942 | 138 | 57200 |
| Sep 2025 | nansemondgas.com | 9800 | 172 | 71800 |
| Oct 2025 | nansemondgas.com | 11112 | 224 | 94600 |
| Nov 2025 | nansemondgas.com | 12627 | 284 | 121300 |
| Dec 2025 | nansemondgas.com | 13813 | 331 | 143100 |
| Jan 2025 | rockfishoil.com | 9243 | 252 | 117600 |
| Feb 2025 | rockfishoil.com | 8885 | 236 | 108300 |
| Mar 2025 | rockfishoil.com | 7788 | 187 | 83900 |
| Apr 2025 | rockfishoil.com | 6311 | 121 | 52700 |
| May 2025 | rockfishoil.com | 6714 | 139 | 62400 |
| Jun 2025 | rockfishoil.com | 7475 | 173 | 78800 |
| Jul 2025 | rockfishoil.com | 4991 | 62 | 27100 |
| Aug 2025 | rockfishoil.com | 4835 | 55 | 23900 |
| Sep 2025 | rockfishoil.com | 5551 | 87 | 38400 |
| Oct 2025 | rockfishoil.com | 7363 | 168 | 76200 |
| Nov 2025 | rockfishoil.com | 8348 | 212 | 97500 |
| Dec 2025 | rockfishoil.com | 8996 | 241 | 111900 |

**Sheet: Paid non-brand by month**

| Google Ads, non-brand search campaigns, calendar 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Campaigns on the three company names sit on their own \$900/month line and are not in here. Both accounts have had room to spend more all year (search lost to budget 30-45%). |   |   |   |   |   |
| Month | Site | Spend (\$) | Clicks | Leads | Cost per lead (\$) |
| Jan 2025 | nansemondgas.com | 12296 | 2645 | 58 | 212 |
| Feb 2025 | nansemondgas.com | 10455 | 2384 | 51 | 205 |
| Mar 2025 | nansemondgas.com | 7520 | 1591 | 40 | 188 |
| Apr 2025 | nansemondgas.com | 2538 | 552 | 18 | 141 |
| May 2025 | nansemondgas.com | 3192 | 725 | 21 | 152 |
| Jun 2025 | nansemondgas.com | 3792 | 862 | 24 | 158 |
| Jul 2025 | nansemondgas.com | 3300 | 689 | 22 | 150 |
| Aug 2025 | nansemondgas.com | 3087 | 675 | 21 | 147 |
| Sep 2025 | nansemondgas.com | 4134 | 851 | 26 | 159 |
| Oct 2025 | nansemondgas.com | 6336 | 1409 | 36 | 176 |
| Nov 2025 | nansemondgas.com | 9118 | 1963 | 47 | 194 |
| Dec 2025 | nansemondgas.com | 11385 | 2476 | 55 | 207 |
| Jan 2025 | rockfishoil.com | 7293 | 1742 | 39 | 187 |
| Feb 2025 | rockfishoil.com | 6697 | 1610 | 37 | 181 |
| Mar 2025 | rockfishoil.com | 4928 | 1132 | 28 | 176 |
| Apr 2025 | rockfishoil.com | 2384 | 538 | 16 | 149 |
| May 2025 | rockfishoil.com | 4104 | 982 | 24 | 171 |
| Jun 2025 | rockfishoil.com | 5704 | 1361 | 31 | 184 |
| Jul 2025 | rockfishoil.com | 1062 | 242 | 9 | 118 |
| Aug 2025 | rockfishoil.com | 896 | 210 | 8 | 112 |
| Sep 2025 | rockfishoil.com | 1638 | 384 | 13 | 126 |
| Oct 2025 | rockfishoil.com | 4266 | 1068 | 27 | 158 |
| Nov 2025 | rockfishoil.com | 5916 | 1430 | 34 | 174 |
| Dec 2025 | rockfishoil.com | 6954 | 1603 | 38 | 183 |

## service\_by\_locality\_2026\_rev6.xlsx

[Open the file](inputs/service_by_locality_2026_rev6.xlsx) · Excel workbook, 8 KB

**Sheet: By locality**

| 2026 service by locality, effective 4/1/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| W. Ortiz, Operations. Rev 6, 1/9/2026 |   |   |   |   |   |   |   |   |   |
| Locality | Branch | Propane - home | Propane - commercial/farm | Heating oil | Kerosene | Diesel | Generators | HVAC (furnace, AC, heat pump) | Note |
| City of Richmond | Richmond | Yes | Yes | Yes | No | Yes | Yes | Yes |   |
| Henrico County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Chesterfield County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Hanover County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Goochland County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Powhatan County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| New Kent County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Charles City County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| King William County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Louisa County | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Petersburg / Tri-Cities | Petersburg | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Amelia &amp; Cumberland Counties | Richmond | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Williamsburg / James City County | Williamsburg | Yes | Yes | Yes | No | Yes | Yes | No | Single office after 3/27 |
| Suffolk | Suffolk | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Isle of Wight County | Suffolk | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Franklin &amp; Southampton County | Suffolk | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Surry &amp; Sussex Counties | Suffolk | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Chesapeake | Chesapeake | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Norfolk | Chesapeake | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Portsmouth | Chesapeake | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Virginia Beach | Virginia Beach | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Hampton | Suffolk | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Newport News | Suffolk | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Poquoson | Gloucester | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| York County | Gloucester | Yes | Yes | No | No | Yes | Yes | No | Oil accounts released 4/1/26; propane only from then |
| Gloucester County | Gloucester | Yes | Yes | Yes | No | Yes | Yes | No |   |
| Mathews County | Gloucester | Yes | Yes | Yes | No | Yes | Yes | No |   |
| Accomack County | - | No | No | No | No | No | No | No | Not ours. Stayed with Nansemond Holdings |
| Northampton County | - | No | No | No | No | No | No | No | Not ours. Stayed with Nansemond Holdings |
| Nelson County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Charlottesville &amp; Albemarle County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Waynesboro / Staunton / Augusta County | Waynesboro | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Lexington / Rockbridge County | Lexington | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Amherst County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Fluvanna County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Greene &amp; Madison Counties | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Orange County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Buckingham County | Nellysford | Yes | Yes | Yes | Yes | Yes | Yes | No |   |
| Bath County (Hot Springs) | Waynesboro | No | No | No | No | No | No | No | Route ends 3/31/26, customers notified |
| Highland County (Monterey) | Waynesboro | No | No | No | No | No | No | No | Route ends 3/31/26, customers notified |

**Sheet: Line notes**

| Line | Note |
|---|---|
| HVAC - Hampton Roads | Nansemond's HVAC department closed 12/31/2025. Technicians did not come across. Remaining maintenance agreements were assigned to Warwick Mechanical. We are not starting HVAC there. |
| HVAC - Blue Ridge | Rockfish's four HVAC techs are on our payroll and stay in their territory. |
| Firewood and pellets | Rockfish sold the last of it in November. Discontinued. |
| Forklift cylinders | Richmond, Petersburg, Suffolk, Chesapeake docks |
| Cylinder refill | At every staffed counter except Virginia Beach |
| Autogas | Richmond only for now |
| Generators | Install crews in Richmond and Chesapeake. Blue Ridge installs go through Richmond, two-week lead time |

## steering\_committee\_notes\_2026-01-14.docx

[Open the file](inputs/steering_committee_notes_2026-01-14.docx) · Word document, 38 KB

#### Integration steering committee

Wednesday, January 14, 2026, 8:30 to 9:50, Deepwater Terminal conference room  
There: Sean Matthews, Wayne Ortiz, Raul Elliott, Leticia Wang, Dmitri Jordan, Fatima Castro, Randy Richardson (by phone from Suffolk), Nancy Alexander  
Notes: Fatima Castro. Corrections to me by Friday please.

##### 1. Where we are

- Nansemond closed October 1, Rockfish closed December 1. Headcount is now 312 across 14 working locations.

- Sean: customers keep telling him they don't know who we are anymore. He wants one company, one name, one website by Memorial Day, both of them, and would rather have it sooner. Asked each group to bring back what that takes.

- First combined board report is due April 30.

##### 2. Hampton Roads (Randy)

- January has been busy, the cold snap on the 6th put Suffolk two days behind on will-calls. Caught up by Monday.

- Randy's worry is the name. People in Suffolk have searched for Nansemond since before there was anything to search on. He would like to keep it going on the web as long as the law lets us. If the site does have to come down, his suggestion is to forward the whole domain to our home page and let people find their way, same as was done with the old fax line.

- Generator season: storm-prep promotion starts Monday, May 11 and runs through September. It was their best non-heating campaign last year.

- Marine and the Eastern Shore stayed with the sellers. We are still getting about ten calls a week for the dock. Switchboard has the number to give out.

- Trucks: 19 of 31 rewrapped. The rest by the end of May.

##### 3. Blue Ridge (Nancy)

- For anyone who missed it, the Rockfish purchase was everything: name, web address, phone numbers, the lot. No strings and no end date on the name.

- Summer price-protection enrollment runs May 11 to June 30, same as every year. Mailing drops the first week of May. Nancy says this is when they sign up most of the next winter, and a good share of new customers come in then too, most of whom found them on the web.

- After June 30 it goes dead quiet until the first cold night, usually the second half of September.

- Nancy stays on as a consultant through December 2026.

- Firewood yard is cleared out. Someone asked about the splitter. Wayne will take it.

##### 4. Billing conversion (Fatima)

- Two weekends of cutover and then each group goes live on our system on a Tuesday: Nansemond on June 9, Rockfish on July 7.

- Until their go-live, customers keep paying the way they do today. Nansemond people use the pay site they have now. Rockfish has no online payment, the Pay Online page just gives the mailing address and phone number.

- MyManakin logins are created by the conversion itself, the night before go-live. There is no way to give anyone one early.

- About 6,100 Nansemond customers pay online in a typical month. Anything that stops them paying comes straight to our phones, and we only have eleven people on phones.

- Tank monitors in Hampton Roads (about 2,900) get re-pointed remotely as part of the June 9 work.

- Nansemond staff mail moved to manakinfuel.com addresses in December. The old addresses forward until June 9.

##### 5. Signs and offices (Wayne)

- Sign schedule went to Leticia on Monday. The sign company books four to five weeks out and will swap dates between our own sites if we ask.

- Merrimac Trail lease is up. Williamsburg people move to Mooretown Road at the end of March.

- Franklin stays as a storage site only.

- Service by locality is final for April 1, see Rev 6. Oil accounts outside the Suffolk and Gloucester routes have been released to two local dealers.

##### 6. Web and marketing (Leticia, Dmitri)

- Leticia will bring back a search plan for both sites, with dates, for the January 28 meeting.

- Dmitri has the Hampton Roads and Blue Ridge area pages drafted. He will send Michelle the dates he can work with.

- Raul will confirm what is set aside.

##### 7. Other

- Uniform order: sizes to Wayne by January 30.

- Holiday party photos are on the shared drive.

- Next meeting: Wednesday, January 28, 8:30.

## web\_dates\_and\_redirect\_tool.eml

[Open the file](inputs/web_dates_and_redirect_tool.eml) · email, 3 KB

```
From: Dmitri Jordan <djordan@manakinfuel.com>
To: Michelle Wright <mwright@manakinfuel.com>
Cc: Leticia Wang <lwang@manakinfuel.com>
Date: Fri, 16 Jan 2026 14:41:08 -0500
Subject: Web dates and how the redirect tool works

Michelle,

Here is what I can work with.

Content releases. Two are set. Friday, March 20 carries the Hampton Roads area pages and the Nansemond welcome page. Friday, April 17 carries the Blue Ridge area pages and the Rockfish welcome page. Everything in the page inventory I sent is in one of those unless it says otherwise. The writers have room for extra pages in each: twelve in March, six in April. That is a real ceiling, I checked with them twice. They need titles by February 13 for March and March 13 for April.

Switch dates. I can move a domain on these Tuesdays: Feb 10, Feb 24, Mar 10, Mar 24, Apr 7, May 5, May 19, Jul 14, Jul 28, Aug 11, Aug 25, Sep 8. I'm away April 13 to 24. Nothing goes live June 1 through July 10 because of the billing conversions. One domain per date, please. It is just me and one contractor, and I want to be staring at one set of logs, not two.

I need ten full business days after a content release before I can switch the domain that depends on it. That is how long it takes to load the redirects and run every one of them.

The redirect tool. It takes a flat sheet with five columns:
    source_url, target_url, code, live_date, note
One line for every address in the two crawls, including the ones that already redirect and the ones that are dead. No patterns and no wildcards, it can't do them. It accepts 301, 302 and 410. For 410 leave the target blank. If a line has to change on a later date, add a second line with the same source and the later date, and the tool swaps them itself that morning, freeze or no freeze. Full addresses in both columns, please.

Rockfish hosting. Their contract with the old web shop ends March 31. After that they'll keep it up month to month at $385, billed on the 1st, no notice needed to stop. Nansemond's site is on our own server and costs nothing extra.

Goochland. You asked how the Goochland Oil move went. We switched goochlandoil.com on Tuesday, March 7, 2023, page to page, same tool. I pulled the weekly organic clicks, the old site and its new pages added together, and the same weeks from the year before. File is goochland_move_weekly_clicks.csv. Nothing else changed that spring that I know of. It is the only one of these we have ever done, so it's the best guide we've got.

I also dropped in a DNS and registrar printout for both domains in case it's useful.

Dmitri
```
