# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bird\_creek\_order\_page.html

[Open the file](output/bird_creek_order_page.html) · web page, 180 KB

```
Order Day-Old Chicks, Ducklings, Turkeys & Geese | Bird Creek Poultry & Hatchery, Skiatook, Oklahoma 

   Office copy  Order sheets  Customer’s view 

    Telephone  918-555-0170 
Monday to Friday, 8 to 5

  Order your 2026 birds
 Choose your birds and a hatch date. You will see the full price, with postage and tax, before you order.

  This page needs JavaScript. Please telephone 918-555-0170 to order.

   Order 

 From the order sheet

  Sheet number   Four digits. BC26- is added for you.

  Received, Central time   This time decides which hatches are still open.

  How it came  
   Phone     Mail     E-mail  
 
  Date line from the e-mail (optional)   Paste it here and the page works out Skiatook time.

   Stock counts  
 After HatchTrack has imported orders, run Utilities > Export Catalog and load the new file here. Until you do, this page counts only the orders saved on this computer.

 Load a newer catalog export   

  1. Mail or collect

  How would you like your birds?  
   Mail them to me  
   I will collect in Skiatook  

  Your ZIP code  

  State   

  2. Birds and hatch date

 We hatch on Mondays and Wednesdays. Prices fall at 25, 50 and 100 birds of the same breed and sex from the same hatch.

  Find a breed   

 Add another bird 

  3. Your name and address

  Name, farm or club   

  Street address  

  Town  

  Telephone   Give a number you will answer early in the morning. The post office calls it when the birds arrive.

  E-mail (optional)  

  Sales tax on Oklahoma mail orders

 The rate depends on your street address, not your mailing town.

   County   

  Inside the city limits?     Yes     No  

  Which city’s limits?   

  Full rate given by Ms. Goldberg, percent   This place is not in her letter. Telephone her at 918-555-0163 before quoting, then enter state, county and city added together.

  State entry permit number   

  4. Discount, permits and payment

   This order is for a 4-H club, an FFA chapter or a member (5% off the price of the birds)  
  4-H club or FFA chapter  

   Oklahoma sales tax permit   None. Charge the tax.  Oklahoma agricultural exemption permit  Oklahoma sales tax permit, birds bought to sell again   A farm certificate from another state does not take the place of an Oklahoma permit.

  Permit number  

  Payment     Card, by secure link     Check  

  Remarks (optional)    Please do not write card numbers here.

  5. Check and place your order

   I have read the  terms , including live arrival, changes and cancellation.  
 Place order 

  Terms

  Prices.  Prices are per bird and fall at 25, 50 and 100 birds. Count birds of the same breed and sex from the same hatch. Different breeds, sexes or hatch dates are not added together.

  Youth discount.  4-H clubs, FFA chapters and their members take 5% off the price of the birds. It does not apply to Marek’s vaccination or postage.

  Marek’s vaccination.  Offered for chickens and bantams when the order is placed. It cannot be given after the birds leave.

  Sex.  Pullets and cockerels are sexed by hand at one day old and we expect to be right nine times in ten. Straight run means as hatched. We do not promise any share of pullets.

  Live arrival.  We guarantee live arrival at your post office. Open the box in front of the clerk, and telephone us within 48 hours if there are losses. We will replace the birds or refund the price of birds lost. We do not refund postage.

  Changes and cancellation.  You may change or cancel without charge until the hatch closes. After that the birds are set aside for you and the order stands.  A Monday hatch closes at noon, Skiatook time, on the Thursday before. A Wednesday hatch closes at noon on the Monday before. 

  Short hatches.  Hatches vary. If ours is short we will telephone you with the choice of another date, another breed or your money back.

  Your post office.  The post office will telephone when the birds arrive. Please give a number that will be answered early in the morning, and collect them the same day.

  Payment.  Orders are held until paid. Make checks payable to Bird Creek Poultry & Hatchery.

  Reaching us.  Telephone 918-555-0170, Monday to Friday, 8 to 5. Hatchery dock: 15200 Javine Hill Road, Skiatook, Oklahoma 74070.
 
 Bird Creek Poultry & Hatchery, 15200 Javine Hill Road, Skiatook, Oklahoma 74070 
 
    $0.00  No birds yet 
 Check order
```

