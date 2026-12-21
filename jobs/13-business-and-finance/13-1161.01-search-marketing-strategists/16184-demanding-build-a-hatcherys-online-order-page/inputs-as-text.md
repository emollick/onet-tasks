# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Goldberg\_sales\_tax\_letter\_2026-04-27.pdf

[Open the file](inputs/Goldberg_sales_tax_letter_2026-04-27.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
Monique Goldberg, CPA
Suite 4, 210 West Rogers Boulevard, Skiatook, Oklahoma 74070 · 918-555-0163
27 April 2026
Mrs. Olga Hawkins
Bird Creek Poultry & Hatchery
Skiatook, Oklahoma
Re: Sales tax on live birds, 2026 season
Dear Olga,
You asked for one letter Walter can keep beside the order desk. The treatment below is the one we
have used on your returns, with the rates to charge from 1 April 2026.
What is taxed. The birds and the Marek’s vaccination, after any youth discount has come off. Postage
is shown as its own line on your orders and is not taxed.
Where. For birds you mail, the rate is the rate at the customer’s own street address. Birds handed
over at your dock are sold at your dock, wherever the customer lives, and take the rate for the
hatchery: city of Skiatook, Osage County. Birds mailed out of Oklahoma carry no tax. You are not
registered in any other state and your sales there are well under the point at which you would have to
be.
The rate. Add three figures: the State at 4.500%, the county, and the city. The city figure is charged
only when the address is inside the city limits. A good many of your customers have a town in their
mailing address and live outside it, and several towns lie in two counties, so please have the customer
tell you both things.
Permits. No tax is charged to a customer who gives you an Oklahoma agricultural exemption permit
number, or an Oklahoma sales tax permit number when the birds are bought to sell again. Write the
number on the order. A farm certificate from another state does not take the place of either. If one is
offered, charge the tax and send the customer to me.
The figures for the counties and towns you deliver to most often are on the next page. If an Oklahoma
order comes from somewhere that is not listed, please telephone me before quoting.
Sincerely,
Monique Goldberg

--- page 2 of 2 ---
Rates from 1 April 2026
State of Oklahoma: 4.500%
County
County rate
Creek
1.167%
Mayes
1.375%
Osage
1.250%
Pawnee
2.000%
Rogers
1.833%
Tulsa
0.367%
Wagoner
1.300%
Washington
1.000%
City
In the part lying in this county
City rate
Bartlesville
Washington
3.400%
Broken Arrow
Tulsa
3.550%
Broken Arrow
Wagoner
3.550%
Claremore
Rogers
3.500%
Cleveland
Pawnee
3.500%
Collinsville
Rogers
3.900%
Collinsville
Tulsa
3.900%
Coweta
Wagoner
3.900%
Owasso
Rogers
3.550%
Owasso
Tulsa
3.550%
Pawhuska
Osage
4.000%
Pryor Creek
Mayes
3.750%
Sand Springs
Osage
4.050%
Sand Springs
Tulsa
4.050%
Sapulpa
Creek
4.000%
Skiatook
Osage
4.000%
Skiatook
Tulsa
4.000%
Sperry
Tulsa
4.000%
Tulsa
Osage
3.650%
Tulsa
Tulsa
3.650%
Tulsa
Wagoner
3.650%
```

## HatchTrack\_TN-118\_order\_import.pdf

[Open the file](inputs/HatchTrack_TN-118_order_import.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
HatchTrack 3.2
Catalog export and order import
Prairie Byte Systems, Enid, Oklahoma · Technical note TN-118, revision 7 · November 2025 · Support line 580-555-
0142, weekdays 8 to 5
1. Overview
HatchTrack writes its catalog to an XML file on request (Utilities > Export Catalog) and reads orders from
XML files, one order to a file, placed in C:\HatchTrack\in. The operator presses Import to read
whatever is waiting. Orders from any source may be brought in this way if the files follow
hatchtrack_order_3.2.xsd and the rules in this note. The schema checks the shape of the file. The
rules below are checked afterward by the program.
2. The catalog export
The export is a picture of the books at the moment in its exported attribute. It is UTF-8.
Item
Meaning
Breed/@status
A is on sale. H is on hold and is not offered for any date.
Breed/@sexed
Y: sold as pullets (P), cockerels (C) or straight run (S). N: straight run only.
AlsoKnownAs
Names customers use. A name may belong to more than one breed.
Price
Price per bird. from is the quantity at which the price starts, and the price
applies to every bird on the line.
Hatch
One per hatch date. p and c are the pullets and cockerels expected, and
pBooked and cBooked those already promised. Breeds that are not sexed carry
s and sBooked. What is left to sell is expected less booked; if booked is the
larger, nothing is left. No Hatch for a date means the breed does not hatch that
day.
Kind/@mareks
Whether Marek's vaccination is offered for that kind of bird. It is ordered for a
whole line or not at all. Charge gives the price per bird.
There is no separate count for straight run in a sexed breed. Straight-run birds are boxed as hatched, so
HatchTrack books half of them against the pullets and half against the cockerels of that hatch. An odd
bird is booked as a cockerel.
3. The order file
Item
Rule
Encoding
HatchTrack stores ISO-8859-1 (Latin-1) text. The file is saved in ISO-8859-1 and
says so in its XML declaration. A character that is not in ISO-8859-1 stops the
file.

--- page 2 of 3 ---
File name
The order reference with .xml, for example BC26-0001.xml.
Ref
Unique for the season. BC26- and the four-digit sheet number for orders taken
on an order sheet. W26- and six letters or digits for orders a customer places on
the web.
ReceivedAt
Date and time the order was received at the hatchery, local time, with the offset
from UTC in force on that date.
Name1, Name2
A name longer than 30 characters breaks between words and continues in
Name2.
Delivery
POST for birds that are mailed, DOCK for birds collected from the hatchery.
Shipment
One per hatch date, earliest first. LeaveDate is the day the birds go to the post
office and DueDate the day they are due at the customer's. For DOCK orders
both are the hatch date, there are no Box elements and Postage is 0.00.
Line
One per breed and sex in the shipment.
Box, Cell
A Q box has 1 Cell, an H box 2 and an F box 4. The Birds in the cells of a
shipment add up to its lines, breed by breed and sex by sex. The packing room
prints its labels from these.
Amounts
Extended is Qty times UnitPrice. YouthDiscount and Tax are each
worked out once, for the whole order, and rounded to the nearest cent, with half
a cent rounded up. YouthDiscount is written as a positive figure and
subtracted. Total = Birds − YouthDiscount + Mareks + Postage + Tax.
TaxRate
The percentage charged, to three places: 8.000. 0.000 where no tax is
charged.
ExemptNo
The customer's permit number where an order would be taxed but for the
permit.
Payment
CARD: the Card element is required. HatchTrack keeps the number, expiry date
and security code with the order and shows them on the order screen until the
season is archived. PAYLINK: no card details in the file. The order is held,
HatchTrack sends the customer the merchant processor's own payment page by
text or e-mail, and the order is released when it is paid. CHECK: the order is held
until the operator marks the check received.
4. How files are read
Files waiting in the folder are read in order of ReceivedAt, earliest first, whatever their names. Each
order is booked against the hatch as it is read. If any line asks for more birds than are left at that point,
the whole file is rejected; HatchTrack does not part-fill an order. A rejected file books nothing.
Code
Reason
E01
Not well formed, or a character outside ISO-8859-1
E02
Does not follow the schema

--- page 3 of 3 ---
E05
Reference already used
E11
Breed on hold, not known, or not sold in that sex
E12
No hatch of that breed on that date
E14
Not enough birds left
E21
Cells do not agree with lines, or wrong number of cells for the box
E30
Amounts do not add up
HatchTrack does not check mailing dates, how full a cell is, postage or tax rates. These are for the
hatchery to get right before the file is made.
```

## Packing\_and\_mailing\_card\_2026.docx

[Open the file](inputs/Packing_and_mailing_card_2026.docx) · Word document, 37 KB

#### Packing and mailing card, 2026

Hassan Jenkins, packing room. Revised 4 May 2026. Replaces the 2025 card.

##### When orders close

A Monday hatch closes at noon on the Thursday before. A Wednesday hatch closes at noon on the Monday before. That is noon in Skiatook. We set the packing list straight after, so an order that comes in later goes to another hatch. Dock orders close at the same times.

##### When birds leave and when they get there

We hatch Mondays and Wednesdays. Mailed birds go to the Skiatook post office the afternoon they hatch. If the post office is closed that day they go the next day it is open. We do not mail on Sundays.

The due day is the day they leave plus the days for the customer’s ZIP on the Zones sheet.

A chick lives on its yolk for about 72 hours, so the due day may be no later than the third day after the hatch day. A Monday hatch must be there by Thursday, a Wednesday hatch by Saturday. If it cannot be, we do not offer that hatch to that customer.

We do not have birds sit in a closed post office. If the due day is a Sunday or a postal holiday, we do not offer that hatch to that customer, even if the next day would still be inside the 72 hours.

Everything one customer has from one hatch goes as one shipment, in as many boxes as it takes. Birds from different hatches are different shipments.

##### Cells

Every box is divided into cells that take one nest pad each. A cell holds up to 100 points of birds.

| Bird                   | Points each |
|------------------------|-------------|
| Chick, standard breeds | 4           |
| Bantam chick           | 3           |
| Guinea keet            | 3           |
| Turkey poult           | 5           |
| Duckling               | 8           |
| Gosling                | 12          |

Birds keep each other warm, so a cell can be too empty as well as too full. Every cell must have at least 60 points in it. When the cold card is out it must have at least 80.

Chicks, bantams and keets can share a cell. Ducklings and goslings can share a cell. Turkeys have cells to themselves. Any of these may ride in the same box in separate cells.

If the count will not pack, we go back to the customer. We do not add, drop or swap birds on our own account.

##### Cold card

Goes by the day the birds leave. For states marked N on the States sheet it is out through 31 May and again from 15 September. For everywhere else it is out through 30 April and again from 1 October.

##### Boxes and postage

| Box        | Cells |
|------------|-------|
| Quarter, Q | 1     |
| Half, H    | 2     |
| Full, F    | 4     |

No empty cells. A box goes out with birds in every cell or the pads slide.

Postage is by the box and the zone, on the Rates sheet. Use whatever boxes you like for a shipment. Mrs. Hawkins’s rule is that the customer is charged the lowest postage that will carry the shipment within this card, and we pack it that way.

##### Collected at the dock

Dock birds go out in the customer’s own carriers. Nothing on this card about cells, boxes, the cold card, postage or due days applies to them, and there is no minimum.

##### States

See the States sheet. If a state needs an entry permit number we must have it before the order is made up, and it goes on the box.

## Printed\_order\_form\_and\_terms\_2026.docx

[Open the file](inputs/Printed_order_form_and_terms_2026.docx) · Word document, 118 KB

(picture)

#### Order form, 2026 season

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Telephone \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Street \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Town, State, ZIP \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Oklahoma customers: County \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Inside the city limits? Yes / No

Mail to me / I will collect at the hatchery

Hatch date wanted \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Second choice \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

| How many | Breed | Pullets, cockerels or straight run | Marek’s? Y/N | Price each | Amount |
|----------|-------|------------------------------------|--------------|------------|--------|
|          |       |                                    |              |            |        |
|          |       |                                    |              |            |        |
|          |       |                                    |              |            |        |
|          |       |                                    |              |            |        |
|          |       |                                    |              |            |        |
|          |       |                                    |              |            |        |

4-H or FFA chapter (for the 5% youth discount) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Oklahoma agricultural exemption or sales tax permit no. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ State entry permit no. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Payment: Check enclosed \_\_\_ Card \_\_\_

Card no. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Expires \_\_\_\_ / \_\_\_\_ Security code (back of card) \_\_\_\_\_\_

Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Terms

**Prices.** Prices are per bird and fall at 25, 50 and 100 birds. Count birds of the same breed and sex from the same hatch. Different breeds, sexes or hatch dates are not added together.

**Youth discount.** 4-H clubs, FFA chapters and their members take 5% off the price of the birds. It does not apply to Marek’s vaccination or postage.

**Marek’s vaccination.** Offered for chickens and bantams when the order is placed. It cannot be given after the birds leave.

**Sex.** Pullets and cockerels are sexed by hand at one day old and we expect to be right nine times in ten. Straight run means as hatched. We do not promise any share of pullets.

**Live arrival.** We guarantee live arrival at your post office. Open the box in front of the clerk, and telephone us within 48 hours if there are losses. We will replace the birds or refund the price of birds lost. We do not refund postage.

**Changes and cancellation.** You may change or cancel without charge until the hatch closes. After that the birds are set aside for you and the order stands.

**Short hatches.** Hatches vary. If ours is short we will telephone you with the choice of another date, another breed or your money back.

**Your post office.** The post office will telephone when the birds arrive. Please give a number that will be answered early in the morning, and collect them the same day.

**Payment.** Orders are held until paid. Make checks payable to Bird Creek Poultry & Hatchery.

**Reaching us.** Telephone 918-555-0170, Monday to Friday, 8 to 5. Hatchery dock: 15200 Javine Hill Road, Skiatook, Oklahoma 74070.

## bird\_creek\_logo.png

[Open the file](inputs/bird_creek_logo.png) · picture, 82 KB

Picture, 900 x 300 pixels (82 KB).

## catalog\_export\_2026-05-15.xml

[Open the file](inputs/catalog_export_2026-05-15.xml) · XML, 108 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<HatchTrackCatalog xmlns="urn:hatchtrack:catalog:3" version="3.2" site="BIRDCREEK" season="2026" exported="2026-05-15T17:10:22-05:00">
  <Kinds>
    <Kind code="CH" name="Chicken" mareks="Y"/>
    <Kind code="BA" name="Bantam chicken" mareks="Y"/>
    <Kind code="GU" name="Guinea" mareks="N"/>
    <Kind code="TU" name="Turkey" mareks="N"/>
    <Kind code="DU" name="Duck" mareks="N"/>
    <Kind code="GO" name="Goose" mareks="N"/>
  </Kinds>
  <Charges><Charge code="MAREKS" per="bird" amount="0.22"/></Charges>
  <Breeds>
    <Breed code="AMERA" kind="CH" sexed="Y" status="A">
      <Name>Ameraucana (blue egg)</Name>
      <AlsoKnownAs>Easter Egger</AlsoKnownAs>
      <AlsoKnownAs>Ameraucana</AlsoKnownAs>
      <Note>Blue and green eggs. Colors vary.</Note>
      <Prices>
        <Price sex="P" from="1">5.85</Price>
        <Price sex="P" from="25">5.30</Price>
        <Price sex="P" from="50">4.95</Price>
        <Price sex="P" from="100">4.70</Price>
        <Price sex="C" from="1">3.10</Price>
        <Price sex="C" from="25">2.70</Price>
        <Price sex="C" from="50">2.45</Price>
        <Price sex="C" from="100">2.25</Price>
        <Price sex="S" from="1">4.65</Price>
        <Price sex="S" from="25">4.20</Price>
        <Price sex="S" from="50">3.95</Price>
        <Price sex="S" from="100">3.75</Price>
      </Prices>
      <Hatches>
        <Hatch date="2026-05-25" p="84" pBooked="47" c="82" cBooked="27"/>
        <Hatch date="2026-05-27" p="83" pBooked="71" c="87" cBooked="9"/>
        <Hatch date="2026-06-01" p="58" pBooked="27" c="54" cBooked="7"/>
        <Hatch date="2026-06-03" p="73" pBooked="58" c="74" cBooked="17"/>
        <Hatch date="2026-06-08" p="63" pBooked="25" c="63" cBooked="19"/>
        <Hatch date="2026-06-15" p="63" pBooked="63" c="66" cBooked="29"/>
        <Hatch date="2026-06-17" p="59" pBooked="20" c="58" cBooked="29"/>
        <Hatch date="2026-06-22" p="73" pBooked="73" c="69" cBooked="13"/>
        <Hatch date="2026-06-24" p="60" pBooked="19" c="64" cBooked="36"/>
        <Hatch date="2026-07-15" p="67" pBooked="35" c="64" cBooked="31"/>
        <Hatch date="2026-07-20" p="67" pBooked="33" c="67" cBooked="22"/>
        <Hatch date="2026-07-27" p="74" pBooked="26" c="74" cBooked="26"/>
        <Hatch date="2026-07-29" p="67" pBooked="26" c="67" cBooked="22"/>
        <Hatch date="2026-08-03" p="91" pBooked="20" c="92" cBooked="40"/>
        <Hatch date="2026-08-05" p="98" pBooked="40" c="102" cBooked="10"/>
        <Hatch date="2026-08-10" p="77" pBooked="11" c="77" cBooked="42"/>
        <Hatch date="2026-08-17" p="93" pBooked="32" c="93" cBooked="42"/>
        <Hatch date="2026-08-19" p="61" pBooked="15" c="63" cBooked="23"/>
        <Hatch date="2026-08-24" p="85" pBooked="8" c="82" cBooked="34"/>
        <Hatch date="2026-08-26" p="62" pBooked="11" c="64" cBooked="7"/>
        <Hatch date="2026-09-02" p="87" pBooked="25" c="86" cBooked="29"/>
        <Hatch date="2026-09-07" p="75" pBooked="20" c="77" cBooked="20"/>
        <Hatch date="2026-09-14" p="75" pBooked="7" c="76" cBooked="38"/>
        <Hatch date="2026-09-28" p="90" pBooked="15" c="88" cBooked="38"/>
        <Hatch date="2026-09-30" p="71" pBooked="15" c="67" cBooked="18"/>
      </Hatches>
    </Breed>
    <Breed code="BARRO" kind="CH" sexed="Y" status="A">
      <Name>Barred Plymouth Rock</Name>
      <AlsoKnownAs>Barred Rock</AlsoKnownAs>
      <Note>Brown eggs. Quiet and steady.</Note>
      <Prices>
        <Price sex="P" from="1">5.00</Price>
        <Price sex="P" from="25">4.50</Price>
        <Price sex="P" from="50">4.20</Price>
        <Price sex="P" from="100">3.95</Price>
        <Price sex="C" from="1">2.75</Price>
        <Price sex="C" from="25">2.35</Price>
        <Price sex="C" from="50">2.10</Price>
        <Price sex="C" from="100">1.90</Price>
        <Price sex="S" from="1">4.10</Price>
        <Price sex="S" from="25">3.70</Price>
        <Price sex="S" from="50">3.45</Price>
        <Price sex="S" from="100">3.25</Price>
      </Prices>
      <Hatches>
        <Hatch date="2026-05-25" p="173" pBooked="88" c="169" cBooked="58"/>
        <Hatch date="2026-05-27" p="172" pBooked="106" c="170" cBooked="50"/>
        <Hatch date="2026-06-01" p="138" pBooked="97" c="140" cBooked="52"/>
        <Hatch date="2026-06-03" p="208" pBooked="90" c="206" cBooked="110"/>
        <Hatch date="2026-06-08" p="143" pBooked="82" c="144" cBooked="40"/>
        <Hatch date="2026-06-10" p="158" pBooked="40" c="158" cBooked="70"/>
        <Hatch date="2026-06-17" p="148" pBooked="102" c="148" cBooked="39"/>
        <Hatch date="2026-06-22" p="158" pBooked="90" c="162" cBooked="96"/>
        <Hatch date="2026-06-24" p="178" pBooked="41" c="176" cBooked="80"/>
        <Hatch date="2026-06-29" p="142" pBooked="64" c="145" cBooked="80"/>
        <Hatch date="2026-07-01" p="132" pBooked="74" c="136" cBooked="43"/>
        <Hatch date="2026-07-06" p="218" pBooked="121" c="221" cBooked="48"/>
        <Hatch date="2026-07-08" p="202" pBooked="51" c="199" cBooked="101"/>
        <Hatch date="2026-07-13" p="161" pBooked="72" c="164" cBooked="66"/>
        <Hatch date="2026-07-15" p="217" pBooked="114" c="214" cBooked="44"/>
        <Hatch date="2026-07-20" p="222" pBooked="100" c="222" cBooked="62"/>
        <Hatch date="2026-07-22" p="172" pBooked="91" c="176" cBooked="44"/>
        <Hatch date="2026-07-27" p="214" pBooked="78" c="212" cBooked="98"/>
        <Hatch date="2026-07-29" p="176" pBooked="84" c="180" cBooked="94"/>
        <Hatch date="2026-08-03" p="175" pBooked="61" c="179" cBooked="69"/>
        <Hatch date="2026-08-05" p="198" pBooked="62" c="198" cBooked="59"/>
        <Hatch date="2026-08-10" p="159" pBooked="66" c="159" cBooked="70"/>
        <Hatch date="2026-08-12" p="136" pBooked="24" c="133" cBooked="37"/>
        <Hatch date="2026-08-17" p="128" pBooked="25" c="128" cBooked="38"/>
        <Hatch date="2026-08-19" p="221" pBooked="31" c="220" cBooked="53"/>
        <Hatch date="2026-08-24" p="142" pBooked="142" c="142" cBooked="38"/>
        <Hatch date="2026-08-26" p="202" pBooked="29" c="199" cBooked="90"/>
        <Hatch date="2026-08-31" p="184" pBooked="22" c="180" cBooked="74"/>
        <Hatch date="2026-09-02" p="203" pBooked="58" c="206" cBooked="107"/>
        <Hatch date="2026-09-07" p="158" pBooked="158" c="161" cBooked="33"/>
        <Hatch date="2026-09-09" p="210" pBooked="210" c="213" cBooked="58"/>
        <Hatch date="2026-09-14" p="131" pBooked="131" c="131" cBooked="59"/>
        <Hatch date="2026-09-21" p="224" pBooked="58" c="224" cBooked="37"/>
        <Hatch date="2026-09-23" p="157" pBooked="16" c="159" cBooked="23"/>
        <Hatch date="2026-09-28" p="184" pBooked="29" c="184" cBooked="48"/>
        <Hatch date="2026-09-30" p="133" pBooked="13" c="132" cBooked="48"/>
      </Hatches>
    </Breed>
    <Breed code="BBBRZ" kind="TU" sexed="N" status="A">
      <Name>Broad Breasted Bronze Poult</Name>
      <AlsoKnownAs>Bronze Turkey</AlsoKnownAs>
      <Note>Straight run only.</Note>
      <Prices>
        <Price sex="S" from="1">13.25</Price>
        <Price sex="S" from="25">12.40</Price>
        <Price sex="S" from="50">11.75</Price>
        <Price sex="S" from="100">11.10</Price>
      </Prices>
      <Hatches>
        <Hatch date="2026-05-27" s="68" sBooked="38"/>
        <Hatch date="2026-06-01" s="71" sBooked="45"/>
        <Hatch date="2026-06-03" s="74" sBooked="45"/>
        <Hatch date="2026-06-08" s="70" sBooked="37"/>
        <Hatch date="2026-06-15" s="70" sBooked="55"/>
        <Hatch date="2026-06-24" s="82" sBooked="42"/>
        <Hatch date="2026-06-29" s="62" sBooked="14"/>
        <Hatch date="2026-07-06" s="50" sBooked="20"/>
        <Hatch date="2026-07-13" s="84" sBooked="42"/>
        <Hatch date="2026-07-15" s="50" sBooked="11"/>
      </Hatches>
    </Breed>
    <Breed code="BBWHT" kind="TU" sexed="N" status="A">
      <Name>Broad Breasted White Poult</Name>
      <AlsoKnownAs>White Turkey</AlsoKnownAs>
      <Note>Straight run only.</Note>
      <Prices>
        <Price sex="S" from="1">13.25</Price>
        <Price sex="S" from="25">12.40</Price>
        <Price sex="S" from="50">11.75</Price>
        <Price sex="S" from="100">11.10</Price>
      </Prices>
      <Hatches>
        <Hatch date="2026-05-27" s="49" sBooked="41"/>
        <Hatch date="2026-06-08" s="66" sBooked="47"/>
        <Hatch date="2026-06-15" s="74" sBooked="33"/>
        <Hatch date="2026-06-22" s="73" sBooked="22"/>
        <Hatch date="2026-07-01" s="54" sBooked="31"/>
        <Hatch date="2026-07-06" s="53" sBooked="33"/>
        <Hatch date="2026-07-08" s="58" sBooked="21"/>
        <Hatch date="2026-07-13" s="55" sBooked="23"/>
        <Hatch date="2026-07-15" s="76" sBooked="42"/>
        <Hatch date="2026-07-20" s="67" sBooked="11"/>
      </Hatches>
    </Breed>
    <Breed code="BFCOC" kind="CH" sexed="Y" status="A">
      <Name>Buff Cochin</Name>
      <Note>Brown eggs. Feathered feet.</Note>
      <Prices>
        <Price sex="P" from="1">6.20</Price>
        <Price sex="P" from="25">5.65</Price>
        <Price sex="P" from="50">5.30</Price>
        <Price sex="P" from="100">5.05</Price>
        <Price sex="C" from="1">3.45</Price>
        <Price sex="C" from="25">3.05</Price>
        <Price sex="C" from="50">2.80</Price>
        <Price sex="C" from="100">2.60</Price>
        <Price sex="S" from="1">5.00</Price>
        <Price sex="S" from="25">4.55</Price>
        <Price sex="S" from="50">4.30</Price>
        <Price sex="S" from="100">4.10</Price>
      </Prices>
      <Hatches>
        <Hatch date="2026-05-25" p="60" pBooked="49" c="59" cBooked="32"/>
        <Hatch date="2026-05-27" p="84" pBooked="42" c="80" cBooked="14"/>
        <Hatch date="2026-06-08" p="63" pBooked="22" c="63" cBooked="30"/>
        <Hatch date="2026-06-15" p="68" pBooked="34" c="70" cBooked="19"/>
        <Hatch date="2026-06-22" p="73" pBooked="34" c="73" cBooked="30"/>
        <Hatch date="2026-06-24" p="61" pBooked="29" c="61" cBooked="10"/>
        <Hatch date="2026-07-01" p="83" pBooked="44" c="82" cBooked="28"/>
        <Hatch date="2026-07-08" p="89" pBooked="30" c="91" cBooked="38"/>
        <Hatch date="2026-07-13" p="66" pBooked="17" c="69" cBooked="20"/>
        <Hatch date="2026-07-15" p="83" pBooked="22" c="81" cBooked="45"/>
        <Hatch date="2026-07-20" p="61" pBooked="12" c="64" cBooked="16"/>
        <Hatch date="2026-07-22" p="86" pBooked="46" c="82" cBooked="17"/>
        <Hatch date="2026-08-05" p="76" pBooked="30" c="76" cBooked="45"/>
        <Hatch date="2026-08-17" p="75" pBooked="19" c="76" cBooked="12"/>
        <Hatch date="2026-08-26" p="99" pBooked="16" c="98" cBooked="17"/>
        <Hatch date="2026-08-31" p="85" pBooked="19" c="82" cBooked="43"/>
        <Hatch date="2026-09-02" p="64" pBooked="64" c="68" cBooked="11"/>
        <Hatch date="2026-09-07" p="84" pBooked="16" c="84" cBooked="23"/>
        <Hatch date="2026-09-14" p="83" pBooked="83" c="83" cBooked="18"/>
        <Hatch date="2026-09-21" p="79" pBooked="7" c="77" cBooked="42"/>
        <Hatch date="2026-09-23" p="71" pBooked="7" c="74" cBooked="17"/>
        <Hatch date="2026-09-28" p="69" pBooked="6" c="66" cBooked="17"/>
        <Hatch date="2026-09-30" p="86" pBooked="16" c="90" cBooked="37"/>
      </Hatches>
    </Breed>
    <Breed code="BLAND" kind="CH" sexed="Y" status="A">
      <Name>Blue Andalusian</Name>
      <Note>White eggs.</Note>
      <Prices>
        <Price sex="P" from="1">6.25</Price>
        <Price sex="P" from="25">5.70</Price>
        <Price sex="P" from="50">5.35</Price>
        <Price sex="P" from="100">5.10</Price>
        <Price sex="C" from="1">3.50</Price>
        <Price sex="C" from="25">3.10</Price>
        <Price sex="C" from="50">2.85</Price>
        <Price sex="C" from="100">2.65</Price>
        <Price sex="S" from="1">5.05</Price>
        <Price sex="S" from="25">4.60</Price>

… (the rest is in the original file)
```

## hatchtrack\_order\_3.2.xsd

[Open the file](inputs/hatchtrack_order_3.2.xsd) · XSD file, 7 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!-- HatchTrack 3.2  order import schema.  Prairie Byte Systems, Enid OK.  Rev 3.2.4, 2025-11-03 -->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns="urn:hatchtrack:order:3" targetNamespace="urn:hatchtrack:order:3" elementFormDefault="qualified">
  <xs:simpleType name="Ref"><xs:restriction base="xs:string"><xs:pattern value="BC26-[0-9]{4}|W26-[0-9A-Z]{6}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Stamp"><xs:restriction base="xs:dateTime"><xs:pattern value="[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}[+\-][0-9]{2}:[0-9]{2}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Text25"><xs:restriction base="xs:token"><xs:minLength value="1"/><xs:maxLength value="25"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Text30"><xs:restriction base="xs:token"><xs:minLength value="1"/><xs:maxLength value="30"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Text35"><xs:restriction base="xs:token"><xs:minLength value="1"/><xs:maxLength value="35"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Text120"><xs:restriction base="xs:token"><xs:maxLength value="120"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Zip"><xs:restriction base="xs:string"><xs:pattern value="[0-9]{5}(-[0-9]{4})?"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="State"><xs:restriction base="xs:string"><xs:pattern value="[A-Z]{2}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Phone"><xs:restriction base="xs:string"><xs:pattern value="[0-9]{3}-[0-9]{3}-[0-9]{4}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Money"><xs:restriction base="xs:decimal"><xs:minInclusive value="0"/><xs:pattern value="[0-9]+\.[0-9]{2}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Rate"><xs:restriction base="xs:decimal"><xs:pattern value="[0-9]{1,2}\.[0-9]{3}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="BreedCode"><xs:restriction base="xs:string"><xs:pattern value="[A-Z]{5}"/></xs:restriction></xs:simpleType>
  <xs:simpleType name="Sex"><xs:restriction base="xs:string"><xs:enumeration value="P"/><xs:enumeration value="C"/><xs:enumeration value="S"/></xs:restriction></xs:simpleType>

  <xs:element name="HatchOrder">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="Ref" type="Ref"/>
        <xs:element name="ReceivedAt" type="Stamp"/>
        <xs:element name="Channel"><xs:simpleType><xs:restriction base="xs:string"><xs:enumeration value="WEB"/><xs:enumeration value="PHONE"/><xs:enumeration value="MAIL"/><xs:enumeration value="EMAIL"/></xs:restriction></xs:simpleType></xs:element>
        <xs:element name="Customer">
          <xs:complexType><xs:sequence>
            <xs:element name="Name1" type="Text30"/>
            <xs:element name="Name2" type="Text30" minOccurs="0"/>
            <xs:element name="Street" type="Text35"/>
            <xs:element name="City" type="Text25"/>
            <xs:element name="State" type="State"/>
            <xs:element name="Zip" type="Zip"/>
            <xs:element name="Phone" type="Phone"/>
            <xs:element name="Email" type="xs:token" minOccurs="0"/>
          </xs:sequence></xs:complexType>
        </xs:element>
        <xs:element name="Delivery"><xs:simpleType><xs:restriction base="xs:string"><xs:enumeration value="POST"/><xs:enumeration value="DOCK"/></xs:restriction></xs:simpleType></xs:element>
        <xs:element name="EntryPermit" type="Text25" minOccurs="0"/>
        <xs:element name="Shipment" maxOccurs="12">
          <xs:complexType><xs:sequence>
            <xs:element name="HatchDate" type="xs:date"/>
            <xs:element name="LeaveDate" type="xs:date"/>
            <xs:element name="DueDate" type="xs:date"/>
            <xs:element name="Line" maxOccurs="60">
              <xs:complexType><xs:sequence>
                <xs:element name="Breed" type="BreedCode"/>
                <xs:element name="Sex" type="Sex"/>
                <xs:element name="Qty" type="xs:positiveInteger"/>
                <xs:element name="Mareks" type="xs:boolean"/>
                <xs:element name="UnitPrice" type="Money"/>
                <xs:element name="Extended" type="Money"/>
              </xs:sequence></xs:complexType>
            </xs:element>
            <xs:element name="Box" minOccurs="0" maxOccurs="99">
              <xs:complexType>
                <xs:sequence>
                  <xs:element name="Cell" maxOccurs="4">
                    <xs:complexType><xs:sequence>
                      <xs:element name="Birds" maxOccurs="20">
                        <xs:complexType>
                          <xs:attribute name="breed" type="BreedCode" use="required"/>
                          <xs:attribute name="sex" type="Sex" use="required"/>
                          <xs:attribute name="qty" type="xs:positiveInteger" use="required"/>
                        </xs:complexType>
                      </xs:element>
                    </xs:sequence></xs:complexType>
                  </xs:element>
                </xs:sequence>
                <xs:attribute name="size" use="required"><xs:simpleType><xs:restriction base="xs:string"><xs:enumeration value="Q"/><xs:enumeration value="H"/><xs:enumeration value="F"/></xs:restriction></xs:simpleType></xs:attribute>
              </xs:complexType>
            </xs:element>
            <xs:element name="Postage" type="Money"/>
          </xs:sequence></xs:complexType>
        </xs:element>
        <xs:element name="Totals">
          <xs:complexType><xs:sequence>
            <xs:element name="Birds" type="Money"/>
            <xs:element name="YouthDiscount" type="Money"/>
            <xs:element name="Mareks" type="Money"/>
            <xs:element name="Postage" type="Money"/>
            <xs:element name="TaxRate" type="Rate"/>
            <xs:element name="Tax" type="Money"/>
            <xs:element name="Total" type="Money"/>
          </xs:sequence></xs:complexType>
        </xs:element>
        <xs:element name="ExemptNo" type="Text25" minOccurs="0"/>
        <xs:element name="Payment">
          <xs:complexType><xs:sequence>
            <xs:element name="Method"><xs:simpleType><xs:restriction base="xs:string"><xs:enumeration value="CARD"/><xs:enumeration value="PAYLINK"/><xs:enumeration value="CHECK"/></xs:restriction></xs:simpleType></xs:element>
            <xs:element name="Card" minOccurs="0">
              <xs:complexType><xs:sequence>
                <xs:element name="Number"><xs:simpleType><xs:restriction base="xs:string"><xs:pattern value="[0-9]{13,19}"/></xs:restriction></xs:simpleType></xs:element>
                <xs:element name="Expiry"><xs:simpleType><xs:restriction base="xs:string"><xs:pattern value="(0[1-9]|1[0-2])/[0-9]{2}"/></xs:restriction></xs:simpleType></xs:element>
                <xs:element name="SecurityCode"><xs:simpleType><xs:restriction base="xs:string"><xs:pattern value="[0-9]{3,4}"/></xs:restriction></xs:simpleType></xs:element>
              </xs:sequence></xs:complexType>
            </xs:element>
          </xs:sequence></xs:complexType>
        </xs:element>
        <xs:element name="Remarks" type="Text120" minOccurs="0"/>
      </xs:sequence>
    </xs:complexType>
  </xs:element>
</xs:schema>
```

## hatchtrack\_sample\_order.xml

[Open the file](inputs/hatchtrack_sample_order.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0001</Ref>
  <ReceivedAt>2026-03-02T10:15:00-06:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Sample Customer</Name1>
    <Street>100 Example Road</Street>
    <City>Enid</City>
    <State>OK</State>
    <Zip>73701</Zip>
    <Phone>580-555-0100</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-03-11</HatchDate>
    <LeaveDate>2026-03-11</LeaveDate>
    <DueDate>2026-03-12</DueDate>
    <Line>
      <Breed>RIRED</Breed>
      <Sex>P</Sex>
      <Qty>25</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>4.00</UnitPrice>
      <Extended>100.00</Extended>
    </Line>
    <Box size="Q">
      <Cell><Birds breed="RIRED" sex="P" qty="25"/></Cell>
    </Box>
    <Postage>30.00</Postage>
  </Shipment>
  <Totals>
    <Birds>100.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>5.00</Mareks>
    <Postage>30.00</Postage>
    <TaxRate>8.000</TaxRate>
    <Tax>8.40</Tax>
    <Total>143.40</Total>
  </Totals>
  <Payment>
    <Method>CHECK</Method>
  </Payment>
  <Remarks>Vendor sample. Prices, postage and tax rate are for illustration.</Remarks>
</HatchOrder>
```

## mailing\_tables\_2026.xlsx

[Open the file](inputs/mailing_tables_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Rates**

| Live-bird postage charged per box, 2026 season |   |   |   |
|---|---|---|---|
| Set 20 April 2026, HJ / WD |   |   |   |
| Zone | Quarter box (Q) | Half box (H) | Full box (F) |
| A | 38.4 | 49.75 | 68.2 |
| B | 47.15 | 61.9 | 86.6 |
| C | 55.8 | 74.35 | 104.9 |
| D | 66.25 | 89.1 | 127.4 |

**Sheet: Zones**

| Zone and days in the mail from Skiatook, by first three digits of ZIP |   |   |   |   |
|---|---|---|---|---|
| Days are calendar days from the day the birds leave us. A blank zone means no live-bird service. |   |   |   |   |
| ZIP3 from | ZIP3 to | State | Zone | Days |
| 006 | 009 | PR |   |   |
| 010 | 027 | MA | D | 3 |
| 028 | 029 | RI | D | 3 |
| 030 | 038 | NH | D | 3 |
| 039 | 049 | ME | D | 3 |
| 050 | 054 | VT | D | 3 |
| 055 | 055 | MA | D | 3 |
| 056 | 059 | VT | D | 3 |
| 060 | 069 | CT | D | 3 |
| 070 | 089 | NJ | D | 2 |
| 100 | 119 | NY | D | 2 |
| 120 | 149 | NY | D | 3 |
| 150 | 196 | PA | C | 2 |
| 197 | 199 | DE | D | 2 |
| 200 | 200 | DC | D | 2 |
| 201 | 201 | VA | D | 2 |
| 202 | 205 | DC | D | 2 |
| 206 | 212 | MD | D | 2 |
| 214 | 219 | MD | D | 2 |
| 220 | 246 | VA | D | 2 |
| 247 | 268 | WV | C | 2 |
| 270 | 289 | NC | C | 2 |
| 290 | 299 | SC | C | 2 |
| 300 | 319 | GA | C | 2 |
| 320 | 339 | FL | D | 2 |
| 341 | 342 | FL | D | 2 |
| 344 | 349 | FL | D | 2 |
| 350 | 352 | AL | C | 2 |
| 354 | 369 | AL | C | 2 |
| 370 | 385 | TN | B | 2 |
| 386 | 397 | MS | B | 2 |
| 398 | 399 | GA | C | 2 |
| 400 | 427 | KY | C | 2 |
| 430 | 459 | OH | C | 2 |
| 460 | 479 | IN | C | 2 |
| 480 | 497 | MI | C | 2 |
| 498 | 499 | MI | D | 3 |
| 500 | 516 | IA | B | 2 |
| 520 | 528 | IA | B | 2 |
| 530 | 532 | WI | C | 2 |
| 534 | 535 | WI | C | 2 |
| 537 | 549 | WI | C | 2 |
| 550 | 551 | MN | B | 2 |
| 553 | 559 | MN | B | 2 |
| 560 | 567 | MN | C | 3 |
| 570 | 577 | SD | B | 2 |
| 580 | 588 | ND | C | 3 |
| 590 | 599 | MT | C | 3 |
| 600 | 620 | IL | B | 2 |
| 622 | 629 | IL | B | 2 |
| 630 | 631 | MO | A | 1 |
| 633 | 641 | MO | A | 1 |
| 644 | 658 | MO | A | 1 |
| 660 | 662 | KS | A | 1 |
| 664 | 679 | KS | A | 1 |
| 680 | 681 | NE | B | 2 |
| 683 | 693 | NE | B | 2 |

… (32 more rows in the original file)

**Sheet: States**

| States, as our office handles them |   |   |   |   |   |
|---|---|---|---|---|---|
| WD, last gone through 12 January 2026 |   |   |   |   |   |
| State | Name | We mail there | Northern card | Entry permit no. needed | Office note |
| AL | Alabama | Yes |   |   |   |
| AK | Alaska | No |   |   | Too long in the mail. |
| AZ | Arizona | Yes |   |   |   |
| AR | Arkansas | Yes |   |   | Good many come to the dock instead. |
| CA | California | Yes |   |   |   |
| CO | Colorado | Yes |   |   |   |
| CT | Connecticut | Yes |   |   |   |
| DE | Delaware | Yes |   |   |   |
| DC | District of Columbia | Yes |   |   |   |
| FL | Florida | Yes |   |   |   |
| GA | Georgia | Yes |   |   |   |
| HI | Hawaii | No |   |   | Too long in the mail. |
| ID | Idaho | Yes | N |   |   |
| IL | Illinois | Yes |   |   |   |
| IN | Indiana | Yes |   |   |   |
| IA | Iowa | Yes |   |   |   |
| KS | Kansas | Yes |   |   |   |
| KY | Kentucky | Yes |   |   |   |
| LA | Louisiana | Yes |   |   |   |
| ME | Maine | Yes | N |   |   |
| MD | Maryland | Yes |   |   |   |
| MA | Massachusetts | Yes |   |   |   |
| MI | Michigan | Yes | N |   |   |
| MN | Minnesota | Yes | N |   |   |
| MS | Mississippi | Yes |   |   |   |
| MO | Missouri | Yes |   |   |   |
| MT | Montana | Yes | N | Yes | Customer gets the number from the state and gives it to us with the order. |
| NE | Nebraska | Yes |   |   |   |
| NV | Nevada | Yes |   | Yes | Customer gets the number from the state and gives it to us with the order. |
| NH | New Hampshire | Yes | N |   |   |
| NJ | New Jersey | Yes |   |   |   |
| NM | New Mexico | Yes |   | Yes | Customer gets the number from the state and gives it to us with the order. |
| NY | New York | Yes |   |   |   |
| NC | North Carolina | Yes |   |   |   |
| ND | North Dakota | Yes | N |   |   |
| OH | Ohio | Yes |   |   |   |
| OK | Oklahoma | Yes |   |   |   |
| OR | Oregon | Yes |   |   |   |
| PA | Pennsylvania | Yes |   |   |   |
| PR | Puerto Rico | No |   |   | No service. |
| RI | Rhode Island | Yes |   |   |   |
| SC | South Carolina | Yes |   |   |   |
| SD | South Dakota | Yes | N |   |   |
| TN | Tennessee | Yes |   |   |   |
| TX | Texas | Yes |   |   |   |
| UT | Utah | Yes |   |   |   |
| VT | Vermont | Yes | N |   |   |
| VA | Virginia | Yes |   |   |   |
| WA | Washington | Yes |   |   |   |
| WV | West Virginia | Yes |   |   |   |
| WI | Wisconsin | Yes | N |   |   |
| WY | Wyoming | Yes | N | Yes | Customer gets the number from the state and gives it to us with the order. |

## order\_sheets\_BC26-0412\_to\_0423.pdf

[Open the file](inputs/order_sheets_BC26-0412_to_0423.pdf) · PDF, 91 KB

```
--- page 1 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0412
Received Mon 18 May 2026 9:12 a.m.
By Phone
Taken by WD
Name Abigail Contreras
Phone 918-555-0117
Street 14210 N. 177th East Ave.
Town, state, ZIP Owasso, OK 74055
Oklahoma only: county / in city limits? Rogers Co. – NOT in city
limits
Mail or collect Mail
Hatch wanted Wed. May 27
How many
Breed
Sex
Marek's
Hatch, if several
40
Buff Orpington
str. run
no
30
Barred Rock
pullets
yes
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks First order since 2022.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0413
Received Mon 18 May 2026 10:40 a.m.
By Phone
Taken by WD
Name Cañon View 4-H Poultry Club
Phone 719-555-0138
Street 1620 Elm Ave.
Town, state, ZIP Cañon City, CO 81212
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Mon. May 25
How many
Breed
Sex
Marek's
Hatch, if several
15
White Pekin ducks
str. run
no
10
Rouen ducks
str. run
no
20
Ameraucana
str. run
yes
4-H / FFA Yes – club name as
above
Permit or exemption no. —
Pay by Check
Remarks Club treasurer is mailing the check today.

--- page 2 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0414
Received Mon 18 May 2026 2:05 p.m.
By Phone
Taken by HJ
Name Ruben Hussain
Phone 207-555-0176
Street 412 Stillwater Ave.
Town, state, ZIP Bangor, ME 04401
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Mon. May 25
How many
Breed
Sex
Marek's
Hatch, if several
40
Speckled Sussex
pullets
no
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks Brooder is ready now. Any time up to about June 10 would suit him.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0415
Received Tue 19 May 2026 8:50 a.m.
By Phone
Taken by WD
Name Chickamauga Feed & Garden
Phone 706-555-0151
Street 77 Depot St.
Town, state, ZIP Ringgold, GA 30736
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Wed. June 17
How many
Breed
Sex
Marek's
Hatch, if several
25
White Rock
str. run
no
25
Delaware
pullets
yes
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks For Chick Day at the store, Sat. June 20. Wants them in the store that week, not before.

--- page 3 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0416
Received Wed 20 May 2026 9:20 a.m.
By Phone
Taken by WD
Name Boston Mountain Layers
Phone 479-555-0124
Street 2950 Mission Blvd.
Town, state, ZIP Fayetteville, AR 72701
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Mon. June 1
How many
Breed
Sex
Marek's
Hatch, if several
45
Buff Orpington
pullets
yes
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks Brooder house is empty from May 30 to June 8 and they must go in then.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0417
Received see header below
By E-mail
Taken by HJ
Name Agua Fria Egg Co-op
Phone 623-555-0190
Street 23300 W. Southern Ave.
Town, state, ZIP Buckeye, AZ 85326
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Mon. May 25
How many
Breed
Sex
Marek's
Hatch, if several
25
RIR
pullets
yes
20
Black Australorp
pullets
yes
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks Copied from the e-mail. Header reads: Date: Thu, 21 May 2026 10:25:00 -0700. Says any
hatch through June 3 would also do.

--- page 4 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0418
Received Wed 20 May 2026 11:15 a.m.
By Phone
Taken by WD
Name Elm Lake Family Farm
Phone 763-555-0109
Street 31144 Rum River Dr.
Town, state, ZIP Princeton, MN 55371
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Wed. May 27
How many
Breed
Sex
Marek's
Hatch, if several
30
White Leghorn
pullets
no
4-H / FFA —
Permit or exemption no. —
Pay by Check
Remarks Wants exactly 30, has 30 nest spaces. In no great hurry.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0419
Received Tue 19 May 2026 3:30 p.m.
By Mail
Taken by WD
Name Drover’s Feed & Seed
Phone 918-555-0182
Street 208 N. Main St.
Town, state, ZIP Sand Springs, OK 74063
Oklahoma only: county / in city limits? Tulsa Co. – in city limits
Mail or collect Mail
Hatch wanted Mon. June 1
How many
Breed
Sex
Marek's
Hatch, if several
60
Buff Orpington
str. run
no
4-H / FFA —
Permit or exemption no. Okla. sales tax permit STP-
618342, for resale
Pay by Check
Remarks Their form came in the afternoon mail. Check enclosed, amount left blank.

--- page 5 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0420
Received Wed 20 May 2026 1:45 p.m.
By Phone
Taken by WD
Name Sergio Friedman
Phone 307-555-0143
Street 1109 Big Goose Rd.
Town, state, ZIP Sheridan, WY 82801
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted First hatch that has ALL of it, one shipment
How many
Breed
Sex
Marek's
Hatch, if several
12
Bronze turkey
str. run
no
25
SLW
pullets
yes
20
Pearl guinea
str. run
no
4-H / FFA —
Permit or exemption no. Wyoming entry permit WY-
26-1187
Pay by Card
Remarks Will not take the turkeys without the others.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0421
Received Wed 20 May 2026 2:10 p.m.
By Phone
Taken by HJ
Name Chidi Maldonado
Phone 479-555-0166
Street 5518 Dawn Hill Rd.
Town, state, ZIP Siloam Springs, AR 72761
Oklahoma only: county / in city limits? n/a
Mail or collect COLLECT AT DOCK
Hatch wanted Wed. May 27
How many
Breed
Sex
Marek's
Hatch, if several
100
Cornish Cross
str. run
no
40
Red Ranger
str. run
no
30
New Hampshire Red
pullets
no
4-H / FFA —
Permit or exemption no. Arkansas farm exemption
cert. AR-F-20771
Pay by Card
Remarks Will be here by 2.

--- page 6 of 6 ---
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0422
Received Tue 19 May 2026 1:20 p.m.
By Phone
Taken by HJ
Name Flint Hills Homestead & Poultry Cooperative
Phone 316-555-0131
Street 640 SE 30th St.
Town, state, ZIP El Dorado, KS 67042
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Mon. May 25
How many
Breed
Sex
Marek's
Hatch, if several
35
Speckled Sussex
pullets
yes
4-H / FFA —
Permit or exemption no. —
Pay by Check
Remarks Give the name in full on the label.
Bird Creek Poultry & Hatchery
ORDER SHEET 2026   office clock, Central time
BC26-0423
Received Tue 19 May 2026 10:05 a.m.
By Phone
Taken by WD
Name Hill Country Heritage Flocks
Phone 830-555-0155
Street 3871 Ranch Rd. 1631
Town, state, ZIP Fredericksburg, TX 78624
Oklahoma only: county / in city limits? n/a
Mail or collect Mail
Hatch wanted Wed. June 3, then Wed. June 10
How many
Breed
Sex
Marek's
Hatch, if several
100
Cornish Cross
str. run
no
June 3
30
SLW
pullets
yes
June 3
25
Buff Brahma bantam
str. run
yes
June 3
16
Khaki Campbell ducks
str. run
no
June 3
14
Toulouse geese
str. run
no
June 10
10
Khaki Campbell ducks
str. run
no
June 10
4-H / FFA —
Permit or exemption no. —
Pay by Card
Remarks Two shipments, as dated.
```
