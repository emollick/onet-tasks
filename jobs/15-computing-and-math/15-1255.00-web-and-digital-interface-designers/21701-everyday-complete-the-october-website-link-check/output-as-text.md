# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## htaccess.txt

[Open the file](output/htaccess.txt) · text, 3 KB

```
# www.coyotepeaktech.com
# Upload to the web root as .htaccess
# Last change 2026-10-16 EW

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
RewriteRule ^linecard\.html$ /line-card.html [R=301,L]
RewriteRule ^about-us\.php$ /about/ [R=301,L]
RewriteRule ^team\.php$ /about/team.html [R=301,L]
RewriteRule ^about/people\.html$ /about/team.html [R=301,L]
RewriteRule ^contact-us\.php$ /contact.html [R=301,L]
RewriteRule ^samples\.php$ /request-samples.html [R=301,L]
RewriteRule ^rfq\.php$ /request-a-quote.html [R=301,L]
RewriteRule ^links\.php$ /resources.html [R=301,L]
RewriteRule ^news\.php$ /news/ [R=301,L]
RewriteRule ^careers\.php$ /about/careers.html [R=301,L]

# Rep territory pages
RewriteRule ^reps/norcal\.php$ /territory/northern-california.html [R=301,L]
RewriteRule ^reps/nevada\.php$ /territory/northern-nevada.html [R=301,L]

# From the 2019 site, kept from the old file
RewriteRule ^norcal\.html$ /territory/northern-california.html [R=301,L]

# Product pages. The trailing ? drops the old query string.
RewriteCond %{QUERY_STRING} ^cat=rf$
RewriteRule ^products\.php$ /products/rf-microwave.html? [R=301,L]

RewriteCond %{QUERY_STRING} ^cat=interconnect$
RewriteRule ^products\.php$ /products/interconnect.html? [R=301,L]

RewriteCond %{QUERY_STRING} ^cat=power$
RewriteRule ^products\.php$ /products/power.html? [R=301,L]

RewriteCond %{QUERY_STRING} ^cat=emi$
RewriteRule ^products\.php$ /products/thermal-emi.html? [R=301,L]

# News items. With no replacement, they go to the news index.
RewriteRule ^news/kestrel-appointment\.php$ /news/kestrel-rf-appointment.html [R=301,L]
RewriteRule ^news/open-house-2022\.php$ /news/ [R=301,L]

# Downloads
RewriteRule ^downloads/CPT_LineCard_2024\.pdf$ /downloads/coyote-peak-line-card.pdf [R=301,L]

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

## line-card.html

[Open the file](output/line-card.html) · web page, 19 KB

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

          Tamsin Display Technology 

          Tessaly Antenna Works 

          Tolland Sensors 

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

     Interconnect & Cable

          Brandt-Loomis Connector 

         Board-to-board, mezzanine and rugged circular connectors, including MIL-DTL-38999 types.

            Brandt-Loomis connector families 

          Corvane Cable Assemblies 

         RF, high-speed and overmolded cable assemblies, built in Reno with two-week prototypes.

            Corvane assembly capabilities 

            Corvane cable configurator 

          Dunmore Flex Circuits 

         Single-layer to 12-layer flex and rigid-flex circuits with in-house assembly.

            Dunmore flex and rigid-flex 

            Dunmore flex design guide 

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

          Graylock Enclosures 

         Die-cast, polycarbonate and sheet-metal enclosures with custom machining and printing.

            Graylock enclosure finder 

            Graylock 3D models 

          Lockhart Switch & Relay 

         Sealed pushbutton, rotary and toggle switches, signal relays and contactors.

            Lockhart switch catalog 

            Lockhart relay selector 

          Tamsin Display Technology 

         Sunlight-readable TFT, OLED and bar-type display modules, touch panels and cover glass.

            Tamsin display modules 

            Tamsin datasheets 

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

     Links last checked:  October 12, 2026
```

## link\_log\_2026-10.xlsx

[Open the file](output/link_log_2026-10.xlsx) · Excel workbook, 13 KB

**Sheet: Our links**