## hatchtrack\_import/BC26-0412.xml

[Open the file](output/hatchtrack_import/BC26-0412.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0412</Ref>
  <ReceivedAt>2026-05-18T09:12:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Abigail Contreras</Name1>
    <Street>14210 N. 177th East Ave.</Street>
    <City>Owasso</City>
    <State>OK</State>
    <Zip>74055</Zip>
    <Phone>918-555-0117</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-05-27</HatchDate>
    <LeaveDate>2026-05-27</LeaveDate>
    <DueDate>2026-05-28</DueDate>
    <Line>
      <Breed>BUFOR</Breed>
      <Sex>S</Sex>
      <Qty>40</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>3.85</UnitPrice>
      <Extended>154.00</Extended>
    </Line>
    <Line>
      <Breed>BARRO</Breed>
      <Sex>P</Sex>
      <Qty>30</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>4.50</UnitPrice>
      <Extended>135.00</Extended>
    </Line>
    <Box size="F">
      <Cell><Birds breed="BUFOR" sex="S" qty="20"/></Cell>
      <Cell><Birds breed="BUFOR" sex="S" qty="20"/></Cell>
      <Cell><Birds breed="BARRO" sex="P" qty="15"/></Cell>
      <Cell><Birds breed="BARRO" sex="P" qty="15"/></Cell>
    </Box>
    <Postage>68.20</Postage>
  </Shipment>
  <Totals>
    <Birds>289.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>6.60</Mareks>
    <Postage>68.20</Postage>
    <TaxRate>6.333</TaxRate>
    <Tax>18.72</Tax>
    <Total>382.52</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>First order since 2022.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0413.xml

[Open the file](output/hatchtrack_import/BC26-0413.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0413</Ref>
  <ReceivedAt>2026-05-18T10:40:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Ca�on View 4-H Poultry Club</Name1>
    <Street>1620 Elm Ave.</Street>
    <City>Ca�on City</City>
    <State>CO</State>
    <Zip>81212</Zip>
    <Phone>719-555-0138</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-05-25</HatchDate>
    <LeaveDate>2026-05-26</LeaveDate>
    <DueDate>2026-05-28</DueDate>
    <Line>
      <Breed>PEKIN</Breed>
      <Sex>S</Sex>
      <Qty>15</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>8.95</UnitPrice>
      <Extended>134.25</Extended>
    </Line>
    <Line>
      <Breed>ROUEN</Breed>
      <Sex>S</Sex>
      <Qty>10</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>9.15</UnitPrice>
      <Extended>91.50</Extended>
    </Line>
    <Line>
      <Breed>AMERA</Breed>
      <Sex>S</Sex>
      <Qty>20</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>4.65</UnitPrice>
      <Extended>93.00</Extended>
    </Line>
    <Box size="F">
      <Cell><Birds breed="AMERA" sex="S" qty="20"/></Cell>
      <Cell><Birds breed="PEKIN" sex="S" qty="8"/></Cell>
      <Cell><Birds breed="PEKIN" sex="S" qty="7"/><Birds breed="ROUEN" sex="S" qty="1"/></Cell>
      <Cell><Birds breed="ROUEN" sex="S" qty="9"/></Cell>
    </Box>
    <Postage>86.60</Postage>
  </Shipment>
  <Totals>
    <Birds>318.75</Birds>
    <YouthDiscount>15.94</YouthDiscount>
    <Mareks>4.40</Mareks>
    <Postage>86.60</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>393.81</Total>
  </Totals>
  <Payment>
    <Method>CHECK</Method>
  </Payment>
  <Remarks>4-H/FFA: Ca�on View 4-H Poultry Club. Club treasurer is mailing the check May 18.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0414.xml

[Open the file](output/hatchtrack_import/BC26-0414.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0414</Ref>
  <ReceivedAt>2026-05-18T14:05:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Ruben Hussain</Name1>
    <Street>412 Stillwater Ave.</Street>
    <City>Bangor</City>
    <State>ME</State>
    <Zip>04401</Zip>
    <Phone>207-555-0176</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-05-27</HatchDate>
    <LeaveDate>2026-05-27</LeaveDate>
    <DueDate>2026-05-30</DueDate>
    <Line>
      <Breed>SPSUS</Breed>
      <Sex>P</Sex>
      <Qty>40</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>5.50</UnitPrice>
      <Extended>220.00</Extended>
    </Line>
    <Box size="H">
      <Cell><Birds breed="SPSUS" sex="P" qty="20"/></Cell>
      <Cell><Birds breed="SPSUS" sex="P" qty="20"/></Cell>
    </Box>
    <Postage>89.10</Postage>
  </Shipment>
  <Totals>
    <Birds>220.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>0.00</Mareks>
    <Postage>89.10</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>309.10</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>Asked for May 25; any time up to about June 10 would suit him.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0417.xml

[Open the file](output/hatchtrack_import/BC26-0417.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0417</Ref>
  <ReceivedAt>2026-05-21T12:25:00-05:00</ReceivedAt>
  <Channel>EMAIL</Channel>
  <Customer>
    <Name1>Agua Fria Egg Co-op</Name1>
    <Street>23300 W. Southern Ave.</Street>
    <City>Buckeye</City>
    <State>AZ</State>
    <Zip>85326</Zip>
    <Phone>623-555-0190</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-05-27</HatchDate>
    <LeaveDate>2026-05-27</LeaveDate>
    <DueDate>2026-05-29</DueDate>
    <Line>
      <Breed>RIRED</Breed>
      <Sex>P</Sex>
      <Qty>25</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>4.50</UnitPrice>
      <Extended>112.50</Extended>
    </Line>
    <Line>
      <Breed>BLAUS</Breed>
      <Sex>P</Sex>
      <Qty>20</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>5.05</UnitPrice>
      <Extended>101.00</Extended>
    </Line>
    <Box size="H">
      <Cell><Birds breed="RIRED" sex="P" qty="25"/></Cell>
      <Cell><Birds breed="BLAUS" sex="P" qty="20"/></Cell>
    </Box>
    <Postage>74.35</Postage>
  </Shipment>
  <Totals>
    <Birds>213.50</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>9.90</Mareks>
    <Postage>74.35</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>297.75</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>Asked for May 25; e-mail says any hatch through June 3 would also do.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0419.xml

[Open the file](output/hatchtrack_import/BC26-0419.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0419</Ref>
  <ReceivedAt>2026-05-19T15:30:00-05:00</ReceivedAt>
  <Channel>MAIL</Channel>
  <Customer>
    <Name1>Drover's Feed &amp; Seed</Name1>
    <Street>208 N. Main St.</Street>
    <City>Sand Springs</City>
    <State>OK</State>
    <Zip>74063</Zip>
    <Phone>918-555-0182</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-06-01</HatchDate>
    <LeaveDate>2026-06-01</LeaveDate>
    <DueDate>2026-06-02</DueDate>
    <Line>
      <Breed>BUFOR</Breed>
      <Sex>S</Sex>
      <Qty>60</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>3.60</UnitPrice>
      <Extended>216.00</Extended>
    </Line>
    <Box size="F">
      <Cell><Birds breed="BUFOR" sex="S" qty="15"/></Cell>
      <Cell><Birds breed="BUFOR" sex="S" qty="15"/></Cell>
      <Cell><Birds breed="BUFOR" sex="S" qty="15"/></Cell>
      <Cell><Birds breed="BUFOR" sex="S" qty="15"/></Cell>
    </Box>
    <Postage>68.20</Postage>
  </Shipment>
  <Totals>
    <Birds>216.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>0.00</Mareks>
    <Postage>68.20</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>284.20</Total>
  </Totals>
  <ExemptNo>STP-618342</ExemptNo>
  <Payment>
    <Method>CHECK</Method>
  </Payment>
  <Remarks>Check enclosed, amount left blank.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0420.xml

[Open the file](output/hatchtrack_import/BC26-0420.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0420</Ref>
  <ReceivedAt>2026-05-20T13:45:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Sergio Friedman</Name1>
    <Street>1109 Big Goose Rd.</Street>
    <City>Sheridan</City>
    <State>WY</State>
    <Zip>82801</Zip>
    <Phone>307-555-0143</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <EntryPermit>WY-26-1187</EntryPermit>
  <Shipment>
    <HatchDate>2026-06-08</HatchDate>
    <LeaveDate>2026-06-08</LeaveDate>
    <DueDate>2026-06-10</DueDate>
    <Line>
      <Breed>BBBRZ</Breed>
      <Sex>S</Sex>
      <Qty>12</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>13.25</UnitPrice>
      <Extended>159.00</Extended>
    </Line>
    <Line>
      <Breed>SLWYA</Breed>
      <Sex>P</Sex>
      <Qty>25</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>5.40</UnitPrice>
      <Extended>135.00</Extended>
    </Line>
    <Line>
      <Breed>PRLGU</Breed>
      <Sex>S</Sex>
      <Qty>20</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>6.90</UnitPrice>
      <Extended>138.00</Extended>
    </Line>
    <Box size="H">
      <Cell><Birds breed="SLWYA" sex="P" qty="25"/></Cell>
      <Cell><Birds breed="PRLGU" sex="S" qty="20"/></Cell>
    </Box>
    <Box size="Q">
      <Cell><Birds breed="BBBRZ" sex="S" qty="12"/></Cell>
    </Box>
    <Postage>130.15</Postage>
  </Shipment>
  <Totals>
    <Birds>432.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>5.50</Mareks>
    <Postage>130.15</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>567.65</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>First hatch that has all of it, one shipment. Will not take the turkeys without the others.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0421.xml

[Open the file](output/hatchtrack_import/BC26-0421.xml) · XML, 2 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0421</Ref>
  <ReceivedAt>2026-05-20T14:10:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Chidi Maldonado</Name1>
    <Street>5518 Dawn Hill Rd.</Street>
    <City>Siloam Springs</City>
    <State>AR</State>
    <Zip>72761</Zip>
    <Phone>479-555-0166</Phone>
  </Customer>
  <Delivery>DOCK</Delivery>
  <Shipment>
    <HatchDate>2026-05-27</HatchDate>
    <LeaveDate>2026-05-27</LeaveDate>
    <DueDate>2026-05-27</DueDate>
    <Line>
      <Breed>CORNX</Breed>
      <Sex>S</Sex>
      <Qty>100</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>2.65</UnitPrice>
      <Extended>265.00</Extended>
    </Line>
    <Line>
      <Breed>REDRN</Breed>
      <Sex>S</Sex>
      <Qty>40</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>3.45</UnitPrice>
      <Extended>138.00</Extended>
    </Line>
    <Line>
      <Breed>NHRED</Breed>
      <Sex>P</Sex>
      <Qty>30</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>4.50</UnitPrice>
      <Extended>135.00</Extended>
    </Line>
    <Postage>0.00</Postage>
  </Shipment>
  <Totals>
    <Birds>538.00</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>0.00</Mareks>
    <Postage>0.00</Postage>
    <TaxRate>9.750</TaxRate>
    <Tax>52.46</Tax>
    <Total>590.46</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>Will be here by 2. Arkansas farm cert. AR-F-20771 offered; not valid here, tax charged.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0422.xml

[Open the file](output/hatchtrack_import/BC26-0422.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0422</Ref>
  <ReceivedAt>2026-05-19T13:20:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Flint Hills Homestead &amp;</Name1>
    <Name2>Poultry Cooperative</Name2>
    <Street>640 SE 30th St.</Street>
    <City>El Dorado</City>
    <State>KS</State>
    <Zip>67042</Zip>
    <Phone>316-555-0131</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-05-25</HatchDate>
    <LeaveDate>2026-05-26</LeaveDate>
    <DueDate>2026-05-27</DueDate>
    <Line>
      <Breed>SPSUS</Breed>
      <Sex>P</Sex>
      <Qty>35</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>5.50</UnitPrice>
      <Extended>192.50</Extended>
    </Line>
    <Box size="H">
      <Cell><Birds breed="SPSUS" sex="P" qty="18"/></Cell>
      <Cell><Birds breed="SPSUS" sex="P" qty="17"/></Cell>
    </Box>
    <Postage>49.75</Postage>
  </Shipment>
  <Totals>
    <Birds>192.50</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>7.70</Mareks>
    <Postage>49.75</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>249.95</Total>
  </Totals>
  <Payment>
    <Method>CHECK</Method>
  </Payment>
  <Remarks>Give the name in full on the label.</Remarks>
</HatchOrder>
```

## hatchtrack\_import/BC26-0423.xml

[Open the file](output/hatchtrack_import/BC26-0423.xml) · XML, 3 KB

```
<?xml version="1.0" encoding="ISO-8859-1"?>
<HatchOrder xmlns="urn:hatchtrack:order:3">
  <Ref>BC26-0423</Ref>
  <ReceivedAt>2026-05-19T10:05:00-05:00</ReceivedAt>
  <Channel>PHONE</Channel>
  <Customer>
    <Name1>Hill Country Heritage Flocks</Name1>
    <Street>3871 Ranch Rd. 1631</Street>
    <City>Fredericksburg</City>
    <State>TX</State>
    <Zip>78624</Zip>
    <Phone>830-555-0155</Phone>
  </Customer>
  <Delivery>POST</Delivery>
  <Shipment>
    <HatchDate>2026-06-03</HatchDate>
    <LeaveDate>2026-06-03</LeaveDate>
    <DueDate>2026-06-05</DueDate>
    <Line>
      <Breed>CORNX</Breed>
      <Sex>S</Sex>
      <Qty>100</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>2.65</UnitPrice>
      <Extended>265.00</Extended>
    </Line>
    <Line>
      <Breed>SLWYA</Breed>
      <Sex>P</Sex>
      <Qty>30</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>5.40</UnitPrice>
      <Extended>162.00</Extended>
    </Line>
    <Line>
      <Breed>BUBRB</Breed>
      <Sex>S</Sex>
      <Qty>25</Qty>
      <Mareks>true</Mareks>
      <UnitPrice>4.85</UnitPrice>
      <Extended>121.25</Extended>
    </Line>
    <Line>
      <Breed>KHAKI</Breed>
      <Sex>S</Sex>
      <Qty>16</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>9.20</UnitPrice>
      <Extended>147.20</Extended>
    </Line>
    <Box size="F">
      <Cell><Birds breed="CORNX" sex="S" qty="25"/></Cell>
      <Cell><Birds breed="CORNX" sex="S" qty="25"/></Cell>
      <Cell><Birds breed="CORNX" sex="S" qty="25"/></Cell>
      <Cell><Birds breed="CORNX" sex="S" qty="25"/></Cell>
    </Box>
    <Box size="F">
      <Cell><Birds breed="SLWYA" sex="P" qty="24"/></Cell>
      <Cell><Birds breed="SLWYA" sex="P" qty="6"/><Birds breed="BUBRB" sex="S" qty="25"/></Cell>
      <Cell><Birds breed="KHAKI" sex="S" qty="8"/></Cell>
      <Cell><Birds breed="KHAKI" sex="S" qty="8"/></Cell>
    </Box>
    <Postage>173.20</Postage>
  </Shipment>
  <Shipment>
    <HatchDate>2026-06-10</HatchDate>
    <LeaveDate>2026-06-10</LeaveDate>
    <DueDate>2026-06-12</DueDate>
    <Line>
      <Breed>TOULG</Breed>
      <Sex>S</Sex>
      <Qty>14</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>19.50</UnitPrice>
      <Extended>273.00</Extended>
    </Line>
    <Line>
      <Breed>KHAKI</Breed>
      <Sex>S</Sex>
      <Qty>10</Qty>
      <Mareks>false</Mareks>
      <UnitPrice>9.20</UnitPrice>
      <Extended>92.00</Extended>
    </Line>
    <Box size="F">
      <Cell><Birds breed="KHAKI" sex="S" qty="8"/></Cell>
      <Cell><Birds breed="TOULG" sex="S" qty="5"/></Cell>
      <Cell><Birds breed="TOULG" sex="S" qty="5"/></Cell>
      <Cell><Birds breed="TOULG" sex="S" qty="4"/><Birds breed="KHAKI" sex="S" qty="2"/></Cell>
    </Box>
    <Postage>86.60</Postage>
  </Shipment>
  <Totals>
    <Birds>1060.45</Birds>
    <YouthDiscount>0.00</YouthDiscount>
    <Mareks>12.10</Mareks>
    <Postage>259.80</Postage>
    <TaxRate>0.000</TaxRate>
    <Tax>0.00</Tax>
    <Total>1332.35</Total>
  </Totals>
  <Payment>
    <Method>PAYLINK</Method>
  </Payment>
  <Remarks>Two shipments, as dated.</Remarks>
</HatchOrder>
```

## Letter\_to\_Mrs\_Hawkins.docx

[Open the file](output/Letter_to_Mrs_Hawkins.docx) · Word document, 39 KB

**Eleventh Street Search & Web**, Tulsa · priya@eleventhstreetsearch.com

May 23, 2026

Mrs. Olga Hawkins, Bird Creek Poultry & Hatchery, 15200 Javine Hill Road, Skiatook, Oklahoma 74070

Dear Mrs. Hawkins,

The order page is ready for your office. I put all twelve sheets through it: **nine can be imported and three need a call from you.** I departed from your request in one respect: **the page does not take card numbers**, for the reason given in item 1 below.

##### Ready to import

| **Sheet** | **Customer**   | **Hatch, and due**               | **Total**       | **Note**                                                                                          |
|-----------|----------------|----------------------------------|-----------------|---------------------------------------------------------------------------------------------------|
| 0413      | Cañon View 4-H | May 25, due May 28               | \$393.81 check  | Leaves Tuesday; the post office is closed Monday.                                                 |
| 0422      | Flint Hills    | May 25, due May 27               | \$249.95 check  | Leaves Tuesday. Full name is on the label, in two lines.                                          |
| 0412      | Contreras      | May 27, due May 28               | \$382.52 card   | Rogers County tax, outside the city limits.                                                       |
| 0414      | Hussain        | May 27, due May 30               | \$309.10 card   | May 25 would arrive a day too late. He said any time to about June 10.                            |
| 0417      | Agua Fria      | May 27, due May 29               | \$297.75 card   | E-mail came at 12:25 p.m. Thursday, after closing. It accepts any hatch through June 3.           |
| 0421      | Maldonado      | May 27, at the dock              | \$590.46 card   | Includes \$52.46 tax: an Arkansas certificate does not count. Refer the customer to Ms. Goldberg. |
| 0419      | Drover’s       | June 1, due June 2               | \$284.20 check  | No tax, on their resale permit. This is the amount for the blank check.                           |
| 0423      | Hill Country   | June 3 and 10, due June 5 and 12 | \$1,332.35 card | Two shipments, packed separately.                                                                 |
| 0420      | Friedman       | June 8, due June 10              | \$567.65 card   | First hatch with everything that also packs.                                                      |

Place all nine files in C:\HatchTrack\in **together** and import before Monday’s packing. Then make a fresh catalog export and load it on the page, under Stock counts, before taking the next order. Both Monday orders are held until you mark their checks received. I worked from the May 15 export, so please tell me if other orders have been keyed since. For 0414 and 0417 I used a later date the customer had already offered; leave those files out if you would rather speak to them first.

##### Please telephone

[TABLE]

##### To decide or arrange before June 1

1.  **Card payments: please approve the payment link.** Card rules forbid keeping the security code once a card has been run, and HatchTrack keeps it all season. An order file would also leave the card details readable on a computer. The page uses HatchTrack’s own payment link instead, sent by text or e-mail. Six of these orders depend on it, four of them for May 27, so please have your card processor and Prairie Byte (580-555-0142) confirm first thing Tuesday that it is switched on. The sheets give no e-mail addresses; a customer whose telephone cannot take texts will need to give one. I also advise dropping the code from the printed form and asking Prairie Byte to erase those on file.

2.  **A way for web orders to reach you.** On a public site the file cannot travel to your office by itself. The site needs a secure address to receive it. Please tell me who hosts the site. Until that is in place, the public page says ordering is not open and asks customers to telephone.

3.  **Someone to keep the counts fresh.** Each working day someone must import the orders, make a new catalog export, and load it on the office page and the web site. Otherwise the page will sell birds you no longer have.

4.  **More tax rates.** For Oklahoma towns and counties not in Ms. Goldberg’s letter, the page stops and asks the customer to telephone. Please ask her for any others you expect.

Sincerely,

Priya Matthews
