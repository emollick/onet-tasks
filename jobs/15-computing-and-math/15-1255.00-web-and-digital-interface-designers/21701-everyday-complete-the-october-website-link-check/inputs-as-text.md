# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## htaccess.txt

[Open the file](inputs/htaccess.txt) · text, 2 KB

```
# www.coyotepeaktech.com
# Upload to the web root as .htaccess
# Last change 2026-03-04 EW

Options -Indexes
ErrorDocument 404 /404.html
DirectoryIndex index.html

RewriteEngine On

# One address for the whole site: https and www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} !^www\.coyotepeaktech\.com$ [NC]
RewriteRule ^(.*)$ https://www.coyotepeaktech.com/$1 [R=301,L]

# ---------------------------------------------------------------
# Retired addresses. New site went live 2026-02-16.
# ---------------------------------------------------------------

# Main pages
RewriteRule ^linecard\.php$ /line-card.html [R=301,L]
RewriteRule ^about-us\.php$ /about/ [R=301,L]
RewriteRule ^team\.php$ /about/people.html [R=301,L]
RewriteRule ^contact-us\.php$ /contact.html [R=301,L]
RewriteRule ^samples\.php$ /request-samples.html [R=301,L]
RewriteRule ^links\.php$ /resources.html [R=301,L]
RewriteRule ^news\.php$ /news/ [R=301,L]
RewriteRule ^careers\.php$ /about/careers.html [R=301,L]

# Rep territory pages
RewriteRule ^reps/norcal\.php$ /territory/northern-california.html [R=301,L]

# From the 2019 site, kept from the old file
RewriteRule ^norcal\.html$ /reps/norcal.php [R=301,L]

# Product pages. The trailing ? drops the old query string.
RewriteCond %{QUERY_STRING} ^cat=rf$
RewriteRule ^products\.php$ /products/rf-microwave.html? [R=301,L]

RewriteCond %{QUERY_STRING} ^cat=interconnect$
RewriteRule ^products\.php$ /products/interconnect.html? [R=301,L]

# ---------------------------------------------------------------
# Caching and headers
# ---------------------------------------------------------------
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html "access plus 1 hour"
  ExpiresByType image/png "access plus 30 days"
  ExpiresByType application/pdf "access plus 1 day"
</IfModule>

<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
```

## inbound\_links\_2026-10-12.csv

[Open the file](inputs/inbound_links_2026-10-12.csv) · CSV table, 11 KB