| Page | Company or site | Link text | Old address | New address | Action | Reason |
|---|---|---|---|---|---|---|
| line-card.html | Harrow Point Microwave | Harrow Point S-parameter library | https://www.harrowpointmw.com/downloads/sparams.html | https://www.harrowpointmw.com/support/s-parameters | Changed | Old address returns 404. Principal notice of July 30: library moved to the support area. |
| line-card.html | Kestrel RF Devices | Kestrel RF Devices | http://www.kestrelrf.com/ | https://www.kestrelrf.com/ | Changed | Permanent redirect (301) to the https address. |
| line-card.html | Kestrel RF Devices | Kestrel amplifier selector | http://www.kestrelrf.com/products/amps.php | https://www.kestrelrf.com/products/amplifiers | Changed | Permanent redirect (301, two hops). Changed to the final address. |
| line-card.html | Ostrander Waveguide | Ostrander flange reference (PDF) | https://ostranderwg.com/files/flange-reference-rev-d.pdf | https://ostranderwg.com/files/flange-reference-rev-e.pdf | Changed | Rev. D still opens but is superseded. Principal notice of September 9: Rev. E corrects the WR-42 hole pattern. |
| line-card.html | Tessaly Antenna Works | Tessaly antenna selector | https://www.tessalyantenna.com/selector | https://www.tessalyantenna.com/tools/antenna-selector | Changed | Hand check of October 13: old address not found; the selector is now under the Tools menu. |
| line-card.html | Veltrane Microwave | Veltrane Microwave | https://www.veltrane.com/ | None | Removed | No longer a principal: representation ended September 30, 2026 (notice of September 24). Whole card and jump list entry removed. |
| line-card.html | Veltrane Microwave | Veltrane product finder | https://www.veltrane.com/products | None | Removed | No longer a principal: representation ended September 30, 2026 (notice of September 24). Removed with the card. |
| line-card.html | Veltrane Microwave | Veltrane outline drawings | https://www.veltrane.com/support/drawings | None | Removed | No longer a principal: representation ended September 30, 2026 (notice of September 24). Removed with the card. |
| line-card.html | Brandt-Loomis Connector | Brandt-Loomis competitor cross-reference | https://www.brandtloomis.com/xref/index.asp | None | Removed | Returns 404. Hand check of October 13: cross-reference withdrawn, no replacement. |
| line-card.html | Dunmore Flex Circuits | Dunmore flex design guide (PDF) | https://dunmoreflex.com/pdf/flex-design-guide-v4.pdf | https://dunmoreflex.com/design-guide | Changed | Old address returns 404. Principal notice of August 19: v5 is a web page and the v4 PDF is gone. "(PDF)" taken out of the link text. |
| line-card.html | Pellworth Interconnect | Pellworth Interconnect | https://www.pellworth.com/ | https://www.pellworthgroup.com/interconnect/ | Changed | Permanent redirect (301) to the Pellworth Group site. |
| line-card.html | Pellworth Interconnect | Pellworth terminal blocks | https://www.pellworth.com/terminal-blocks | https://www.pellworthgroup.com/interconnect/terminal-blocks | Changed | Permanent redirect (301) to the Pellworth Group site. |
| line-card.html | Pellworth Interconnect | Pellworth CAD models | https://www.pellworth.com/cad | https://www.pellworthgroup.com/interconnect/library/cad | Changed | Redirect drops to the Pellworth Group home page, so treated as broken. Address from principal notice of August 27. |
| line-card.html | Ashgrove Magnetics | Ashgrove Magnetics | https://www.ashgrovemag.com/ | https://www.lindholmcomponents.com/ashgrove/ | Changed | Old domain switched off. Principal notice of August 4: Ashgrove acquired by Lindholm Components. |
| line-card.html | Ashgrove Magnetics | Ashgrove inductor finder | https://www.ashgrovemag.com/finder | https://www.lindholmcomponents.com/ashgrove/inductor-finder | Changed | Old domain switched off. Principal notice of August 4. |
| line-card.html | Ashgrove Magnetics | Ashgrove datasheets | https://www.ashgrovemag.com/datasheets | https://www.lindholmcomponents.com/ashgrove/datasheets | Changed | Old domain switched off. Principal notice of August 4. |
| line-card.html | Norvick Power Conversion | Norvick Power Conversion | https://norvickpower.com/ | https://www.norvickpower.com/ | Changed | Permanent redirect (301) to the www address. |
| line-card.html | Norvick Power Conversion | Norvick AC-DC supplies | https://norvickpower.com/acdc/ | https://www.norvickpower.com/products/ac-dc | Changed | Permanent redirect (301, two hops). Changed to the final address, with the session ID (sid) taken off. |
| line-card.html | Quillon Semiconductor | Quillon SiC and GaN devices | https://www.quillonsemi.com/products/sic-gan | https://www.quillonsemi.com/products | Changed | Old address returns 404. Hand check of October 13: SiC and GaN now have separate pages, both listed on the main products page. |
| line-card.html | Ambrose Timing | Ambrose Timing | http://www.ambrosetiming.com/ | https://www.ambrosetiming.com/ | Changed | Permanent redirect (301) to the https address. |
| line-card.html | Ambrose Timing | Ambrose oscillator products | http://www.ambrosetiming.com/oscillators | https://www.ambrosetiming.com/oscillators | Changed | Permanent redirect (301) to the https address. |
| line-card.html | Ambrose Timing | Ambrose quick-turn samples | http://www.ambrosetiming.com/samples | https://www.ambrosetiming.com/samples | Changed | Permanent redirect (301) to the https address. |
| line-card.html | Ridgefield Resistor | Ridgefield cross-reference (PDF) | https://www.ridgefieldresistor.com/pdf/RR-xref-2025.pdf | https://www.ridgefieldresistor.com/pdf/RR-xref-2026.pdf | Changed | 2025 edition still opens but is superseded. Principal notice of July 16: 2026 cross-reference issued. |
| line-card.html | Stavely Capacitor | Stavely DC bias tool | https://www.stavelycap.com/tools/dcbias | https://tools.stavelycap.com/dc-bias | Changed | Permanent redirect (301) to the Stavely tools site. |
| line-card.html | Fenwick Motion | Fenwick motor sizing tool | https://www.fenwickmotion.com/sizing | None | Removed | Redirects to their home page. Hand check of October 13: tool retired in August, no replacement. |
| line-card.html | Graylock Enclosures | Graylock enclosure finder | https://graylockenclosures.com/find | https://graylockenclosures.com/enclosures | Changed | Permanent redirect (308). |
| line-card.html | Lockhart Switch &amp; Relay | Lockhart relay selector | https://www.lockhartswitch.com/relay-selector | https://www.lockhartswitch.com/relays/select | Changed | Returns 200 but shows a "not found" page. Principal notice of September 3: selector rebuilt at the new address. |
| line-card.html | Tamsin Display Technology | Tamsin Display Technology | None | https://www.tamsindisplay.com/ | Added | New principal, effective October 1, 2026. Principal notice of September 28. Card and jump list entry added. |
| line-card.html | Tamsin Display Technology | Tamsin display modules | None | https://www.tamsindisplay.com/displays | Added | New principal. Principal notice of September 28. |
| line-card.html | Tamsin Display Technology | Tamsin datasheets | None | https://www.tamsindisplay.com/support/datasheets | Added | New principal. Principal notice of September 28. |
| line-card.html | Caldbeck Thermal | Caldbeck heat sink calculator | https://www.caldbeckthermal.com/calc/heatsink.aspx | https://www.caldbeckthermal.com/tools/heat-sink-calculator | Changed | Old address returns 410 (gone). Principal notice of September 15: calculator replaced. |
| resources.html | Tessaly Antenna Works | Antenna selector, Tessaly Antenna Works | https://www.tessalyantenna.com/selector | https://www.tessalyantenna.com/tools/antenna-selector | Changed | Hand check of October 13: old address not found; the selector is now under the Tools menu. |
| resources.html | Stavely Capacitor | DC bias tool, Stavely Capacitor | https://www.stavelycap.com/tools/dcbias | https://tools.stavelycap.com/dc-bias | Changed | Permanent redirect (301) to the Stavely tools site. |
| resources.html | Caldbeck Thermal | Heat sink calculator, Caldbeck Thermal | https://www.caldbeckthermal.com/calc/heatsink.aspx | https://www.caldbeckthermal.com/tools/heat-sink-calculator | Changed | Old address returns 410 (gone). Principal notice of September 15: calculator replaced. |
| resources.html | Veltrane Microwave | Link budget calculator, Veltrane Microwave | https://www.veltrane.com/tools/link-budget | None | Removed | No longer a principal: representation ended September 30, 2026 (notice of September 24). |
| resources.html | Boardwright Tools | PCB trace width calculator, Boardwright Tools | https://boardwright-tools.com/trace-width | None | Removed | Returns 200 but the domain is for sale. Hand check of October 13: the site is gone. No replacement. |
| resources.html | Kestrel RF Devices | RF cascade calculator, Kestrel RF Devices | http://www.kestrelrf.com/tools/cascade.php | https://www.kestrelrf.com/tools/cascade | Changed | Permanent redirect (301, two hops). Changed to the final address. |
| resources.html | Harness Shop Reference | Wire gauge and ampacity table, Harness Shop Reference | https://www.harnessreference.com/awg.htm | https://www.harnessreference.com/tables/awg | Changed | Old address returns 404. Hand check of October 13: same table is at the new address. |
| resources.html | Dunmore Flex Circuits | Flex design guide (PDF), Dunmore Flex Circuits | https://dunmoreflex.com/pdf/flex-design-guide-v4.pdf | https://dunmoreflex.com/design-guide | Changed | Old address returns 404. Principal notice of August 19: v5 is a web page and the v4 PDF is gone. "(PDF)" taken out of the link text. |
| resources.html | Kestrel RF Devices | AN-22: Biasing a low-noise amplifier (PDF), Kestrel RF Devices | http://www.kestrelrf.com/appnotes/AN-22.pdf | https://www.kestrelrf.com/appnotes/AN-22.pdf | Changed | Permanent redirect (301) to the https address. |
| resources.html | Ostrander Waveguide | TN-5: Flange torque and alignment (PDF), Ostrander Waveguide | https://ostranderwg.com/files/tn5.pdf | https://ostranderwg.com/files/technotes/TN-5-flange-torque.pdf | Changed | Old address returns 404. Hand check of October 13: same tech note is in their Tech Notes folder. |
| resources.html | Veltrane Microwave | AN-31: Isolator placement in transmit chains (PDF), Veltrane Microwave | https://www.veltrane.com/appnotes/AN-31.pdf | None | Removed | No longer a principal: representation ended September 30, 2026 (notice of September 24). |
| resources.html | Pellworth Interconnect | AN-014: Derating terminal blocks (PDF), Pellworth Interconnect | https://www.pellworth.com/appnotes/PW-AN-014.pdf | https://www.pellworthgroup.com/interconnect/library/PW-AN-014.pdf | Changed | Permanent redirect (301) to the Pellworth Group site. |
| resources.html | Norvick Power Conversion | AN-9: Limiting inrush current (PDF), Norvick Power Conversion | https://norvickpower.com/pdf/AN-9.pdf | https://www.norvickpower.com/pdf/AN-9.pdf | Changed | Permanent redirect (301) to the www address. |
| resources.html | Ashgrove Magnetics | Core loss estimation (PDF), Ashgrove Magnetics | https://www.ashgrovemag.com/library/core-loss.pdf | https://www.lindholmcomponents.com/ashgrove/library/core-loss.pdf | Changed | Old domain switched off. Principal notice of August 4: app notes keep their file names under the new library folder. |
| resources.html | Ambrose Timing | Phase noise primer (PDF), Ambrose Timing | http://www.ambrosetiming.com/pdf/phase-noise-primer.pdf | https://www.ambrosetiming.com/pdf/phase-noise-primer.pdf | Changed | Permanent redirect (301) to the https address. |
| resources.html | Everline Gasket &amp; EMI | Galvanic compatibility chart (PDF), Everline Gasket &amp; EMI | https://everlinegasket.com/pdf/galvanic-chart.pdf | None | Removed | Hand check of October 13: the site is back up, but this file is not found and is not in their literature list. No replacement. |
| resources.html | Halvorsen Components | Halvorsen Components | https://www.halvorsencomponents.com/ | None | Removed | Redirects to Trident Valley. Hand check of October 13: merged into Trident Valley on September 1; entry dropped per V. Nelson. Trident Valley is already listed. |
| resources.html | Pacheco Industrial Electronics | Pacheco Industrial Electronics | http://www.pachecoindustrial.com/ | https://www.pachecoindustrial.com/ | Changed | Permanent redirect (301) to the https address. |
| resources.html | South Bay Microwave Society | South Bay Microwave Society meeting calendar | https://www.sbmicrowave.org/calendar.html | https://www.sbmicrowave.org/meetings | Changed | Old address returns 404. Hand check of October 13: calendar is now on the Meetings page. |
| resources.html | West Coast Test and Measurement Group | West Coast Test and Measurement Group | https://www.wctmg.org/ | None | Removed | Host not found. Hand check of October 13: group disbanded in June. No replacement. |
| resources.html | Power Design West | Power Design West | https://www.pdwest-show.com/ | https://www.powerdesignwest.com/ | Changed | Permanent redirect (301) to the new domain. Tracking parameters (utm) taken off. |
| resources.html | Sierra Nevada Electronics Show | Sierra Nevada Electronics Show exhibitor list | https://www.sierraelectronicsshow.com/exhibitors2025.html | https://www.sierraelectronicsshow.com/exhibitors | Changed | Old address returns 404. Hand check of October 13: one standing page now carries the current exhibitor list. |

