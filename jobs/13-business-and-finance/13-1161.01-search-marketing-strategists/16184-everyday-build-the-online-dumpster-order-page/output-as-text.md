# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## dumpster-order.html

[Open the file](output/dumpster-order.html) · web page, 73 KB

```
Dumpster Rental Los Angeles | Order Online | Verdemar 

 Skip to content 

         Verdemar 
         WASTE & RECYCLING 

     (800) 555-0142 Mon–Fri 6 a.m.–6 p.m., Sat 7 a.m.–noon  

       Order a roll-off dumpster in Los Angeles

       Enter your ZIP, see your full price and pick a delivery date. It takes about three minutes.

          7 -day rental, delivery and pickup included

         Full price shown before you order, fees and all

         No card needed today. We text and email you a secure pay link

       Start my order 

          10-yard
 12 × 8 × 3.5 ft

         About 4 pickup loads. Small cleanouts, concrete and dirt.

          Pick this size  : 10-yard  

          20-yard
 22 × 8 × 4 ft

         About 8 pickup loads. Kitchen remodels, flooring, roofing.

          Pick this size  : 20-yard  

          30-yard
 22 × 8 × 6 ft

         About 12 pickup loads. Additions, whole-home cleanouts.

          Pick this size  : 30-yard  

          40-yard
 22 × 8 × 8 ft

         About 16 pickup loads. Demolition and commercial jobs.

          Pick this size  : 40-yard  

       To order, call  (800) 555-0142 . 

         Your dumpster

           Delivery ZIP code 

           What are you throwing away? 
           
              Mixed construction & demolition  Drywall, lumber, flooring, cabinets, tile   
              Household junk & bulky items  Furniture, toys, clothes, carpet   
              Green waste  Branches, leaves, grass. No dirt. 7-day rental only   
              Clean concrete, asphalt or dirt  Nothing else mixed in. 10-yard only   
              Roofing tear-off  Shingles, felt, underlayment. 10 or 20-yard   

           One material type per dumpster, please.

           Dumpster size 
           
              10-yard  12 × 8 × 3.5 ft     
              20-yard  22 × 8 × 4 ft     
              30-yard  22 × 8 × 6 ft     
              40-yard  22 × 8 × 8 ft     

           Where should we put it? 
           
              On private property (driveway, lot or yard)   
              On the street (we get the city permit)  Permits take 5 working days.   

           Delivery date 

           How many days do you need it? 

           Promo code (optional) 

         Your price

         Pick what you're throwing away, a size and where it goes to see your full price.

         Your details

           First name 

           Last name 

           Company (optional) 

           Mobile phone 
           
           Dispatch texts you when the driver is on the way.

           Email 

           Street address 

           Unit or line 2 (optional) 

           Placement notes (optional) 
            
           Gate codes, which side of the driveway, anything the driver should know.

             I won't put hazardous waste, paint, batteries, tires, electronics, appliances with refrigerant, or treated wood in the dumpster.  See the full list  (opens in a new tab)    

             I agree to the  roll-off terms  (opens in a new tab)  . I understand that extra weight ($ 98  a ton) and blocked-access trips ($ 175 ) are billed separately if they happen.  

          Your total   

         Place my order 
         Nothing is charged today.

      Your total     See details 

       Questions

       What size do I need?

       Most remodels fit in a 20-yard. If you're between sizes, go up one. It costs less than a second dumpster.

       How fast can you deliver?

       Order by 2 p.m. on a weekday and we can usually deliver the next weekday. Street placement takes at least 5 working days because the city has to issue a permit.

       What if I go over the weight limit?

       We weigh every load. Each size comes with a set number of tons, shown when you pick it. Anything over is $ 98  a ton, billed after pickup.

       Can I keep it longer than  7  days?

       Yes, up to  28  days for most materials at $ 18  a day. Green waste has to go back after 7 days.

       Do I need to be home?

       No. Leave the spot clear and tell us where you want it in the placement notes.

       Dispatch confirms by text and email within one working day, with a secure link to pay. Need to change something? Call  (800) 555-0142  and have your order number handy.

         Test mode: order XML

         Download  Copy   

        Roll-off terms 

        Prohibited items 

        Privacy 

        Your Privacy Choices 

        Accessibility 

     Verdemar Waste & Recycling, Southern California Region, Los Angeles, CA

     © 2026 Verdemar Waste & Recycling, Inc.
```

## T-01.xml