| Linking Page | Linking Site | Link Text | Address They Link To | First Response | Redirect Hops | Landing Address | Landing Status | Rel | First Seen | Last Seen | Link State | Visits (90 days) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| https://www.quillonsemi.com/buy/representatives | quillonsemi.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/products/power.html | 200 | 0 | https://www.coyotepeaktech.com/products/power.html | 200 | follow | 2026-04-07 | 2026-10-02 | Live | 64 |
| https://www.brandtloomis.com/find-a-rep/california | brandtloomis.com | Coyote Peak Technical Sales, San Jose | https://www.coyotepeaktech.com/linecard.html | 404 | 0 | https://www.coyotepeaktech.com/linecard.html | 404 | follow | 2019-02-08 | 2026-10-05 | Live | 58 |
| https://www.ncerc.org/members/coyote-peak | ncerc.org | www.coyotepeaktech.com | https://www.coyotepeaktech.com/ | 200 | 0 | https://www.coyotepeaktech.com/ | 200 | follow | 2026-02-20 | 2026-10-11 | Live | 48 |
| https://www.harrowpointmw.com/contact/representatives | harrowpointmw.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | 0 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2026-03-11 | 2026-10-09 | Live | 41 |
| https://www.kestrelrf.com/sales/reps | kestrelrf.com | Coyote Peak (N. Calif., N. Nevada) | https://www.coyotepeaktech.com/linecard.php | 301 | 1 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2024-02-20 | 2026-10-06 | Live | 37 |
| https://www.tridentvalley.com/resources/line-cards | tridentvalley.com | Coyote Peak Technical Sales line card (PDF) | https://www.coyotepeaktech.com/downloads/CPT\_LineCard\_2024.pdf | 404 | 0 | https://www.coyotepeaktech.com/downloads/CPT\_LineCard\_2024.pdf | 404 | follow | 2024-01-29 | 2026-10-11 | Live | 35 |
| https://www.norvickpower.com/sales/north-america | norvickpower.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/products.php?cat=power | 404 | 0 | https://www.coyotepeaktech.com/products.php?cat=power | 404 | follow | 2020-06-17 | 2026-10-03 | Live | 33 |
| https://www.lockhartswitch.com/find-a-rep | lockhartswitch.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/linecard.php | 301 | 1 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2021-07-12 | 2026-10-11 | Live | 31 |
| https://www.stavelycap.com/contact/reps | stavelycap.com | Coyote Peak Technical Sales, Inc. | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | 0 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2026-03-25 | 2026-10-03 | Live | 29 |
| https://www.sierraelectronicsshow.com/exhibitors | sierraelectronicsshow.com | Coyote Peak Technical Sales, Booth 212 | https://www.coyotepeaktech.com/news/sierra-nevada-show-2026.html | 200 | 0 | https://www.coyotepeaktech.com/news/sierra-nevada-show-2026.html | 200 | follow | 2026-07-09 | 2026-10-10 | Live | 28 |
| https://www.bayshoreelectronicsupply.com/manufacturers/reps | bayshoreelectronicsupply.com | Coyote Peak line card | https://www.coyotepeaktech.com/linecard.html | 404 | 0 | https://www.coyotepeaktech.com/linecard.html | 404 | follow | 2019-05-22 | 2026-10-10 | Live | 27 |
| https://www.tessalyantenna.com/where-to-buy | tessalyantenna.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/line-card.html | 200 | 0 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2026-04-20 | 2026-10-09 | Live | 26 |
| https://www.tollandsensors.com/contact/representatives | tollandsensors.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/line-card.html | 200 | 0 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2026-04-15 | 2026-10-05 | Live | 24 |
| https://www.corvanecable.com/reps | corvanecable.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/reps/nevada.php | 404 | 0 | https://www.coyotepeaktech.com/reps/nevada.php | 404 | follow | 2021-10-05 | 2026-10-03 | Live | 22 |
| https://www.fenwickmotion.com/distributors-and-reps | fenwickmotion.com | Coyote Peak Tech Sales | https://www.coyotepeaktech.com/linecard.html | 404 | 0 | https://www.coyotepeaktech.com/linecard.html | 404 | follow | 2018-08-30 | 2026-10-10 | Live | 21 |
| https://www.monterracomponents.com/manufacturer-support | monterracomponents.com | Request a quote from Coyote Peak | https://www.coyotepeaktech.com/rfq.php | 404 | 0 | https://www.coyotepeaktech.com/rfq.php | 404 | follow | 2021-12-03 | 2026-10-08 | Live | 20 |
| https://www.hallambattery.com/contact/us-west | hallambattery.com | Contact Coyote Peak | https://www.coyotepeaktech.com/contact.html | 200 | 0 | https://www.coyotepeaktech.com/contact.html | 200 | follow | 2026-02-27 | 2026-10-04 | Live | 19 |
| https://www.caldbeckthermal.com/sales/reps | caldbeckthermal.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/products.php?cat=emi | 404 | 0 | https://www.coyotepeaktech.com/products.php?cat=emi | 404 | follow | 2020-10-28 | 2026-10-05 | Live | 18 |
| https://dunmoreflex.com/contact/reps | dunmoreflex.com | Coyote Peak | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | 0 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2026-03-19 | 2026-10-06 | Live | 17 |
| https://www.quillonsemi.com/support/samples | quillonsemi.com | Coyote Peak sample desk | https://www.coyotepeaktech.com/samples.php | 301 | 1 | https://www.coyotepeaktech.com/request-samples.html | 200 | follow | 2022-08-15 | 2026-10-10 | Live | 16 |
| https://merrowcrystal.com/representatives | merrowcrystal.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/line-card.html | 200 | 0 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2026-05-12 | 2026-10-10 | Live | 15 |
| https://www.pellworthgroup.com/interconnect/sales-offices | pellworthgroup.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/ | 200 | 0 | https://www.coyotepeaktech.com/ | 200 | follow | 2026-08-29 | 2026-10-02 | Live | 14 |
| https://www.brandtloomis.com/find-a-rep/nevada | brandtloomis.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/reps/nevada.php | 404 | 0 | https://www.coyotepeaktech.com/reps/nevada.php | 404 | follow | 2021-10-11 | 2026-10-11 | Live | 13 |
| https://www.whitlowshielding.com/contact/reps | whitlowshielding.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/reps/norcal.php | 301 | 1 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2022-01-19 | 2026-10-03 | Live | 13 |
| https://www.interconnectreview.com/directory/representatives-west | interconnectreview.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/line-card.html | 200 | 0 | https://www.coyotepeaktech.com/line-card.html | 200 | nofollow | 2026-04-02 | 2026-10-08 | Live | 12 |
| https://ostranderwg.com/reps | ostranderwg.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/reps/norcal.php | 301 | 1 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2021-09-14 | 2026-10-05 | Live | 12 |
| https://graylockenclosures.com/reps | graylockenclosures.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/territory/ | 200 | 0 | https://www.coyotepeaktech.com/territory/ | 200 | follow | 2026-06-03 | 2026-10-06 | Live | 11 |
| https://www.valleyelectronicsmonthly.com/2025/05/reps-to-know | valleyelectronicsmonthly.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/about/people.html | 404 | 0 | https://www.coyotepeaktech.com/about/people.html | 404 | follow | 2025-05-19 | 2026-10-05 | Live | 11 |
| https://www.washoecomponent.com/reps | washoecomponent.com | Coyote Peak, Northern Nevada | https://www.coyotepeaktech.com/territory/northern-nevada.html | 200 | 0 | https://www.coyotepeaktech.com/territory/northern-nevada.html | 200 | follow | 2026-05-06 | 2026-10-07 | Live | 10 |
| https://www.bayarearfexpo.com/2027/exhibitors | bayarearfexpo.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/line-card.html | 200 | 0 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2026-09-14 | 2026-10-11 | Live | 9 |
| https://www.veltrane.com/representatives | veltrane.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | 0 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2026-03-02 | 2026-10-06 | Live | 9 |
| https://www.ambrosetiming.com/reps | ambrosetiming.com | Coyote Peak (NorCal) | https://www.coyotepeaktech.com/norcal.html | 301 | 2 | https://www.coyotepeaktech.com/territory/northern-california.html | 200 | follow | 2017-11-21 | 2026-10-02 | Live | 8 |
| https://www.ncerc.org/board-of-directors | ncerc.org | William Drummond | https://www.coyotepeaktech.com/team.php | 301 | 1 | https://www.coyotepeaktech.com/about/people.html | 404 | follow | 2023-01-17 | 2026-10-09 | Live | 7 |
| https://www.pellworth.com/reps/ca | pellworth.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/linecard.php | 301 | 1 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2020-11-04 | 2026-08-24 | Lost | 7 |
| https://www.delmasparts.com/links | delmasparts.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/ | 200 | 0 | https://www.coyotepeaktech.com/ | 200 | follow | 2026-03-08 | 2026-10-02 | Live | 6 |
| https://everlinegasket.com/reps | everlinegasket.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/products/thermal-emi.html | 200 | 0 | https://www.coyotepeaktech.com/products/thermal-emi.html | 200 | follow | 2026-05-28 | 2026-10-02 | Live | 6 |
| https://www.ashgrovemag.com/reps | ashgrovemag.com | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/linecard.php | 301 | 1 | https://www.coyotepeaktech.com/line-card.html | 200 | follow | 2021-03-30 | 2026-09-27 | Lost | 5 |
| https://www.sbmicrowave.org/sponsors | sbmicrowave.org | Coyote Peak Technical Sales | http://www.coyotepeaktech.com/ | 301 | 1 | https://www.coyotepeaktech.com/ | 200 | follow | 2018-10-01 | 2026-10-04 | Live | 5 |
| https://www.kestrelrf.com/news/2024-rep-of-the-year | kestrelrf.com | Coyote Peak | https://www.coyotepeaktech.com/news/kestrel-appointment.php | 404 | 0 | https://www.coyotepeaktech.com/news/kestrel-appointment.php | 404 | follow | 2024-02-16 | 2026-10-09 | Live | 4 |
| https://www.ccaforum.org/members/representatives | ccaforum.org | Coyote Peak Technical Sales | https://www.coyotepeaktech.com/products/interconnect.html | 200 | 0 | https://www.coyotepeaktech.com/products/interconnect.html | 200 | follow | 2026-06-30 | 2026-10-03 | Live | 3 |
| https://www.halvorsencomponents.com/linecard | halvorsencomponents.com | Coyote Peak line card | https://www.coyotepeaktech.com/downloads/CPT\_LineCard\_2024.pdf | 404 | 0 | https://www.coyotepeaktech.com/downloads/CPT\_LineCard\_2024.pdf | 404 | follow | 2024-02-05 | 2026-08-30 | Lost | 3 |
| https://www.tollandsensors.com/blog/humidity-sensor-webinar | tollandsensors.com | Coyote Peak | https://www.coyotepeaktech.com/ | 200 | 0 | https://www.coyotepeaktech.com/ | 200 | follow | 2026-06-18 | 2026-10-06 | Live | 2 |
| https://www.valleyelectronicsmonthly.com/2022/10/coyote-peak-open-house | valleyelectronicsmonthly.com | Coyote Peak open house | https://www.coyotepeaktech.com/news/open-house-2022.php | 404 | 0 | https://www.coyotepeaktech.com/news/open-house-2022.php | 404 | follow | 2022-10-12 | 2026-09-29 | Live | 2 |
| http://www.top-company-finder.info/ca/95134/coyote-peak-technical-sales | top-company-finder.info | Coyote Peak Technical Sales San Jose CA | https://www.coyotepeaktech.com/linecard.html | 404 | 0 | https://www.coyotepeaktech.com/linecard.html | 404 | nofollow | 2022-12-13 | 2026-09-18 | Live | 1 |
| http://all-suppliers-usa.info/c/coyotepeak | all-suppliers-usa.info | visit website | http://www.coyotepeaktech.com/ | 301 | 1 | https://www.coyotepeaktech.com/ | 200 | nofollow | 2021-06-08 | 2026-09-11 | Live | 0 |
| http://domain-stats-viewer.xyz/www.coyotepeaktech.com | domain-stats-viewer.xyz | coyotepeaktech.com | https://www.coyotepeaktech.com/ | 200 | 0 | https://www.coyotepeaktech.com/ | 200 | nofollow | 2026-07-27 | 2026-09-22 | Live | 0 |
| http://sanjose.b2b-listings-index.biz/electronics/page7 | sanjose.b2b-listings-index.biz | coyotepeaktech.com | https://www.coyotepeaktech.com/linecard.html | 404 | 0 | https://www.coyotepeaktech.com/linecard.html | 404 | nofollow | 2023-09-04 | 2026-09-20 | Live | 0 |

## line-card.html

[Open the file](inputs/line-card.html) · web page, 19 KB