**Sheet: Requests to other sites**

| Organization | Web contact | Their page | Address they use now | Address we want | Request | Note |
|---|---|---|---|---|---|---|
| Ambrose Timing | sales@ambrosetiming.com | https://www.ambrosetiming.com/reps | https://www.coyotepeaktech.com/norcal.html | https://www.coyotepeaktech.com/territory/northern-california.html | Change | Link reads "Coyote Peak (NorCal)". Retired address; works only through a redirect. |
| Ashgrove Magnetics | webteam@lindholmcomponents.com | https://www.lindholmcomponents.com/ashgrove/representatives | None | https://www.coyotepeaktech.com/territory/northern-california.html | Add | No link to us on their new locator page. The old one (ashgrovemag.com/reps) had one until that site was switched off. |
| Bayshore Electronic Supply | web@bayshoreelectronicsupply.com | https://www.bayshoreelectronicsupply.com/manufacturers/reps | https://www.coyotepeaktech.com/linecard.html | https://www.coyotepeaktech.com/line-card.html | Change | Link reads "Coyote Peak line card". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Brandt-Loomis Connector | channel@brandtloomis.com | https://www.brandtloomis.com/find-a-rep/california | https://www.coyotepeaktech.com/linecard.html | https://www.coyotepeaktech.com/line-card.html | Change | Link reads "Coyote Peak Technical Sales, San Jose". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Brandt-Loomis Connector | channel@brandtloomis.com | https://www.brandtloomis.com/find-a-rep/nevada | https://www.coyotepeaktech.com/reps/nevada.php | https://www.coyotepeaktech.com/territory/northern-nevada.html | Change | Link reads "Coyote Peak Technical Sales". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Caldbeck Thermal | marketing@caldbeckthermal.com | https://www.caldbeckthermal.com/sales/reps | https://www.coyotepeaktech.com/products.php?cat=emi | https://www.coyotepeaktech.com/products/thermal-emi.html | Change | Link reads "Coyote Peak Technical Sales". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Corvane Cable Assemblies | info@corvanecable.com | https://www.corvanecable.com/reps | https://www.coyotepeaktech.com/reps/nevada.php | https://www.coyotepeaktech.com/territory/northern-nevada.html | Change | Link reads "Coyote Peak Technical Sales". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Fenwick Motion | marketing@fenwickmotion.com | https://www.fenwickmotion.com/distributors-and-reps | https://www.coyotepeaktech.com/linecard.html | https://www.coyotepeaktech.com/line-card.html | Change | Link reads "Coyote Peak Tech Sales". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Kestrel RF Devices | web@kestrelrf.com | https://www.kestrelrf.com/sales/reps | https://www.coyotepeaktech.com/linecard.php | https://www.coyotepeaktech.com/line-card.html | Change | Link reads "Coyote Peak (N. Calif., N. Nevada)". Retired address; works only through a redirect. |
| Kestrel RF Devices | web@kestrelrf.com | https://www.kestrelrf.com/news/2024-rep-of-the-year | https://www.coyotepeaktech.com/news/kestrel-appointment.php | https://www.coyotepeaktech.com/news/kestrel-rf-appointment.html | Change | Link reads "Coyote Peak". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Lockhart Switch &amp; Relay | marketing@lockhartswitch.com | https://www.lockhartswitch.com/find-a-rep | https://www.coyotepeaktech.com/linecard.php | https://www.coyotepeaktech.com/line-card.html | Change | Link reads "Coyote Peak Technical Sales". Retired address; works only through a redirect. |
| Monterra Components | marketing@monterracomponents.com | https://www.monterracomponents.com/manufacturer-support | https://www.coyotepeaktech.com/rfq.php | https://www.coyotepeaktech.com/request-a-quote.html | Change | Link reads "Request a quote from Coyote Peak". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Northern California Electronics Representatives Council | office@ncerc.org | https://www.ncerc.org/board-of-directors | https://www.coyotepeaktech.com/team.php | https://www.coyotepeaktech.com/about/team.html | Change | Link reads "William Drummond". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Norvick Power Conversion | marketing@norvickpower.com | https://www.norvickpower.com/sales/north-america | https://www.coyotepeaktech.com/products.php?cat=power | https://www.coyotepeaktech.com/products/power.html | Change | Link reads "Coyote Peak Technical Sales". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. |
| Ostrander Waveguide | sales@ostranderwg.com | https://ostranderwg.com/reps | https://www.coyotepeaktech.com/reps/norcal.php | https://www.coyotepeaktech.com/territory/northern-california.html | Change | Link reads "Coyote Peak Technical Sales". Retired address; works only through a redirect. |
| Quillon Semiconductor | channel@quillonsemi.com | https://www.quillonsemi.com/support/samples | https://www.coyotepeaktech.com/samples.php | https://www.coyotepeaktech.com/request-samples.html | Change | Link reads "Coyote Peak sample desk". Retired address; works only through a redirect. |
| Ridgefield Resistor | marketing@ridgefieldresistor.com | https://www.ridgefieldresistor.com/reps/usa | None | https://www.coyotepeaktech.com/territory/northern-california.html | Add | Active principal. The October 12 report shows no link to us on their locator page. |
| Sable River Fiber | support@sableriverfiber.com | https://www.sableriverfiber.com/representatives | None | https://www.coyotepeaktech.com/territory/northern-california.html | Add | Active principal. The October 12 report shows no link to us on their locator page. Their site was too slow for the checker that day, so look at the page before writing. |
| Tamsin Display Technology | partners@tamsindisplay.com | https://www.tamsindisplay.com/sales/reps-north-america | None | https://www.coyotepeaktech.com/territory/northern-california.html | Add | New principal from October 1, 2026. No link to us on their locator page yet. |
| Trident Valley Electronics | digital@tridentvalley.com | https://www.tridentvalley.com/resources/line-cards | https://www.coyotepeaktech.com/downloads/CPT\_LineCard\_2024.pdf | https://www.coyotepeaktech.com/downloads/coyote-peak-line-card.pdf | Change | Link reads "Coyote Peak Technical Sales line card (PDF)". On October 12 it led to our "not found" page; the new redirect will catch it from October 19. Write once V. Nelson's reissued PDF is at this address. |
| Veltrane Microwave | marketing@veltrane.com | https://www.veltrane.com/representatives | https://www.coyotepeaktech.com/territory/northern-california.html | None (remove the listing) | Remove | Representation ended September 30, 2026, and they still list us. Listing reads "Coyote Peak Technical Sales". |
| Whitlow Shielding | sales@whitlowshielding.com | https://www.whitlowshielding.com/contact/reps | https://www.coyotepeaktech.com/reps/norcal.php | https://www.coyotepeaktech.com/territory/northern-california.html | Change | Link reads "Coyote Peak Technical Sales". Retired address; works only through a redirect. |