[Open the file](output/T-01.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<RollOffOrder xmlns="urn:verdemar:rolloff-order:2.3" schemaVersion="2.3">
  <Header>
    <WebOrderRef>W260428-2T90T</WebOrderRef>
    <PlacedAt>2026-04-28T10:05:00-07:00</PlacedAt>
    <Channel>WEB</Channel>
    <Environment>TEST</Environment>
  </Header>
  <Customer type="RES">
    <FirstName>Curtis</FirstName>
    <LastName>Hunter</LastName>
    <Phone>+12135550143</Phone>
    <Email>curtis.hunter@example.com</Email>
  </Customer>
  <ServiceSite>
    <Address1>1418 Lemoyne St</Address1>
    <City>Los Angeles</City>
    <State>CA</State>
    <Zip>90026</Zip>
    <Zone>A</Zone>
    <Placement>PRIVATE</Placement>
    <PlacementNotes>Driveway, left side. Please keep clear of the garage door.</PlacementNotes>
  </ServiceSite>
  <Container>
    <RateCode>A20-MCD</RateCode>
    <SizeYd>20</SizeYd>
    <Material>MCD</Material>
    <IncludedTons>3.0</IncludedTons>
  </Container>
  <Schedule>
    <DeliveryDate>2026-04-29</DeliveryDate>
    <RentalDays>7</RentalDays>
    <PickupDate>2026-05-06</PickupDate>
  </Schedule>
  <Charges currency="USD">
    <Line code="HAUL">645.00</Line>
    <Line code="PROMO" ref="WEB40">-40.00</Line>
    <Line code="FEF">72.60</Line>
    <Total>677.60</Total>
  </Charges>
  <Acknowledgements>
    <ProhibitedItems>true</ProhibitedItems>
    <Terms>true</Terms>
  </Acknowledgements>
  <Attribution>
    <ClickId type="gclid">Cj0KCQjwUAT01testclickRO0428</ClickId>
    <UtmSource>google</UtmSource>
    <UtmMedium>cpc</UtmMedium>
    <UtmCampaign>LA_Dumpster_Rental_Core</UtmCampaign>
    <LandingPage>/dumpster-rental/los-angeles/order/</LandingPage>
  </Attribution>
</RollOffOrder>
```

## T-02.xml

[Open the file](output/T-02.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<RollOffOrder xmlns="urn:verdemar:rolloff-order:2.3" schemaVersion="2.3">
  <Header>
    <WebOrderRef>W260428-R9ZRX</WebOrderRef>
    <PlacedAt>2026-04-28T13:40:00-07:00</PlacedAt>
    <Channel>WEB</Channel>
    <Environment>TEST</Environment>
  </Header>
  <Customer type="RES">
    <FirstName>Leticia</FirstName>
    <LastName>Cook</LastName>
    <Phone>+16265550118</Phone>
    <Email>lcook@example.com</Email>
  </Customer>
  <ServiceSite>
    <Address1>965 N Hill Ave</Address1>
    <Address2>Rear unit</Address2>
    <City>Pasadena</City>
    <State>CA</State>
    <Zip>91104</Zip>
    <Zone>C</Zone>
    <Placement>PRIVATE</Placement>
  </ServiceSite>
  <Container>
    <RateCode>C10-INERT</RateCode>
    <SizeYd>10</SizeYd>
    <Material>INERT</Material>
    <IncludedTons>10.0</IncludedTons>
  </Container>
  <Schedule>
    <DeliveryDate>2026-04-30</DeliveryDate>
    <RentalDays>7</RentalDays>
    <PickupDate>2026-05-07</PickupDate>
  </Schedule>
  <Charges currency="USD">
    <Line code="HAUL">585.00</Line>
    <Line code="FEF">70.20</Line>
    <Total>655.20</Total>
  </Charges>
  <Acknowledgements>
    <ProhibitedItems>true</ProhibitedItems>
    <Terms>true</Terms>
  </Acknowledgements>
  <Attribution>
    <LandingPage>/dumpster-rental/los-angeles/order/</LandingPage>
  </Attribution>
</RollOffOrder>
```

## T-03.xml

[Open the file](output/T-03.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<RollOffOrder xmlns="urn:verdemar:rolloff-order:2.3" schemaVersion="2.3">
  <Header>
    <WebOrderRef>W260430-2G25U</WebOrderRef>
    <PlacedAt>2026-04-30T15:30:00-07:00</PlacedAt>
    <Channel>WEB</Channel>
    <Environment>TEST</Environment>
  </Header>
  <Customer type="COM">
    <FirstName>Carl</FirstName>
    <LastName>Ryan</LastName>
    <Company>Ryan Kitchen &amp; Bath</Company>
    <Phone>+18185550176</Phone>
    <Email>carl@ryankb.example.com</Email>
  </Customer>
  <ServiceSite>
    <Address1>4632 Murietta Ave</Address1>
    <City>Sherman Oaks</City>
    <State>CA</State>
    <Zip>91423</Zip>
    <Zone>B</Zone>
    <Placement>STREET</Placement>
    <PlacementNotes>In front of the house, not across the driveway of #4628</PlacementNotes>
  </ServiceSite>
  <Container>
    <RateCode>B30-MCD</RateCode>
    <SizeYd>30</SizeYd>
    <Material>MCD</Material>
    <IncludedTons>4.0</IncludedTons>
  </Container>
  <Schedule>
    <DeliveryDate>2026-05-08</DeliveryDate>
    <RentalDays>14</RentalDays>
    <PickupDate>2026-05-22</PickupDate>
  </Schedule>
  <Charges currency="USD">
    <Line code="HAUL">725.00</Line>
    <Line code="PROMO" ref="WEB40">-40.00</Line>
    <Line code="XDAY" qty="7">126.00</Line>
    <Line code="FEF">97.32</Line>
    <Line code="PERMIT">137.00</Line>
    <Total>1045.32</Total>
  </Charges>
  <Acknowledgements>
    <ProhibitedItems>true</ProhibitedItems>
    <Terms>true</Terms>
  </Acknowledgements>
  <Attribution>
    <ClickId type="msclkid">uat03b7d1e5f4c0a92d6</ClickId>
    <UtmSource>bing</UtmSource>
    <UtmMedium>cpc</UtmMedium>
    <UtmCampaign>LA_Dumpster_Rental_Core</UtmCampaign>
    <LandingPage>/dumpster-rental/los-angeles/order/</LandingPage>
  </Attribution>
</RollOffOrder>
```

## T-04.xml

[Open the file](output/T-04.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<RollOffOrder xmlns="urn:verdemar:rolloff-order:2.3" schemaVersion="2.3">
  <Header>
    <WebOrderRef>W260522-5R4S4</WebOrderRef>
    <PlacedAt>2026-05-22T14:20:00-07:00</PlacedAt>
    <Channel>WEB</Channel>
    <Environment>TEST</Environment>
  </Header>
  <Customer type="COM">
    <FirstName>Liam</FirstName>
    <LastName>Reid</LastName>
    <Company>Reid &amp; Sons Roofing</Company>
    <Phone>+15625550191</Phone>
    <Email>office@reidroofing.example.com</Email>
  </Customer>
  <ServiceSite>
    <Address1>3847 Gundry Ave</Address1>
    <City>Long Beach</City>
    <State>CA</State>
    <Zip>90807</Zip>
    <Zone>D</Zone>
    <Placement>PRIVATE</Placement>
    <PlacementNotes>Alley access off 38th St</PlacementNotes>
  </ServiceSite>
  <Container>
    <RateCode>D20-ROOF</RateCode>
    <SizeYd>20</SizeYd>
    <Material>ROOF</Material>
    <IncludedTons>5.0</IncludedTons>
  </Container>
  <Schedule>
    <DeliveryDate>2026-05-27</DeliveryDate>
    <RentalDays>10</RentalDays>
    <PickupDate>2026-06-08</PickupDate>
  </Schedule>
  <Charges currency="USD">
    <Line code="HAUL">639.00</Line>
    <Line code="PROMO" ref="WEB40">-40.00</Line>
    <Line code="XDAY" qty="3">54.00</Line>
    <Line code="FEF">78.36</Line>
    <Total>731.36</Total>
  </Charges>
  <Acknowledgements>
    <ProhibitedItems>true</ProhibitedItems>
    <Terms>true</Terms>
  </Acknowledgements>
  <Attribution>
    <ClickId type="gclid">Cj0KCQjwUAT04testclickRO0522</ClickId>
    <UtmSource>google</UtmSource>
    <UtmMedium>cpc</UtmMedium>
    <UtmCampaign>LA_Roofing_Dumpster</UtmCampaign>
    <LandingPage>/dumpster-rental/los-angeles/order/</LandingPage>
  </Attribution>
</RollOffOrder>
```

## T-05.xml

[Open the file](output/T-05.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<RollOffOrder xmlns="urn:verdemar:rolloff-order:2.3" schemaVersion="2.3">
  <Header>
    <WebOrderRef>W260602-J8Q1M</WebOrderRef>
    <PlacedAt>2026-06-02T09:15:00-07:00</PlacedAt>
    <Channel>WEB</Channel>
    <Environment>TEST</Environment>
  </Header>
  <Customer type="RES">
    <FirstName>Leticia</FirstName>
    <LastName>Cook</LastName>
    <Phone>+16265550118</Phone>
    <Email>lcook@example.com</Email>
  </Customer>
  <ServiceSite>
    <Address1>17030 Chatsworth St</Address1>
    <City>Granada Hills</City>
    <State>CA</State>
    <Zip>91344</Zip>
    <Zone>B</Zone>
    <Placement>PRIVATE</Placement>
  </ServiceSite>
  <Container>
    <RateCode>B20-GRN</RateCode>
    <SizeYd>20</SizeYd>
    <Material>GRN</Material>
    <IncludedTons>3.0</IncludedTons>
  </Container>
  <Schedule>
    <DeliveryDate>2026-06-06</DeliveryDate>
    <RentalDays>7</RentalDays>
    <PickupDate>2026-06-13</PickupDate>
  </Schedule>
  <Charges currency="USD">
    <Line code="HAUL">559.00</Line>
    <Line code="FEF">67.08</Line>
    <Total>626.08</Total>
  </Charges>
  <Acknowledgements>
    <ProhibitedItems>true</ProhibitedItems>
    <Terms>true</Terms>
  </Acknowledgements>
  <Attribution>
    <ClickId type="gclid">Cj0KCQjwUAT05testclickRO0602</ClickId>
    <UtmSource>google</UtmSource>
    <UtmMedium>cpc</UtmMedium>
    <UtmCampaign>LA_Green_Waste</UtmCampaign>
    <LandingPage>/dumpster-rental/los-angeles/order/</LandingPage>
  </Attribution>
</RollOffOrder>
```