```
Line Card | Coyote Peak Technical Sales 

   Skip to main content 
   
     Coyote Peak Technical Sales 

          Line Card 

          Products 

          Territory 

          Resources 

          News 

          About 

          Contact 

     Line Card

     We represent 25 manufacturers in Northern California and Northern Nevada. Every link below goes to the manufacturer's own web site and opens in a new tab.

      Download the line card (PDF) 

       Jump to a manufacturer 
       
          Ambrose Timing 

          Ashgrove Magnetics 

          Brandt-Loomis Connector 

          Caldbeck Thermal 

          Corvane Cable Assemblies 

          Dunmore Flex Circuits 

          Everline Gasket & EMI 

          Fenwick Motion 

          Graylock Enclosures 

          Hallam Battery Systems 

          Harrow Point Microwave 

          Kestrel RF Devices 

          Lockhart Switch & Relay 

          Merrow Crystal 

          Norvick Power Conversion 

          Ostrander Waveguide 

          Pellworth Interconnect 

          Quillon Semiconductor 

          Ridgefield Resistor 

          Sable River Fiber 

          Stavely Capacitor 

          Tessaly Antenna Works 

          Tolland Sensors 

          Veltrane Microwave 

          Whitlow Shielding 

     RF & Microwave

          Harrow Point Microwave 

         Cavity, ceramic and lumped-element filters, duplexers and multiplexers from 30 MHz to 40 GHz.

            Harrow Point filter catalog 

            Harrow Point S-parameter library 

          Kestrel RF Devices 

         Low-noise amplifiers, gain blocks and MMIC switches in surface-mount and die form.

            Kestrel amplifier selector 

            Kestrel datasheets 

          Ostrander Waveguide 

         Rigid and flexible waveguide, coax-to-waveguide adapters, loads and horn antennas, WR-28 through WR-284.

            Ostrander product catalog 

            Ostrander flange reference (PDF) 

          Tessaly Antenna Works 

         Embedded, external and custom antennas for cellular, GNSS, Wi-Fi and sub-GHz radios.

            Tessaly antenna products 

            Tessaly antenna selector 

          Veltrane Microwave 

         Isolators, circulators and high-power ferrite components for radar and satcom.

            Veltrane product finder 

            Veltrane outline drawings 

     Interconnect & Cable

          Brandt-Loomis Connector 

         Board-to-board, mezzanine and rugged circular connectors, including MIL-DTL-38999 types.

            Brandt-Loomis connector families 

            Brandt-Loomis competitor cross-reference 

          Corvane Cable Assemblies 

         RF, high-speed and overmolded cable assemblies, built in Reno with two-week prototypes.

            Corvane assembly capabilities 

            Corvane cable configurator 

          Dunmore Flex Circuits 

         Single-layer to 12-layer flex and rigid-flex circuits with in-house assembly.

            Dunmore flex and rigid-flex 

            Dunmore flex design guide (PDF) 

          Pellworth Interconnect 

         Pluggable terminal blocks, power connectors and wire-to-board systems from 2 A to 120 A.

            Pellworth terminal blocks 

            Pellworth CAD models 

          Sable River Fiber 

         Fiber jumpers, MPO trunks, attenuators and expanded-beam optical connectors.

            Sable River fiber assemblies 

            Sable River cleaning and inspection guide (PDF) 

     Power & Magnetics

          Ashgrove Magnetics 

         Power inductors, planar transformers, common-mode chokes and current-sense transformers.

            Ashgrove inductor finder 

            Ashgrove datasheets 

          Hallam Battery Systems 

         Custom lithium-ion packs, battery management boards and chargers for medical and industrial equipment.

            Hallam battery packs 

            Hallam UN 38.3 test documents 

          Norvick Power Conversion 

         AC-DC supplies, DC-DC bricks and DIN-rail power from 5 W to 3 kW.

            Norvick AC-DC supplies 

            Norvick DC-DC configurator 

          Quillon Semiconductor 

         Silicon carbide MOSFETs, GaN power transistors and isolated gate drivers.

            Quillon SiC and GaN devices 

            Quillon SPICE models 

     Passives & Timing

          Ambrose Timing 

         OCXOs, GNSS-disciplined oscillators and low-jitter clock modules.

            Ambrose oscillator products 

            Ambrose quick-turn samples 

          Merrow Crystal 

         Quartz crystals, TCXOs and VCXOs from 32.768 kHz to 250 MHz.

            Merrow crystal and oscillator search 

            Merrow land pattern drawings 

          Ridgefield Resistor 

         Current-sense, thin-film and high-power wirewound resistors.

            Ridgefield parametric search 

            Ridgefield cross-reference (PDF) 

          Stavely Capacitor 

         MLCC, polymer and film capacitors, including AEC-Q200 series.

            Stavely capacitor series 

            Stavely DC bias tool 

     Electromechanical, Sensors & Displays

          Fenwick Motion 

         Brushless DC motors, stepper motors and linear actuators for instruments and automation.

            Fenwick motor families 

            Fenwick motor sizing tool 

          Graylock Enclosures 

         Die-cast, polycarbonate and sheet-metal enclosures with custom machining and printing.

            Graylock enclosure finder 

            Graylock 3D models 

          Lockhart Switch & Relay 

         Sealed pushbutton, rotary and toggle switches, signal relays and contactors.

            Lockhart switch catalog 

            Lockhart relay selector 

          Tolland Sensors 

         Pressure, humidity and position sensors with analog, I²C and IO-Link outputs.

            Tolland sensor products 

            Tolland evaluation kits 

     Thermal & EMI

          Caldbeck Thermal 

         Extruded and skived heat sinks, heat pipes, fans and thermal interface materials.

            Caldbeck heat sink catalog 

            Caldbeck heat sink calculator 

          Everline Gasket & EMI 

         Conductive elastomers, form-in-place gaskets and fabric-over-foam profiles.

            Everline gasket profiles 

            Everline die-cut request form 

          Whitlow Shielding 

         Board-level shields, vent panels and shielded windows, with tooling in five days.

            Whitlow board-level shields 

            Whitlow shield drawings 

     Coyote Peak Technical Sales, Inc. · North First Street, San Jose, CA ·  Request a quote  ·  Request samples  ·  Privacy  ·  Accessibility 

     Links last checked:  July 13, 2026
```

## link\_maintenance\_standard.docx

[Open the file](inputs/link_maintenance_standard.docx) · Word document, 38 KB

Coyote Peak Technical Sales, Inc. \| Marketing \| Revision 3, March 9, 2026 \| Owner: Isabella Franklin

#### 1. Scope

We check links every quarter. Links to other companies' sites appear on two pages only, the line card and the resources page. Product and territory pages link within our own site. The same quarterly check covers links from other sites to ours.

#### 2. Links from our site

| **What the check shows**                                                        | **What we do**                                                                                                                              |
|---------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| 200 and the right page                                                          | Keep.                                                                                                                                       |
| 200, but the page is a "not found" page, a domain for sale or the wrong company | Treat as broken.                                                                                                                            |
| 301 or 308 (permanent redirect)                                                 | Change our link to the final address. If the redirect drops a specific page onto a home page, treat as broken.                              |
| 302 or 307 (temporary redirect)                                                 | Keep our address.                                                                                                                           |
| 403, 429, timeout, certificate or server error                                  | Open by hand. If it opens normally for a visitor, keep.                                                                                     |
| 404, 410, host not found, or otherwise broken                                   | Change to the replacement given by the principal or found in the hand check. If there is none, remove the link together with its list item. |
| Works, but the principal has told us the document is superseded                 | Change to the current document.                                                                                                             |

- Apply every principal notice received since the last check, on both pages.

- When a principal leaves, remove its card, its entry in the jump list and all its items on the resources page. When one joins, add a card in its category and an entry in the jump list. Both lists are alphabetical. The number of manufacturers in the opening line must be right.

- Strip session IDs and tracking parameters (sid, utm\_ and similar) from any address before using it.

- Keep the existing markup: target="\_blank" and rel="noopener" on outside links, link text that names the company, and "(PDF)" in the link text when, and only when, the link opens a PDF.