## resources.html

[Open the file](output/resources.html) · web page, 13 KB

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

         Microstrip and stripline calculator, RF Bench Notes 
         Impedance, effective permittivity and loss. 

         RF cascade calculator, Kestrel RF Devices 
         Noise figure, gain and IP3 for up to ten stages. 

         Unit conversion, NIST 
         SI and U.S. customary units. 

         Wire gauge and ampacity table, Harness Shop Reference 
         AWG sizes 36 to 4/0, bundled and free air. 

     Application Notes & Design Guides

         Flex design guide, Dunmore Flex Circuits 
         Bend radius, stiffeners, coverlay and panelization. 

         AN-107: Choosing a filter topology (PDF), Harrow Point Microwave 
         Cavity, ceramic and lumped-element trade-offs. 

         AN-22: Biasing a low-noise amplifier (PDF), Kestrel RF Devices 
         Active and resistive bias, with layouts. 

         TN-5: Flange torque and alignment (PDF), Ostrander Waveguide 
         Torque sequence for UG and CPR flanges. 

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

     Stocking Distributors

         Bayshore Electronic Supply 
         Hayward. Connectors, switches, relays and enclosures. 

         Delmas Parts & Semiconductor 
         San Jose. Semiconductors and passives, will-call counter. 

         Guadalupe River Electronics 
         Santa Clara. Power supplies, batteries and chargers. 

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

     Links last checked:  October 12, 2026
```