- Change the "Links last checked" date on both pages to the date the checker ran.

#### 3. Links to our site

- Any retired address of ours that another site still links to must reach a working page. Add a permanent redirect in the .htaccess file to the page that replaced it. Old news items with no replacement go to the news index. Do not send retired pages to the home page.

- One hop only. Point each rule at the final page, never at another retired address.

- Where a live link on a principal's, distributor's or association's site uses a retired address, we ask them to change it to the current one, even if a redirect already catches it. We do not ask trade press to edit published articles, and we ignore automated listing sites. The http:// and non-www forms of our address are handled by the server and need no request.

- Every active principal should link to us from its rep locator page. If it does not, we ask it to add a link to our Northern California territory page. If a former principal still lists us, we ask it to remove the listing.

#### 4. Quarterly link log

One Excel workbook per quarter with two sheets. Each is one row per link.

| **Sheet**               | **Columns**                                                                                                                                                  |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Our links               | Page; Company or site; Link text; Old address; New address; Action (Changed, Removed or Added); Reason. List only links that were changed, removed or added. |
| Requests to other sites | Organization; Web contact; Their page; Address they use now; Address we want; Request (Change, Add or Remove); Note.                                         |

## outbound\_links\_2026-10-12.csv

[Open the file](inputs/outbound_links_2026-10-12.csv) · CSV table, 23 KB

| Source Page | Line | Link Text | Link Address | Status Code | Status | Redirect Hops | Final Address | Final Status | Content Type | Page Title | Response (s) | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| /line-card.html | 81 | Harrow Point Microwave | https://www.harrowpointmw.com/ | 200 | OK | 0 | https://www.harrowpointmw.com/ | 200 | text/html | Harrow Point Microwave \| RF Filters and Duplexers | 0.4 | 2026-10-12 07:30:07 |
| /line-card.html | 84 | Harrow Point filter catalog | https://www.harrowpointmw.com/products/filters | 200 | OK | 0 | https://www.harrowpointmw.com/products/filters | 200 | text/html | Filters \| Harrow Point Microwave | 0.49 | 2026-10-12 07:30:11 |
| /line-card.html | 85 | Harrow Point S-parameter library | https://www.harrowpointmw.com/downloads/sparams.html | 404 | Not Found | 0 |   |   | text/html | 404 \| Harrow Point Microwave | 0.73 | 2026-10-12 07:30:12 |
| /line-card.html | 89 | Kestrel RF Devices | http://www.kestrelrf.com/ | 301 | Moved Permanently | 1 | https://www.kestrelrf.com/ | 200 | text/html | Kestrel RF Devices | 1.07 | 2026-10-12 07:30:16 |
| /line-card.html | 92 | Kestrel amplifier selector | http://www.kestrelrf.com/products/amps.php | 301 | Moved Permanently | 2 | https://www.kestrelrf.com/products/amplifiers | 200 | text/html | Amplifiers \| Kestrel RF Devices | 1.27 | 2026-10-12 07:30:18 |
| /line-card.html | 93 | Kestrel datasheets | https://www.kestrelrf.com/datasheets | 200 | OK | 0 | https://www.kestrelrf.com/datasheets | 200 | text/html | Datasheet Library \| Kestrel RF Devices | 0.86 | 2026-10-12 07:30:22 |
| /line-card.html | 97 | Ostrander Waveguide | https://ostranderwg.com/ | 200 | OK | 0 | https://ostranderwg.com/ | 200 | text/html | Ostrander Waveguide, Inc. | 0.93 | 2026-10-12 07:30:26 |
| /line-card.html | 100 | Ostrander product catalog | https://ostranderwg.com/catalog | 302 | Found | 1 | https://ostranderwg.com/catalog/2026-q4 | 200 | text/html | Q4 2026 Catalog \| Ostrander Waveguide | 0.97 | 2026-10-12 07:30:27 |
| /line-card.html | 101 | Ostrander flange reference (PDF) | https://ostranderwg.com/files/flange-reference-rev-d.pdf | 200 | OK | 0 | https://ostranderwg.com/files/flange-reference-rev-d.pdf | 200 | application/pdf |   | 1.82 | 2026-10-12 07:30:29 |
| /line-card.html | 105 | Tessaly Antenna Works | https://www.tessalyantenna.com/ | 403 | Forbidden | 0 |   |   | text/html |   | 1.4 | 2026-10-12 07:30:33 |
| /line-card.html | 108 | Tessaly antenna products | https://www.tessalyantenna.com/antennas | 403 | Forbidden | 0 |   |   | text/html |   | 0.49 | 2026-10-12 07:30:35 |
| /line-card.html | 109 | Tessaly antenna selector | https://www.tessalyantenna.com/selector | 403 | Forbidden | 0 |   |   | text/html |   | 1.69 | 2026-10-12 07:30:39 |
| /line-card.html | 113 | Veltrane Microwave | https://www.veltrane.com/ | 200 | OK | 0 | https://www.veltrane.com/ | 200 | text/html | Veltrane Microwave \| Ferrite Solutions | 0.98 | 2026-10-12 07:30:41 |
| /line-card.html | 116 | Veltrane product finder | https://www.veltrane.com/products | 200 | OK | 0 | https://www.veltrane.com/products | 200 | text/html | Product Finder \| Veltrane Microwave | 0.52 | 2026-10-12 07:30:44 |
| /line-card.html | 117 | Veltrane outline drawings | https://www.veltrane.com/support/drawings | 200 | OK | 0 | https://www.veltrane.com/support/drawings | 200 | text/html | Outline Drawings \| Veltrane Microwave | 1.9 | 2026-10-12 07:30:46 |
| /line-card.html | 125 | Brandt-Loomis Connector | https://www.brandtloomis.com/ | 200 | OK | 0 | https://www.brandtloomis.com/ | 200 | text/html | Brandt-Loomis Connector Co. | 1.72 | 2026-10-12 07:30:49 |
| /line-card.html | 128 | Brandt-Loomis connector families | https://www.brandtloomis.com/connectors | 200 | OK | 0 | https://www.brandtloomis.com/connectors | 200 | text/html | Connector Families \| Brandt-Loomis | 1.03 | 2026-10-12 07:30:50 |
| /line-card.html | 129 | Brandt-Loomis competitor cross-reference | https://www.brandtloomis.com/xref/index.asp | 404 | Not Found | 0 |   |   | text/html | Page not found \| Brandt-Loomis | 1.55 | 2026-10-12 07:30:52 |
| /line-card.html | 133 | Corvane Cable Assemblies | https://www.corvanecable.com/ | 200 | OK | 0 | https://www.corvanecable.com/ | 200 | text/html | Corvane Cable Assemblies \| Reno, NV | 0.77 | 2026-10-12 07:30:54 |
| /line-card.html | 136 | Corvane assembly capabilities | https://www.corvanecable.com/capabilities | 200 | OK | 0 | https://www.corvanecable.com/capabilities | 200 | text/html | Capabilities \| Corvane Cable | 0.51 | 2026-10-12 07:30:56 |
| /line-card.html | 137 | Corvane cable configurator | https://www.corvanecable.com/configurator | 429 | Too Many Requests | 0 |   |   | text/html |   | 1.48 | 2026-10-12 07:30:57 |
| /line-card.html | 141 | Dunmore Flex Circuits | https://dunmoreflex.com/ | 200 | OK | 0 | https://dunmoreflex.com/ | 200 | text/html | Dunmore Flex Circuits | 1.05 | 2026-10-12 07:30:59 |
| /line-card.html | 144 | Dunmore flex and rigid-flex | https://dunmoreflex.com/services/rigid-flex | 200 | OK | 0 | https://dunmoreflex.com/services/rigid-flex | 200 | text/html | Rigid-Flex \| Dunmore Flex Circuits | 1.09 | 2026-10-12 07:31:02 |
| /line-card.html | 145 | Dunmore flex design guide (PDF) | https://dunmoreflex.com/pdf/flex-design-guide-v4.pdf | 404 | Not Found | 0 |   |   | text/html | Not Found | 1.26 | 2026-10-12 07:31:06 |
| /line-card.html | 149 | Pellworth Interconnect | https://www.pellworth.com/ | 301 | Moved Permanently | 1 | https://www.pellworthgroup.com/interconnect/ | 200 | text/html | Interconnect Division \| Pellworth Group | 1.53 | 2026-10-12 07:31:09 |
| /line-card.html | 152 | Pellworth terminal blocks | https://www.pellworth.com/terminal-blocks | 301 | Moved Permanently | 1 | https://www.pellworthgroup.com/interconnect/terminal-blocks | 200 | text/html | Terminal Blocks \| Pellworth Group | 0.77 | 2026-10-12 07:31:11 |
| /line-card.html | 153 | Pellworth CAD models | https://www.pellworth.com/cad | 301 | Moved Permanently | 1 | https://www.pellworthgroup.com/ | 200 | text/html | Pellworth Group | 1.37 | 2026-10-12 07:31:12 |
| /line-card.html | 157 | Sable River Fiber | https://www.sableriverfiber.com/ |   | Timed out | 0 |   |   |   |   | 30.0 | 2026-10-12 07:31:43 |
| /line-card.html | 160 | Sable River fiber assemblies | https://www.sableriverfiber.com/assemblies |   | Timed out | 0 |   |   |   |   | 30.0 | 2026-10-12 07:32:15 |
| /line-card.html | 161 | Sable River cleaning and inspection guide (PDF) | https://www.sableriverfiber.com/docs/SRF-cleaning-inspection.pdf | 200 | OK | 0 | https://www.sableriverfiber.com/docs/SRF-cleaning-inspection.pdf | 200 | application/pdf |   | 1.74 | 2026-10-12 07:32:17 |
| /line-card.html | 169 | Ashgrove Magnetics | https://www.ashgrovemag.com/ |   | Host not found (DNS) | 0 |   |   |   |   |   | 2026-10-12 07:32:19 |
| /line-card.html | 172 | Ashgrove inductor finder | https://www.ashgrovemag.com/finder |   | Host not found (DNS) | 0 |   |   |   |   |   | 2026-10-12 07:32:20 |
| /line-card.html | 173 | Ashgrove datasheets | https://www.ashgrovemag.com/datasheets |   | Host not found (DNS) | 0 |   |   |   |   |   | 2026-10-12 07:32:21 |
| /line-card.html | 177 | Hallam Battery Systems | https://www.hallambattery.com/ | 200 | OK | 0 | https://www.hallambattery.com/ | 200 | text/html | Hallam Battery Systems | 1.09 | 2026-10-12 07:32:24 |
| /line-card.html | 180 | Hallam battery packs | https://www.hallambattery.com/packs | 200 | OK | 0 | https://www.hallambattery.com/packs | 200 | text/html | Battery Packs \| Hallam Battery Systems | 1.22 | 2026-10-12 07:32:27 |
| /line-card.html | 181 | Hallam UN 38.3 test documents | https://www.hallambattery.com/compliance/un383 | 302 | Found | 1 | https://www.hallambattery.com/portal/login?next=/compliance/un383 | 200 | text/html | Sign in \| Hallam Customer Portal | 1.83 | 2026-10-12 07:32:28 |
| /line-card.html | 185 | Norvick Power Conversion | https://norvickpower.com/ | 301 | Moved Permanently | 1 | https://www.norvickpower.com/ | 200 | text/html | Norvick Power Conversion | 0.25 | 2026-10-12 07:32:32 |
| /line-card.html | 188 | Norvick AC-DC supplies | https://norvickpower.com/acdc/ | 301 | Moved Permanently | 2 | https://www.norvickpower.com/products/ac-dc?sid=8F2C41D07A | 200 | text/html | AC-DC Power Supplies \| Norvick | 1.26 | 2026-10-12 07:32:36 |
| /line-card.html | 189 | Norvick DC-DC configurator | https://www.norvickpower.com/configure/dc-dc | 200 | OK | 0 | https://www.norvickpower.com/configure/dc-dc | 200 | text/html | DC-DC Configurator \| Norvick | 0.82 | 2026-10-12 07:32:39 |
| /line-card.html | 193 | Quillon Semiconductor | https://www.quillonsemi.com/ | 200 | OK | 0 | https://www.quillonsemi.com/ | 200 | text/html | Quillon Semiconductor \| SiC and GaN Power | 1.45 | 2026-10-12 07:32:41 |
| /line-card.html | 196 | Quillon SiC and GaN devices | https://www.quillonsemi.com/products/sic-gan | 404 | Not Found | 0 |   |   | text/html | Page Not Found \| Quillon | 0.4 | 2026-10-12 07:32:45 |
| /line-card.html | 197 | Quillon SPICE models | https://www.quillonsemi.com/design/models | 200 | OK | 0 | https://www.quillonsemi.com/design/models | 200 | text/html | SPICE and PLECS Models \| Quillon | 0.46 | 2026-10-12 07:32:48 |
| /line-card.html | 205 | Ambrose Timing | http://www.ambrosetiming.com/ | 301 | Moved Permanently | 1 | https://www.ambrosetiming.com/ | 200 | text/html | Ambrose Timing | 1.44 | 2026-10-12 07:32:50 |
| /line-card.html | 208 | Ambrose oscillator products | http://www.ambrosetiming.com/oscillators | 301 | Moved Permanently | 1 | https://www.ambrosetiming.com/oscillators | 200 | text/html | Oscillators \| Ambrose Timing | 1.36 | 2026-10-12 07:32:53 |
| /line-card.html | 209 | Ambrose quick-turn samples | http://www.ambrosetiming.com/samples | 301 | Moved Permanently | 1 | https://www.ambrosetiming.com/samples | 200 | text/html | Sample Requests \| Ambrose Timing | 1.7 | 2026-10-12 07:32:55 |
| /line-card.html | 213 | Merrow Crystal | https://merrowcrystal.com/ |   | SSL certificate expired | 0 |   |   |   |   | 0.22 | 2026-10-12 07:32:59 |
| /line-card.html | 216 | Merrow crystal and oscillator search | https://merrowcrystal.com/search |   | SSL certificate expired | 0 |   |   |   |   | 0.42 | 2026-10-12 07:33:01 |
| /line-card.html | 217 | Merrow land pattern drawings | https://merrowcrystal.com/land-patterns |   | SSL certificate expired | 0 |   |   |   |   | 0.77 | 2026-10-12 07:33:04 |
| /line-card.html | 221 | Ridgefield Resistor | https://www.ridgefieldresistor.com/ | 200 | OK | 0 | https://www.ridgefieldresistor.com/ | 200 | text/html | Ridgefield Resistor Corp. | 1.69 | 2026-10-12 07:33:06 |
| /line-card.html | 224 | Ridgefield parametric search | https://www.ridgefieldresistor.com/search | 200 | OK | 0 | https://www.ridgefieldresistor.com/search | 200 | text/html | Parametric Search \| Ridgefield Resistor | 1.24 | 2026-10-12 07:33:08 |
| /line-card.html | 225 | Ridgefield cross-reference (PDF) | https://www.ridgefieldresistor.com/pdf/RR-xref-2025.pdf | 200 | OK | 0 | https://www.ridgefieldresistor.com/pdf/RR-xref-2025.pdf | 200 | application/pdf |   | 1.89 | 2026-10-12 07:33:10 |
| /line-card.html | 229 | Stavely Capacitor | https://www.stavelycap.com/ | 200 | OK | 0 | https://www.stavelycap.com/ | 200 | text/html | Stavely Capacitor | 1.15 | 2026-10-12 07:33:12 |
| /line-card.html | 232 | Stavely capacitor series | https://www.stavelycap.com/series | 200 | OK | 0 | https://www.stavelycap.com/series | 200 | text/html | Capacitor Series \| Stavely | 1.39 | 2026-10-12 07:33:16 |
| /line-card.html | 233 | Stavely DC bias tool | https://www.stavelycap.com/tools/dcbias | 301 | Moved Permanently | 1 | https://tools.stavelycap.com/dc-bias | 200 | text/html | DC Bias Characteristics \| Stavely Design Tools | 0.66 | 2026-10-12 07:33:20 |
| /line-card.html | 241 | Fenwick Motion | https://www.fenwickmotion.com/ | 200 | OK | 0 | https://www.fenwickmotion.com/ | 200 | text/html | Fenwick Motion | 1.39 | 2026-10-12 07:33:23 |
| /line-card.html | 244 | Fenwick motor families | https://www.fenwickmotion.com/motors | 200 | OK | 0 | https://www.fenwickmotion.com/motors | 200 | text/html | Motors \| Fenwick Motion | 1.14 | 2026-10-12 07:33:27 |
| /line-card.html | 245 | Fenwick motor sizing tool | https://www.fenwickmotion.com/sizing | 301 | Moved Permanently | 1 | https://www.fenwickmotion.com/ | 200 | text/html | Fenwick Motion | 1.29 | 2026-10-12 07:33:29 |
| /line-card.html | 249 | Graylock Enclosures | https://graylockenclosures.com/ | 200 | OK | 0 | https://graylockenclosures.com/ | 200 | text/html | Graylock Enclosures | 0.14 | 2026-10-12 07:33:30 |
| /line-card.html | 252 | Graylock enclosure finder | https://graylockenclosures.com/find | 308 | Permanent Redirect | 1 | https://graylockenclosures.com/enclosures | 200 | text/html | Enclosure Finder \| Graylock | 0.3 | 2026-10-12 07:33:32 |

… (63 more rows in the original file)

## principal\_web\_contacts.xlsx

[Open the file](inputs/principal_web_contacts.xlsx) · Excel workbook, 13 KB

**Sheet: Principals**

| Principals: web addresses and contacts (updated October 8, 2026) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Principal | Line card category | Status | Start date (end date if Ended) | Web site | Their rep locator page | Web contact |
| Ambrose Timing | Passives &amp; Timing | Active | 2007-03-15 | https://www.ambrosetiming.com/ | https://www.ambrosetiming.com/reps | sales@ambrosetiming.com |
| Ashgrove Magnetics | Power &amp; Magnetics | Active | 2012-04-01 | https://www.lindholmcomponents.com/ashgrove/ | https://www.lindholmcomponents.com/ashgrove/representatives | webteam@lindholmcomponents.com |
| Brandt-Loomis Connector | Interconnect &amp; Cable | Active | 2005-04-15 | https://www.brandtloomis.com/ | https://www.brandtloomis.com/find-a-rep/california | channel@brandtloomis.com |
| Caldbeck Thermal | Thermal &amp; EMI | Active | 2015-04-15 | https://www.caldbeckthermal.com/ | https://www.caldbeckthermal.com/sales/reps | marketing@caldbeckthermal.com |
| Corvane Cable Assemblies | Interconnect &amp; Cable | Active | 2007-07-01 | https://www.corvanecable.com/ | https://www.corvanecable.com/reps | info@corvanecable.com |
| Dunmore Flex Circuits | Interconnect &amp; Cable | Active | 2014-01-01 | https://dunmoreflex.com/ | https://dunmoreflex.com/contact/reps | hello@dunmoreflex.com |
| Everline Gasket &amp; EMI | Thermal &amp; EMI | Active | 2007-04-15 | https://everlinegasket.com/ | https://everlinegasket.com/reps | office@everlinegasket.com |
| Fenwick Motion | Electromechanical, Sensors &amp; Displays | Active | 2006-03-15 | https://www.fenwickmotion.com/ | https://www.fenwickmotion.com/distributors-and-reps | marketing@fenwickmotion.com |
| Graylock Enclosures | Electromechanical, Sensors &amp; Displays | Active | 2011-09-01 | https://graylockenclosures.com/ | https://graylockenclosures.com/reps | orders@graylockenclosures.com |
| Hallam Battery Systems | Power &amp; Magnetics | Active | 2009-03-15 | https://www.hallambattery.com/ | https://www.hallambattery.com/contact/us-west | marketing@hallambattery.com |
| Harrow Point Microwave | RF &amp; Microwave | Active | 2011-10-15 | https://www.harrowpointmw.com/ | https://www.harrowpointmw.com/contact/representatives | marketing@harrowpointmw.com |
| Kestrel RF Devices | RF &amp; Microwave | Active | 2024-02-01 | https://www.kestrelrf.com/ | https://www.kestrelrf.com/sales/reps | web@kestrelrf.com |
| Lockhart Switch &amp; Relay | Electromechanical, Sensors &amp; Displays | Active | 2006-09-15 | https://www.lockhartswitch.com/ | https://www.lockhartswitch.com/find-a-rep | marketing@lockhartswitch.com |
| Merrow Crystal | Passives &amp; Timing | Active | 2012-04-15 | https://merrowcrystal.com/ | https://merrowcrystal.com/representatives | marketing@merrowcrystal.com |
| Norvick Power Conversion | Power &amp; Magnetics | Active | 2008-06-01 | https://www.norvickpower.com/ | https://www.norvickpower.com/sales/north-america | marketing@norvickpower.com |
| Ostrander Waveguide | RF &amp; Microwave | Active | 2015-06-01 | https://ostranderwg.com/ | https://ostranderwg.com/reps | sales@ostranderwg.com |
| Pellworth Interconnect | Interconnect &amp; Cable | Active | 2013-07-01 | https://www.pellworthgroup.com/interconnect/ | https://www.pellworthgroup.com/interconnect/sales-offices | digital@pellworthgroup.com |
| Quillon Semiconductor | Power &amp; Magnetics | Active | 2015-10-01 | https://www.quillonsemi.com/ | https://www.quillonsemi.com/buy/representatives | channel@quillonsemi.com |
| Ridgefield Resistor | Passives &amp; Timing | Active | 2014-07-15 | https://www.ridgefieldresistor.com/ | https://www.ridgefieldresistor.com/reps/usa | marketing@ridgefieldresistor.com |
| Sable River Fiber | Interconnect &amp; Cable | Active | 2005-07-01 | https://www.sableriverfiber.com/ | https://www.sableriverfiber.com/representatives | support@sableriverfiber.com |
| Stavely Capacitor | Passives &amp; Timing | Active | 2006-03-01 | https://www.stavelycap.com/ | https://www.stavelycap.com/contact/reps | webmaster@stavelycap.com |
| Tamsin Display Technology | Electromechanical, Sensors &amp; Displays | Active | 2026-10-01 | https://www.tamsindisplay.com/ | https://www.tamsindisplay.com/sales/reps-north-america | partners@tamsindisplay.com |
| Tessaly Antenna Works | RF &amp; Microwave | Active | 2016-09-01 | https://www.tessalyantenna.com/ | https://www.tessalyantenna.com/where-to-buy | marcom@tessalyantenna.com |
| Tolland Sensors | Electromechanical, Sensors &amp; Displays | Active | 2011-03-15 | https://www.tollandsensors.com/ | https://www.tollandsensors.com/contact/representatives | marcom@tollandsensors.com |
| Veltrane Microwave | RF &amp; Microwave | Ended | 2026-09-30 | https://www.veltrane.com/ | https://www.veltrane.com/representatives | marketing@veltrane.com |
| Whitlow Shielding | Thermal &amp; EMI | Active | 2012-03-01 | https://www.whitlowshielding.com/ | https://www.whitlowshielding.com/contact/reps | sales@whitlowshielding.com |

**Sheet: Notices**

| Notices from principals since the July 13 link check |   |   |   |   |   |
|---|---|---|---|---|---|
| Received | Principal | Notice | Old address | New address | Logged by |
| 2026-07-16 | Ridgefield Resistor | 2026 cross-reference issued. 2025 edition is obsolete; it stays on their server for customers with open projects. | https://www.ridgefieldresistor.com/pdf/RR-xref-2025.pdf | https://www.ridgefieldresistor.com/pdf/RR-xref-2026.pdf | J. Kealoha |
| 2026-07-22 | Tolland Sensors | New price book portal for reps. Log-ins sent to outside sales directly. |   | https://reps.tollandsensors.com/ | J. Kealoha |
| 2026-07-30 | Harrow Point Microwave | S-parameter library moved to the support area of the site. | https://www.harrowpointmw.com/downloads/sparams.html | https://www.harrowpointmw.com/support/s-parameters | J. Kealoha |
| 2026-08-04 | Ashgrove Magnetics | Acquired by Lindholm Components, effective August 3. The Ashgrove name is kept for the product line and the copy on our line card may stay as it is. Old domain will be switched off at the end of September. New home page. | https://www.ashgrovemag.com/ | https://www.lindholmcomponents.com/ashgrove/ | J. Kealoha |
| 2026-08-04 | Ashgrove Magnetics | Same notice. Inductor finder. | https://www.ashgrovemag.com/finder | https://www.lindholmcomponents.com/ashgrove/inductor-finder | J. Kealoha |
| 2026-08-04 | Ashgrove Magnetics | Same notice. Datasheets. | https://www.ashgrovemag.com/datasheets | https://www.lindholmcomponents.com/ashgrove/datasheets | J. Kealoha |
| 2026-08-04 | Ashgrove Magnetics | Same notice. App notes keep their file names under the new library folder. | https://www.ashgrovemag.com/library/ | https://www.lindholmcomponents.com/ashgrove/library/ | J. Kealoha |
| 2026-08-11 | Graylock Enclosures | Closed for inventory August 24 to 28. No web change. |   |   | J. Kealoha |
| 2026-08-19 | Dunmore Flex Circuits | Design guide v5 is now a web page. The v4 PDF has been taken down. | https://dunmoreflex.com/pdf/flex-design-guide-v4.pdf | https://dunmoreflex.com/design-guide | J. Kealoha |
| 2026-08-27 | Pellworth Interconnect | Site folded into the Pellworth Group corporate site. Old addresses forward, but the CAD library does not forward to the right page. | https://www.pellworth.com/cad | https://www.pellworthgroup.com/interconnect/library/cad | J. Kealoha |
| 2026-09-03 | Lockhart Switch &amp; Relay | Relay selector rebuilt. Old address shows their "not found" page. | https://www.lockhartswitch.com/relay-selector | https://www.lockhartswitch.com/relays/select | J. Kealoha |
| 2026-09-09 | Ostrander Waveguide | Flange reference Rev. E released. Corrects the WR-42 hole pattern; please stop using Rev. D. | https://ostranderwg.com/files/flange-reference-rev-d.pdf | https://ostranderwg.com/files/flange-reference-rev-e.pdf | J. Kealoha |
| 2026-09-15 | Caldbeck Thermal | Heat sink calculator replaced. The old one is gone for good. | https://www.caldbeckthermal.com/calc/heatsink.aspx | https://www.caldbeckthermal.com/tools/heat-sink-calculator | J. Kealoha |
| 2026-09-24 | Veltrane Microwave | Representation ended by mutual agreement, effective September 30 (per V. Nelson). Take the company and everything of theirs off the web site. V. Nelson is reissuing the PDF line card separately under the same file name. |   |   | J. Kealoha |
| 2026-09-28 | Tamsin Display Technology | New line, effective October 1 (per V. Nelson). List under Electromechanical, Sensors &amp; Displays. Copy approved by Tamsin: "Sunlight-readable TFT, OLED and bar-type display modules, touch panels and cover glass." Home page. |   | https://www.tamsindisplay.com/ | J. Kealoha |
| 2026-09-28 | Tamsin Display Technology | Same notice. Link text "Tamsin display modules". |   | https://www.tamsindisplay.com/displays | J. Kealoha |
| 2026-09-28 | Tamsin Display Technology | Same notice. Link text "Tamsin datasheets". |   | https://www.tamsindisplay.com/support/datasheets | J. Kealoha |
| 2026-10-06 | Whitlow Shielding | Booth number for the Golden State Embedded Conference is 418. No web change. |   |   | J. Kealoha |

**Sheet: Browser check**

| Links the checker could not settle, opened by hand October 13, 2026 (J. Kealoha) |   |   |
|---|---|---|
| Link address | What I found | Use instead |
| https://www.tessalyantenna.com/ | Opens normally. |   |
| https://www.tessalyantenna.com/antennas | Opens normally. |   |
| https://www.tessalyantenna.com/selector | Their "page not found". The selector is now under the Tools menu. | https://www.tessalyantenna.com/tools/antenna-selector |
| https://www.brandtloomis.com/xref/index.asp | Not found. Called their marketing desk: cross-reference has been withdrawn and nothing replaces it. |   |
| https://www.corvanecable.com/configurator | Opens normally. |   |
| https://www.sableriverfiber.com/ | Opens normally, only slow (about 15 seconds). |   |
| https://www.sableriverfiber.com/assemblies | Opens normally, also slow. |   |
| https://www.hallambattery.com/compliance/un383 | Goes to a customer sign-in, then to the documents. Hallam says that is how it is meant to work. |   |
| https://www.quillonsemi.com/products/sic-gan | Not found. SiC and GaN now have separate pages; both are listed on the main products page. | https://www.quillonsemi.com/products |
| https://merrowcrystal.com/ (all four Merrow links) | Certificate was renewed this morning. All four open with no warning. |   |
| https://www.fenwickmotion.com/sizing | Goes to their home page. Fenwick says the sizing tool was retired in August, no replacement planned. |   |
| https://everlinegasket.com/ (home, profiles, die-cut) | Site was down Monday. All three open normally today. |   |
| https://everlinegasket.com/pdf/galvanic-chart.pdf | Site is back up but this file is not found. Not in their literature list either. |   |
| https://boardwright-tools.com/trace-width | Domain for sale page. The site is gone. |   |
| https://www.harnessreference.com/awg.htm | Not found. Same table is at the new address. | https://www.harnessreference.com/tables/awg |
| https://ostranderwg.com/files/tn5.pdf | Not found. Same tech note is in their Tech Notes folder. | https://ostranderwg.com/files/technotes/TN-5-flange-torque.pdf |
| https://www.guadalupeelectronics.com/ | Opens normally. |   |
| https://www.halvorsencomponents.com/ | Goes to Trident Valley. Halvorsen was merged into Trident Valley on September 1. Vernon says drop the Halvorsen entry; Trident Valley is already listed. |   |
| https://www.monterracomponents.com/line-card | Opens normally. |   |
| https://www.sbmicrowave.org/calendar.html | Not found. Calendar is now on the Meetings page. | https://www.sbmicrowave.org/meetings |
| https://www.wctmg.org/ | Does not open. NCERC newsletter says the group disbanded in June. |   |
| https://www.sierraelectronicsshow.com/exhibitors2025.html | Not found. They now keep one standing page for the current exhibitor list. | https://www.sierraelectronicsshow.com/exhibitors |

**Sheet: Other contacts**

| Distributors, associations, shows and press |   |   |
|---|---|---|
| Organization | Type | Web contact |
| Bayshore Electronic Supply | Distributor | web@bayshoreelectronicsupply.com |
| Delmas Parts &amp; Semiconductor | Distributor | counter@delmasparts.com |
| Guadalupe River Electronics | Distributor | info@guadalupeelectronics.com |
| Monterra Components | Distributor | marketing@monterracomponents.com |
| Pacheco Industrial Electronics | Distributor | webmaster@pachecoindustrial.com |
| Trident Valley Electronics | Distributor | digital@tridentvalley.com |
| Washoe Component Supply | Distributor | sales@washoecomponent.com |
| Connector and Cable Assembly Forum | Association | admin@ccaforum.org |
| Northern California Electronics Representatives Council | Association | office@ncerc.org |
| South Bay Microwave Society | Association | webmaster@sbmicrowave.org |
| Bay Area RF and Microwave Expo | Trade show | exhibits@bayarearfexpo.com |
| Sierra Nevada Electronics Show | Trade show | exhibitors@sierraelectronicsshow.com |
| Interconnect Review | Trade press | editor@interconnectreview.com |
| Valley Electronics Monthly | Trade press | news@valleyelectronicsmonthly.com |

## resources.html

[Open the file](inputs/resources.html) · web page, 15 KB

```
Design Resources | Coyote Peak Technical Sales 

   Skip to main content 
   
     Coyote Peak Technical Sales 

          Line Card 

          Products 

          Territory 

          Resources 

          News 

          About 

          Contact 

     Design Resources

     Tools, application notes and trade contacts our field engineers use most. Outside links open in a new tab.

       On this page 
       
          Calculators & Selection Tools 

          Application Notes & Design Guides 

          Stocking Distributors 

          Standards & Associations 

          Trade Shows & Trade Press 

     Calculators & Selection Tools

         Antenna selector, Tessaly Antenna Works 
         Filter by band, gain, size and mounting. 

         Battery run-time estimator, Hallam Battery Systems 
         Pack capacity against load profile and temperature. 

         Crystal load capacitance calculator, Merrow Crystal 
         Works out C1 and C2 for a target CL and stray capacitance. 

         DC bias tool, Stavely Capacitor 
         Effective capacitance at your working voltage. 

         dB and dBm conversion chart, RF Bench Notes 
         Power, voltage and VSWR on one page. 

         Heat sink calculator, Caldbeck Thermal 
         Required thermal resistance from power, ambient and airflow. 

         Link budget calculator, Veltrane Microwave 
         Free-space path loss with margin. 

         Microstrip and stripline calculator, RF Bench Notes 
         Impedance, effective permittivity and loss. 

         PCB trace width calculator, Boardwright Tools 
         Trace width for a given current and temperature rise. 

         RF cascade calculator, Kestrel RF Devices 
         Noise figure, gain and IP3 for up to ten stages. 

         Unit conversion, NIST 
         SI and U.S. customary units. 

         Wire gauge and ampacity table, Harness Shop Reference 
         AWG sizes 36 to 4/0, bundled and free air. 

     Application Notes & Design Guides

         Flex design guide (PDF), Dunmore Flex Circuits 
         Bend radius, stiffeners, coverlay and panelization. 

         AN-107: Choosing a filter topology (PDF), Harrow Point Microwave 
         Cavity, ceramic and lumped-element trade-offs. 

         AN-22: Biasing a low-noise amplifier (PDF), Kestrel RF Devices 
         Active and resistive bias, with layouts. 

         TN-5: Flange torque and alignment (PDF), Ostrander Waveguide 
         Torque sequence for UG and CPR flanges. 

         AN-31: Isolator placement in transmit chains (PDF), Veltrane Microwave 
         Reflected power and thermal limits. 

         Plating and mating-cycle guide (PDF), Brandt-Loomis Connector 
         Gold, palladium-nickel and tin compared. 

         AN-014: Derating terminal blocks (PDF), Pellworth Interconnect 
         Current against ambient and pole count. 

         AN-9: Limiting inrush current (PDF), Norvick Power Conversion 
         NTC, relay and active methods. 

         Core loss estimation (PDF), Ashgrove Magnetics 
         Steinmetz fits for non-sinusoidal waveforms. 

         Gate-drive layout for SiC (PDF), Quillon Semiconductor 
         Loop inductance and Kelvin source connections. 

         Phase noise primer (PDF), Ambrose Timing 
         Reading a phase noise plot and converting to jitter. 

         Selecting a thermal interface material, Caldbeck Thermal 
         Pads, greases and phase-change films. 

         Shield gasket compression (PDF), Whitlow Shielding 
         Force and deflection for common profiles. 

         Galvanic compatibility chart (PDF), Everline Gasket & EMI 
         Gasket fillers against common housing finishes. 

     Stocking Distributors

         Bayshore Electronic Supply 
         Hayward. Connectors, switches, relays and enclosures. 

         Delmas Parts & Semiconductor 
         San Jose. Semiconductors and passives, will-call counter. 

         Guadalupe River Electronics 
         Santa Clara. Power supplies, batteries and chargers. 

         Halvorsen Components 
         Fremont. RF components and cable assemblies. 

         Monterra Components 
         Monterey. Timing, sensors and thermal products. 

         Pacheco Industrial Electronics 
         Concord. Motion, switches and industrial power. 

         Trident Valley Electronics 
         Milpitas. Full-line stocking distributor. 

         Washoe Component Supply 
         Sparks, Nevada. Interconnect and electromechanical. 

     Standards & Associations

         Connector and Cable Assembly Forum 
         Workmanship and supplier working groups. 

         Federal Communications Commission 
         Equipment authorization and Part 15 rules. 

         IEEE 
         Standards and local section meetings. 

         Northern California Electronics Representatives Council 
         Our regional trade association. 

         SAE International 
         Automotive and aerospace standards. 

         South Bay Microwave Society meeting calendar 
         Monthly talks, September through May. 

         West Coast Test and Measurement Group 
         User group for bench and automated test. 

     Trade Shows & Trade Press

         Bay Area RF and Microwave Expo 
         Santa Clara, each spring. 

         Golden State Embedded Conference 
         San Jose, each fall. 

         Interconnect Review 
         Connectors, cable and board-level packaging. 

         Power Design West 
         Power conversion and magnetics, each summer. 

         Sierra Nevada Electronics Show exhibitor list 
         Reno, each September. We exhibit every year. 

         Valley Electronics Monthly 
         Bay Area manufacturing and design news. 

     Coyote Peak Technical Sales, Inc. · North First Street, San Jose, CA ·  Request a quote  ·  Request samples  ·  Privacy  ·  Accessibility 

     Links last checked:  July 13, 2026
```

## sitemap.xml

[Open the file](inputs/sitemap.xml) · XML, 3 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://www.coyotepeaktech.com/</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/about/</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/about/team.html</loc>
    <lastmod>2026-05-11</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/about/careers.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/line-card.html</loc>
    <lastmod>2026-07-14</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/rf-microwave.html</loc>
    <lastmod>2026-10-01</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/interconnect.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/power.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/passives-timing.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/electromechanical.html</loc>
    <lastmod>2026-10-01</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/products/thermal-emi.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/territory/</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/territory/northern-california.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/territory/northern-nevada.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/resources.html</loc>
    <lastmod>2026-07-14</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/request-a-quote.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/request-samples.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/contact.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/news/</loc>
    <lastmod>2026-10-01</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/news/kestrel-rf-appointment.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/news/sierra-nevada-show-2026.html</loc>
    <lastmod>2026-08-20</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/news/new-office-north-first-street.html</loc>
    <lastmod>2026-04-13</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/news/tamsin-display-appointment.html</loc>
    <lastmod>2026-10-01</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/downloads/coyote-peak-line-card.pdf</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/downloads/credit-application.pdf</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/privacy.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
  <url>
    <loc>https://www.coyotepeaktech.com/accessibility.html</loc>
    <lastmod>2026-02-16</lastmod>
  </url>
</urlset>
```
