# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Online\_Move-In\_Sequence\_Diagrams\_SD-14\_to\_SD-16\_v0.1.drawio

[Open the file](output/Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.drawio) · DRAWIO file, 173 KB

```
<mxfile host="app.diagrams.net" type="device">
<diagram id="pg1" name="SD-14 sheet 1 of 3"><mxGraphModel dx="1400" dy="900" grid="0" gridSize="5" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1700" pageHeight="1100" background="#ffffff" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="border" value="" style="html=1;fontFamily=Helvetica;fontColor=#111111;fillColor=none;strokeColor=#333333;strokeWidth=1.5;pointerEvents=0;" vertex="1" parent="1"><mxGeometry x="42" y="42" width="1616" height="1016" as="geometry"/></mxCell>
<mxCell id="title" value="SD-14&amp;nbsp; Hold and verify" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=20;fontStyle=1;align=left;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="49" width="700" height="26" as="geometry"/></mxCell>
<mxCell id="subtitle" value="Blackland Self Storage, Digital. Online move-in. Sheet 1: hold the unit and take the renter's details (S1 to S2a)" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=0;align=left;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="78" width="900" height="17" as="geometry"/></mxCell>
<mxCell id="tb0" value="Version&lt;br&gt;&lt;b&gt;0.1&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1018" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb1" value="Date&lt;br&gt;&lt;b&gt;21 Oct 2026&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1146" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb2" value="Drawn by&lt;br&gt;&lt;b&gt;D. Delgado&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1274" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb3" value="Status&lt;br&gt;&lt;b&gt;Draft&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1402" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb4" value="Sheet&lt;br&gt;&lt;b&gt;1 of 3&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1530" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tbline" value="" style="endArrow=none;html=1;strokeColor=#333333;strokeWidth=1.5;" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="42" y="104" as="sourcePoint"/><mxPoint x="1658" y="104" as="targetPoint"/></mxGeometry></mxCell>
<mxCell id="noteline" value="" style="endArrow=none;html=1;strokeColor=#333333;strokeWidth=1;" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="42" y="968" as="sourcePoint"/><mxPoint x="1658" y="968" as="targetPoint"/></mxGeometry></mxCell>
<mxCell id="noteslabel" value="Notes" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="976" width="44" height="16" as="geometry"/></mxCell>
<mxCell id="notes" value="The hold is 30 minutes from message 3. The countdown on screen runs from holdExpiresAt and shows from S2 to S5.&lt;br&gt;Do not rent: the browser gets message 18 and nothing else. The match result and the reason stay on our side, and S2a does not say why.&lt;br&gt;S1a: picking another size is a new rental with a new hold.&lt;br&gt;Change log: v0.1 21 Oct 2026 first issue for review." style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=0;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="104" y="976" width="722" height="76" as="geometry"/></mxCell>
<mxCell id="openlabel" value="Open" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="858" y="976" width="44" height="16" as="geometry"/></mxCell>
<mxCell id="open" value="&lt;b&gt;1.&lt;/b&gt; Message 2 needs moveInDate, but the v4 wireframes have nowhere to enter it. Drawn as move-in today. Maxine to confirm, or S1 needs a date field.&lt;br&gt;&lt;b&gt;2.&lt;/b&gt; If nothing else is free at the store, alternatives[] in message 7 is empty. S1a has no version for that. Dylan to add one." style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=0;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="906" y="976" width="722" height="76" as="geometry"/></mxCell>
<mxCell id="L_R" value="Renter" style="shape=umlLifeline;participant=umlActor;perimeter=lifelinePerimeter;size=34;verticalAlign=top;spacingTop=32;spacing=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;labelBackgroundColor=#ffffff;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#FFFFFF;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="119" y="118" width="22" height="840" as="geometry"/></mxCell>
<mxCell id="L_B" value="&lt;b&gt;Browser&lt;/b&gt;&lt;br&gt;Rental site" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#DCE9F5;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="398" y="118" width="144" height="840" as="geometry"/></mxCell>
<mxCell id="L_A" value="&lt;b&gt;Rental API&lt;/b&gt;" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#DCE9F5;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="778" y="118" width="144" height="840" as="geometry"/></mxCell>
<mxCell id="L_U" value="&lt;b&gt;UnitLedger&lt;/b&gt;&lt;br&gt;Property management" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#E4E4E4;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1158" y="118" width="144" height="840" as="geometry"/></mxCell>
<mxCell id="L_V" value="&lt;b&gt;VeriTally&lt;/b&gt;&lt;br&gt;ID check" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#E4E4E4;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1483" y="118" width="144" height="840" as="geometry"/></mxCell>
<mxCell id="f3" value="break" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="56" y="298" width="1588" height="202" as="geometry"/></mxCell>
<mxCell id="f7" value="break" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="56" y="711" width="1588" height="180" as="geometry"/></mxCell>
<mxCell id="s2" value="S1 Choose a unit" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="412.969" y="179" width="114.062" height="23" as="geometry"/></mxCell>
<mxCell id="m1" value="1. Taps Rent now" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_R" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="230"/></Array></mxGeometry></mxCell>
<mxCell id="m2" value="2. POST /rentals" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="258"/></Array></mxGeometry></mxCell>
<mxCell id="m3" value="3. POST /holds (minutes = 30)" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="286"/></Array></mxGeometry></mxCell>
<mxCell id="m4" value="4. 409 none_available" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="346"/></Array></mxGeometry></mxCell>
<mxCell id="m5" value="5. GET /facilities/{id}/availability" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="374"/></Array></mxGeometry></mxCell>
<mxCell id="m6" value="6. 200 unitTypes[]" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="402"/></Array></mxGeometry></mxCell>
<mxCell id="m7" value="7. 409 no_units, alternatives[]" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="430"/></Array></mxGeometry></mxCell>
<mxCell id="s4" value="S1a Just sold out" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="412.972" y="437" width="114.057" height="23" as="geometry"/></mxCell>
<mxCell id="m8" value="8. Taps Rent now on another size. Back to 2" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_R" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="488"/></Array></mxGeometry></mxCell>
<mxCell id="m9" value="9. 201 holdId, unitNo, expiresAt" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="529"/></Array></mxGeometry></mxCell>
<mxCell id="m10" value="10. 201 rentalId, unitNo, holdExpiresAt" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="557"/></Array></mxGeometry></mxCell>
<mxCell id="s5" value="S2 Your details" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="418.31" y="564" width="103.381" height="23" as="geometry"/></mxCell>
<mxCell id="s6" value="From here on the hold can run out at any time: see SD-15, messages 31 to 38" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFFFFF;strokeColor=#777777;dashed=1;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="535.69" y="564" width="432.896" height="23" as="geometry"/></mxCell>
<mxCell id="m11" value="11. Fills in details, taps Continue" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_R" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="615"/></Array></mxGeometry></mxCell>
<mxCell id="m12" value="12. PUT /rentals/{id}/renter" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="643"/></Array></mxGeometry></mxCell>
<mxCell id="m13" value="13. GET /tenants (mobile, email)" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="671"/></Array></mxGeometry></mxCell>
<mxCell id="m14" value="14. 200 match, tenantId" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="699"/></Array></mxGeometry></mxCell>
<mxCell id="m15" value="15. DELETE /holds/{id}" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="759"/></Array></mxGeometry></mxCell>
<mxCell id="m16" value="16. 204" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="787"/></Array></mxGeometry></mxCell>
<mxCell id="m17" value="17. status = cannot_rent" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=6;align=left;verticalAlign=middle;spacingLeft=5;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="876" y="802"/><mxPoint x="876" y="817"/></Array></mxGeometry></mxCell>
<mxCell id="m18" value="18. 403 cannot_rent_online" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="849"/></Array></mxGeometry></mxCell>
<mxCell id="s8" value="S2a Finish by phone" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="404.297" y="856" width="131.406" height="23" as="geometry"/></mxCell>
<mxCell id="k9" value="Continues on sheet 2" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=2;align=center;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="1"><mxGeometry x="144" y="904" width="124" height="20" as="geometry"/></mxCell>
<mxCell id="f3g0" value="[size has just sold out]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f3"><mxGeometry x="58" y="3" width="135.346" height="16" as="geometry"/></mxCell>
<mxCell id="f7g0" value="[match = do_not_rent]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f7"><mxGeometry x="58" y="3" width="132.346" height="16" as="geometry"/></mxCell>
</root></mxGraphModel></diagram>
<diagram id="pg2" name="SD-14 sheet 2 of 3"><mxGraphModel dx="1400" dy="900" grid="0" gridSize="5" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1700" pageHeight="1100" background="#ffffff" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="border" value="" style="html=1;fontFamily=Helvetica;fontColor=#111111;fillColor=none;strokeColor=#333333;strokeWidth=1.5;pointerEvents=0;" vertex="1" parent="1"><mxGeometry x="42" y="42" width="1616" height="1016" as="geometry"/></mxCell>
<mxCell id="title" value="SD-14&amp;nbsp; Hold and verify" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=20;fontStyle=1;align=left;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="49" width="700" height="26" as="geometry"/></mxCell>
<mxCell id="subtitle" value="Blackland Self Storage, Digital. Online move-in. Sheet 2: tenant record and ID check attempts (S3 to S3b)" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=0;align=left;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="78" width="900" height="17" as="geometry"/></mxCell>
<mxCell id="tb0" value="Version&lt;br&gt;&lt;b&gt;0.1&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1018" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb1" value="Date&lt;br&gt;&lt;b&gt;21 Oct 2026&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1146" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb2" value="Drawn by&lt;br&gt;&lt;b&gt;D. Delgado&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1274" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb3" value="Status&lt;br&gt;&lt;b&gt;Draft&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1402" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tb4" value="Sheet&lt;br&gt;&lt;b&gt;2 of 3&lt;/b&gt;" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=left;verticalAlign=middle;spacingLeft=8;whiteSpace=wrap;fillColor=none;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1530" y="42" width="128" height="62" as="geometry"/></mxCell>
<mxCell id="tbline" value="" style="endArrow=none;html=1;strokeColor=#333333;strokeWidth=1.5;" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="42" y="104" as="sourcePoint"/><mxPoint x="1658" y="104" as="targetPoint"/></mxGeometry></mxCell>
<mxCell id="noteline" value="" style="endArrow=none;html=1;strokeColor=#333333;strokeWidth=1;" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="42" y="982.4" as="sourcePoint"/><mxPoint x="1658" y="982.4" as="targetPoint"/></mxGeometry></mxCell>
<mxCell id="noteslabel" value="Notes" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="56" y="990.4" width="44" height="16" as="geometry"/></mxCell>
<mxCell id="notes" value="Everyone does the ID check, new or returning.&lt;br&gt;A returning tenant in good standing keeps the same tenantId. Message 21 refreshes address, text consent and active duty.&lt;br&gt;ID images go from the browser straight to VeriTally, never through us. Unreadable attempts do not extend the hold.&lt;br&gt;Message 30 only means the renter has finished with the camera. The result is message 33, usually 5 to 20 s later, while the browser is polling." style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=0;align=left;verticalAlign=top;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="104" y="990.4" width="1524" height="61.6" as="geometry"/></mxCell>
<mxCell id="L_R" value="Renter" style="shape=umlLifeline;participant=umlActor;perimeter=lifelinePerimeter;size=34;verticalAlign=top;spacingTop=32;spacing=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;labelBackgroundColor=#ffffff;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#FFFFFF;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="119" y="118" width="22" height="854.4" as="geometry"/></mxCell>
<mxCell id="L_B" value="&lt;b&gt;Browser&lt;/b&gt;&lt;br&gt;Rental site" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#DCE9F5;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="398" y="118" width="144" height="854.4" as="geometry"/></mxCell>
<mxCell id="L_A" value="&lt;b&gt;Rental API&lt;/b&gt;" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#DCE9F5;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="778" y="118" width="144" height="854.4" as="geometry"/></mxCell>
<mxCell id="L_U" value="&lt;b&gt;UnitLedger&lt;/b&gt;&lt;br&gt;Property management" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#E4E4E4;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1158" y="118" width="144" height="854.4" as="geometry"/></mxCell>
<mxCell id="L_V" value="&lt;b&gt;VeriTally&lt;/b&gt;&lt;br&gt;ID check" style="shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;size=46;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;container=0;collapsible=0;recursiveResize=0;outlineConnect=0;fillColor=#E4E4E4;strokeColor=#333333;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="1483" y="118" width="144" height="854.4" as="geometry"/></mxCell>
<mxCell id="f2" value="alt" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="56" y="184" width="1588" height="156" as="geometry"/></mxCell>
<mxCell id="f3" value="loop" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="56" y="376" width="1588" height="545" as="geometry"/></mxCell>
<mxCell id="f6" value="loop" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="72" y="629" width="1556" height="78" as="geometry"/></mxCell>
<mxCell id="f7" value="opt" style="shape=umlFrame;whiteSpace=wrap;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;width=48;height=20;fillColor=#E3E7EB;strokeColor=#333333;strokeWidth=1;pointerEvents=0;recursiveResize=0;" vertex="1" parent="1"><mxGeometry x="72" y="743" width="1556" height="165" as="geometry"/></mxCell>
<mxCell id="m19" value="19. POST /tenants" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="227"/></Array></mxGeometry></mxCell>
<mxCell id="m20" value="20. 201 tenantId" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="250"/></Array></mxGeometry></mxCell>
<mxCell id="m21" value="21. PATCH /tenants/{id}" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_U"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="305"/></Array></mxGeometry></mxCell>
<mxCell id="m22" value="22. 200" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_U" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1040" y="328"/></Array></mxGeometry></mxCell>
<mxCell id="m23" value="23. 200 nextStep = id_check" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="364"/></Array></mxGeometry></mxCell>
<mxCell id="m24" value="24. POST /rentals/{id}/id-check" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="419"/></Array></mxGeometry></mxCell>
<mxCell id="m25" value="25. POST /sessions (reference = rentalId)" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_V"><mxGeometry x="-0.4610" relative="1" as="geometry"><Array as="points"><mxPoint x="1202.5" y="442"/></Array></mxGeometry></mxCell>
<mxCell id="m26" value="26. 201 sessionId, captureUrl" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_V" target="L_A"><mxGeometry x="-0.5390" relative="1" as="geometry"><Array as="points"><mxPoint x="1202.5" y="465"/></Array></mxGeometry></mxCell>
<mxCell id="m27" value="27. 201 captureUrl, attemptNo" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="488"/></Array></mxGeometry></mxCell>
<mxCell id="s4" value="S3 Check your ID" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="411.981" y="495" width="116.037" height="23" as="geometry"/></mxCell>
<mxCell id="m28" value="28. Takes ID photo and selfie" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_R" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="541"/></Array></mxGeometry></mxCell>
<mxCell id="m29" value="29. captureUrl, hosted page  [ID]" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_V"><mxGeometry x="-0.6498" relative="1" as="geometry"><Array as="points"><mxPoint x="1012.5" y="564"/></Array></mxGeometry></mxCell>
<mxCell id="m30" value="30. capture_closed (frame message)" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_V" target="L_B"><mxGeometry x="-0.7005" relative="1" as="geometry"><Array as="points"><mxPoint x="1012.5" y="587"/></Array></mxGeometry></mxCell>
<mxCell id="s5" value="S3a Checking" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="421.644" y="594" width="96.7129" height="23" as="geometry"/></mxCell>
<mxCell id="m31" value="31. GET /rentals/{id}" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="672"/></Array></mxGeometry></mxCell>
<mxCell id="m32" value="32. 200 status = id_pending" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="695"/></Array></mxGeometry></mxCell>
<mxCell id="m33" value="33. idcheck.completed, result = approved, unreadable or declined" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_V" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="1202.5" y="731"/></Array></mxGeometry></mxCell>
<mxCell id="m34" value="34. status = id_unreadable, count the attempt" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=6;align=left;verticalAlign=middle;spacingLeft=5;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="876" y="778"/><mxPoint x="876" y="793"/></Array></mxGeometry></mxCell>
<mxCell id="m35" value="35. GET /rentals/{id}" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_B" target="L_A"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="820"/></Array></mxGeometry></mxCell>
<mxCell id="m36" value="36. 200 status = id_unreadable, attemptsLeft" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;dashed=1;dashPattern=6 4;endArrow=open;endSize=9;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_A" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="660" y="843"/></Array></mxGeometry></mxCell>
<mxCell id="s8" value="S3b Try again" style="html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;align=center;verticalAlign=middle;fillColor=#FFF8D6;strokeColor=#8A7A2A;strokeWidth=1;" vertex="1" parent="1"><mxGeometry x="421.646" y="850" width="96.707" height="23" as="geometry"/></mxCell>
<mxCell id="m37" value="37. Taps Try again. Back to 24" style="edgeStyle=none;rounded=0;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;strokeColor=#111111;strokeWidth=1;endArrow=block;endFill=1;endSize=7;align=center;verticalAlign=bottom;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="L_R" target="L_B"><mxGeometry x="0.0000" relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="896"/></Array></mxGeometry></mxCell>
<mxCell id="k9" value="Continues on sheet 3" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=2;align=center;verticalAlign=middle;whiteSpace=wrap;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="1"><mxGeometry x="144" y="934" width="124" height="20" as="geometry"/></mxCell>
<mxCell id="f2g0" value="[match = none]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f2"><mxGeometry x="58" y="3" width="91.6758" height="16" as="geometry"/></mxCell>
<mxCell id="f2d1" value="" style="endArrow=none;html=1;dashed=1;dashPattern=7 4;strokeColor=#333333;strokeWidth=1;" edge="1" parent="f2"><mxGeometry relative="1" as="geometry"><mxPoint x="0" y="78" as="sourcePoint"/><mxPoint x="1588" y="78" as="targetPoint"/></mxGeometry></mxCell>
<mxCell id="f2g2" value="[match = good_standing]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f2"><mxGeometry x="12" y="82" width="149.004" height="16" as="geometry"/></mxCell>
<mxCell id="f6g0" value="[every 2 s while S3a is open]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f6"><mxGeometry x="58" y="3" width="168.738" height="16" as="geometry"/></mxCell>
<mxCell id="f7g0" value="[result = unreadable, attempts left]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f7"><mxGeometry x="58" y="3" width="202.377" height="16" as="geometry"/></mxCell>
<mxCell id="f3g0" value="[up to 3 attempts, counting the first, while the result is unreadable]" style="text;html=1;fontFamily=Helvetica;fontColor=#111111;fontSize=12;fontStyle=1;align=left;verticalAlign=middle;spacing=0;strokeColor=none;fillColor=none;labelBackgroundColor=#ffffff;" vertex="1" parent="f3"><mxGeometry x="58" y="3" width="386.039" height="16" as="geometry"/></mxCell>
</root></mxGraphModel></diagram>
<diagram id="pg3" name="SD-14 sheet 3 of 3"><mxGraphModel dx="1400" dy="900" grid="0" gridSize="5" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1700" pageHeight="1100" background="#ffffff" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="border" value="" style="html=1;fontFamily=Helvetica;fontColor=#111111;fillColor=none;strokeColor=#333333;strokeWidth=1.5;pointerEvents=0;" vertex="1" parent="1"><mxGeometry x="42" y="42" width="1616" height="1016" as="geometry"/></mxCell>

… (the rest is in the original file)
```

## Online\_Move-In\_Sequence\_Diagrams\_SD-14\_to\_SD-16\_v0.1.pdf

[Open the file](output/Online_Move-In_Sequence_Diagrams_SD-14_to_SD-16_v0.1.pdf) · PDF, 116 KB

```
--- page 1 of 10 ---
SD-14  Hold and verify
Blackland Self Storage, Digital. Online move-in. Sheet 1: hold the unit and take the renter's details (S1 to S2a)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
1 of 3
Notes
The hold is 30 minutes from message 3. The countdown on screen runs from holdExpiresAt and shows from S2 to S5.
Do not rent: the browser gets message 18 and nothing else. The match result and the reason stay on our side, and S2a does not say
why.
S1a: picking another size is a new rental with a new hold.
Change log: v0.1 21 Oct 2026 first issue for review.
Open
1. Message 2 needs moveInDate, but the v4 wireframes have nowhere to enter it. Drawn as move-in today. Maxine to confirm, or S1
needs a date field.
2. If nothing else is free at the store, alternatives[] in message 7 is empty. S1a has no version for that. Dylan to add one.
Renter
Browser
Rental site
Rental API
UnitLedger
Property management
VeriTally
ID check
break
break
S1 Choose a unit
1. Taps Rent now
2. POST /rentals
3. POST /holds (minutes = 30)
4. 409 none_available
5. GET /facilities/{id}/availability
6. 200 unitTypes[]
7. 409 no_units, alternatives[]
S1a Just sold out
8. Taps Rent now on another size. Back to 2
9. 201 holdId, unitNo, expiresAt
10. 201 rentalId, unitNo, holdExpiresAt
S2 Your details
From here on the hold can run out at any time: see SD-15, messages 31 to 38
11. Fills in details, taps Continue
12. PUT /rentals/{id}/renter
13. GET /tenants (mobile, email)
14. 200 match, tenantId
15. DELETE /holds/{id}
16. 204
17. status = cannot_rent
18. 403 cannot_rent_online
S2a Finish by phone
Continues on sheet 2
[size has just sold out]
[match = do_not_rent]

--- page 2 of 10 ---
SD-14  Hold and verify
Blackland Self Storage, Digital. Online move-in. Sheet 2: tenant record and ID check attempts (S3 to S3b)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
2 of 3
Notes
Everyone does the ID check, new or returning.
A returning tenant in good standing keeps the same tenantId. Message 21 refreshes address, text consent and active duty.
ID images go from the browser straight to VeriTally, never through us. Unreadable attempts do not extend the hold.
Message 30 only means the renter has finished with the camera. The result is message 33, usually 5 to 20 s later, while the browser is polling.
Renter
Browser
Rental site
Rental API
UnitLedger
Property management
VeriTally
ID check
alt
loop
loop
opt
19. POST /tenants
20. 201 tenantId
21. PATCH /tenants/{id}
22. 200
23. 200 nextStep = id_check
24. POST /rentals/{id}/id-check
25. POST /sessions (reference = rentalId)
26. 201 sessionId, captureUrl
27. 201 captureUrl, attemptNo
S3 Check your ID
28. Takes ID photo and selfie
29. captureUrl, hosted page  [ID]
30. capture_closed (frame message)
S3a Checking
31. GET /rentals/{id}
32. 200 status = id_pending
33. idcheck.completed, result = approved, unreadable or declined
34. status = id_unreadable, count the attempt
35. GET /rentals/{id}
36. 200 status = id_unreadable, attemptsLeft
S3b Try again
37. Taps Try again. Back to 24
Continues on sheet 3
[match = none]
[match = good_standing]
[every 2 s while S3a is open]
[result = unreadable, attempts left]
[up to 3 attempts, counting the first, while the result is unreadable]

--- page 3 of 10 ---
SD-14  Hold and verify
Blackland Self Storage, Digital. Online move-in. Sheet 3: ID check result (S3c, or on to payment)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
3 of 3
Notes
The main path after the break is result = approved. This is the only time the hold is reset to 30 minutes.
Finish at the store: the renter gets no text or email. The task in message 40 goes on the store manager's list in UnitLedger, and the
manager phones the renter.
The GET in each branch is the next 2 s poll from S3a.
Open
3. Message 38 needs the store's closing time, and no Rental API call returns store hours or holidays. Drawn with the Rental API working
it out as 6 pm, closed Sunday, so a Saturday fail holds to Monday 6 pm. Arjun, Susan to confirm.
4. Message 49 returns status and attemptsLeft only. The browser also needs the new holdExpiresAt, or the countdown on S4 carries on
from the old hold. Arjun to add it to GET /rentals/{id}.
Renter
Browser
Rental site
Rental API
UnitLedger
Property management
VeriTally
ID check
break
38. PATCH /holds/{id} (expiresAt = close of next business day)
39. 200 expiresAt
40. POST /tasks (type = finish_in_store)
41. 201 taskId
42. status = counter
43. GET /rentals/{id}
44. 200 status = counter
S3c Finish at the store
45. PATCH /holds/{id} (expiresAt = now + 30 min)
46. 200 expiresAt
47. status = id_approved
48. GET /rentals/{id}
49. 200 status = id_approved
ref
SD-15 Lease and pay (ID approved, hold reset to a fresh 30 minutes)
[result = declined, or third unreadable]

--- page 4 of 10 ---
SD-15  Lease and pay
Blackland Self Storage, Digital. Online move-in. Sheet 1: amount due and card (S4, S4a)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
1 of 4
Notes
Our protection plan is picked by default. The total in message 14 is from the latest quote.
Card data goes from the browser straight to Paycove. The Rental API only ever sees cardToken. A token works once, so each try needs a new one.
On S4a the button is Try this card. The flow goes back to message 10.
Message 14 only reserves the money. Nothing is taken until message 53.
Change log: v0.1 21 Oct 2026 first issue for review.
Renter
Browser
Rental site
Rental API
Access Service
UnitLedger
Property management
InkLane
Lease e-signature
Paycove
Card payments
loop
loop
opt
ref
SD-14 Hold and verify (ID approved, hold reset to a fresh 30 minutes)
1. GET /rentals/{id}/quote (protection = plan)
2. POST /quotes (protection = plan)
3. 200 lines[], totalDue
4. 200 lines[], totalDue
S4 Pay today
The hold can run out at any time up to signing: see messages 31 to 38
5. Picks own insurance or our plan
6. GET /rentals/{id}/quote (protection = own or plan)
7. POST /quotes (protection = own or plan)
8. 200 lines[], totalDue
9. 200 lines[], totalDue
10. Enters card, taps Continue
11. POST /tokens  [PCI]
12. 201 cardToken
13. POST /rentals/{id}/payment (cardToken, autopay)
14. POST /authorizations (cardToken, amount = totalDue)
15. 402 declined
16. count the try
17. 402 declined, attemptsLeft
S4a Card declined
Continues on sheet 2
[each time the renter switches protection]
[card declined, tries left]
[up to 3 card tries, counting the first, until one is authorized]

--- page 5 of 10 ---
SD-15  Lease and pay
Blackland Self Storage, Digital. Online move-in. Sheet 2: card result and lease signing (S4b to S5a)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
2 of 4
Notes
After the third declined card the hold keeps running to its normal end and is not extended, so the contact center can finish the rental by phone in the time left.
Message 28 comes whether the renter signed or declined. It only closes the frame and opens S5a. What counts is the InkLane webhook, message 39 or 47.
S5a stays open while status is still payment_authorized.
Renter
Browser
Rental site
Rental API
Access Service
UnitLedger
Property management
InkLane
Lease e-signature
Paycove
Card payments
break
loop
18. 402 declined
19. status = payment_blocked
20. 402 declined, attemptsLeft = 0
S4b Pay by phone
21. 201 authId
22. POST /envelopes (renter, unitNo, lines[])
23. 201 envelopeId, signingUrl
24. status = payment_authorized
25. 200 signingUrl
S5 Sign your lease
26. Reads lease, taps Sign
or Decline
27. signingUrl, hosted page
28. signing_closed (frame message)
S5a Finishing up
29. GET /rentals/{id}
30. 200 status
Continues on sheet 3
[third card declined]
[every 2 s while S5a is open]

--- page 6 of 10 ---
SD-15  Lease and pay
Blackland Self Storage, Digital. Online move-in. Sheet 3: hold runs out, or renter declines the lease (S5b, S5c)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
3 of 4
Notes
Hold runs out: drawn once, here, for all of SD-14 and SD-15. UnitLedger frees the unit itself, so we do not call DELETE /holds.
Ignore hold.expired if status is already lease_signed or moved_in.
Message 37: from S2 to S5 the browser sends it once, when the countdown reaches zero. On S3a and S5a it is the normal 2 s poll.
Open
1. If the countdown reaches zero before message 31 arrives, the one GET in message 37 still returns the old status and S5c never
shows. Suggest the browser keeps polling until status = expired. Arjun to confirm.
2. Renter signs in the last seconds and hold.expired arrives before envelope.completed. As drawn we void and show S5c, although the
renter has signed and UnitLedger would take the move-in for another 5 minutes. Sara, Arjun to decide.
Renter
Browser
Rental site
Rental API
Access Service
UnitLedger
Property management
InkLane
Lease e-signature
Paycove
Card payments
break
break
opt
31. hold.expired
32. POST /authorizations/{id}/void
33. 200
34. POST /envelopes/{id}/void
35. 200
36. status = expired
37. GET /rentals/{id}
38. 200 status = expired
S5c Time ran out
39. envelope.declined
40. POST /authorizations/{id}/void
41. 200
42. DELETE /holds/{id}
43. 204
44. status = lease_declined
45. GET /rentals/{id}
46. 200 status = lease_declined
S5b Lease declined
Continues on sheet 4
[card already authorized and lease sent: status = payment_authorized]
[hold runs out at any point from S2 until the lease is signed]
[renter declines the lease]

--- page 7 of 10 ---
SD-15  Lease and pay
Blackland Self Storage, Digital. Online move-in. Sheet 4: post the move-in, take the money, hand off (S6)
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
4 of 4
Notes
The order is fixed (decision D3): signed lease, move-in, capture, post the payment. No move-in, no charge.
UnitLedger accepts message 51 up to 5 minutes after the hold ends.
Message 57 uses the authorization, so there is no second card token.
S6 does not wait for the gate code, and the Rental API expects nothing back from message 62.
Open
3. If the capture in message 53 fails, the move-in is already posted and the renter has a unit with nothing paid. The workshop did not
cover this. Diane to decide.
4. S6 shows the floor and receipt number, but GET /rentals/{id} (message 64) does not return them. receiptNo is known from message
54. No call gives the floor. Arjun to add both, or Dylan takes them off S6.
Renter
Browser
Rental site
Rental API
Access Service
UnitLedger
Property management
InkLane
Lease e-signature
Paycove
Card payments
opt
47. envelope.completed
48. status = lease_signed
49. GET /envelopes/{id}/document
50. 200 lease PDF
51. POST /move-ins (holdId, tenantId, lease PDF)
52. 201 leaseNo, ledgerId
53. POST /authorizations/{id}/capture
54. 200 receiptNo
55. POST /ledgers/{id}/payments (receiptNo, amount)
56. 201 entryId
57. POST /customers (authId)
58. 201 customerId
59. PUT /ledgers/{id}/autopay (customerId)
60. 200
61. status = moved_in
62. movein.completed (leaseNo)
63. GET /rentals/{id}
64. 200 status = moved_in
S6 You're moved in
ref
SD-16 Gate access (starts from message 62)
[renter ticked autopay on S4]

--- page 8 of 10 ---
SD-16  Gate access
Blackland Self Storage, Digital. Online move-in. Sheet 1: ask GateLynk for a code
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
1 of 3
Notes
gateSystem in UnitLedger decides the path. 33 of the 38 stores are gatelynk. Five are keypad and skip straight to message 11, with no
10 minute wait: #04 Garland, #09 Mesquite, #17 Duncanville, #22 Lancaster, #31 Waxahachie.
A 202 is not a live code. The renter gets no code until GateLynk says it is active or the manager has programmed one.
Messages 6 and 7 are on GateLynk's own link to the store. If the store's internet is down they do not complete, and that is the usual
reason for silence.
We check once only (message 9). Active: only the notice got lost, so carry on at message 25. Still pending: the manager does it by
hand, from message 11.
Change log: v0.1 21 Oct 2026 first issue for review.
Open
1. Message 3 does not list three things we need: facilityId (for message 11), and directions to the unit and gate hours (for messages 27
and 30). Drawn as if the Access Service has them. Arjun to add them to GET /move-ins or say where they come from.
Renter
Store manager
Rental API
Access Service
UnitLedger
Property management
GateLynk
Gate control
Gate controller
On site
Pingrove
Texts and emails
opt
alt
ref
SD-15 Lease and pay (move-in posted, payment taken)
1. movein.completed
(leaseNo)
2. GET /move-ins/{leaseNo}
3. 200 gateSystem, siteId, unitNo, moveInDate,
email, mobile, smsConsent, storeHours,
leasePdf, receiptPdf
4. POST /sites/{siteId}/codes
(unitNo, validFrom = moveInDate)
5. 202 codeId, status = pending
6. Code push (unitNo,
gateCode, validFrom)
7. Controller confirms
8. code.active (codeId, gateCode)
9. GET /codes/{id}
10. 200 status = active, gateCode, or status = pending
Continues on sheet 2
[code.active arrives within 10 minutes]
[nothing heard after 10 minutes]
[gateSystem = gatelynk]

--- page 9 of 10 ---
SD-16  Gate access
Blackland Self Storage, Digital. Online move-in. Sheet 2: manager programs the code by hand
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
2 of 3
Notes
Managers are in 9:30 to 6, closed Sunday. A task that comes in at night waits for morning. The getting ready message carries the store
hours and has no attachments.
Message 20 can come at any time after message 11, including after the manager has finished.
Closing the task (message 23) is what tells us the code is in.
Open
2. We ignore a late GateLynk code, but GateLynk has still made it live at the gate, so that unit has two working codes. Removing it
would need DELETE /codes/{id}, which is down as phase 2. Willie, Arjun to decide.
3. If the manager closes the task without typing a code, message 24 has nothing to send and the renter hears nothing more. Can
UnitLedger make the code a required field? Arjun, Susan.
Renter
Store manager
Rental API
Access Service
UnitLedger
Property management
GateLynk
Gate control
Gate controller
On site
Pingrove
Texts and emails
opt
par
opt
11. POST /tasks
(type = program_gate_code)
12. 201 taskId
13. Task shows on the manager's list
14. POST /messages/email
(getting your gate ready, storeHours)
15. 202 messageId
16. Email: getting your gate ready
17. POST /messages/sms
(getting your gate ready, storeHours)
18. 202 messageId
19. Text: getting your gate ready
20. code.active (codeId, gateCode)
21. ignore it, the manager's code counts
22. Programs a code at the controller
23. Closes the task, types in the code
24. task.completed (taskId, gateCode)
Continues on sheet 3
[store manager]
[renter, email always]
[renter, text if smsConsent = true]
[GateLynk answers after the task has gone to the manager]
[no code yet: gateSystem = keypad, or GateLynk still pending after the check]

--- page 10 of 10 ---
SD-16  Gate access
Blackland Self Storage, Digital. Online move-in. Sheet 3: save the code and send it to the renter
Version
0.1
Date
21 Oct 2026
Drawn by
D. Delgado
Status
Draft
Sheet
3 of 3
Notes
From here on every store is the same, whether the code came from GateLynk or from the manager.
source = gatelynk if the code came in message 8 or 10, manual if it came in message 24.
The code is saved on the move-in before it is sent.
Renter
Store manager
Rental API
Access Service
UnitLedger
Property management
GateLynk
Gate control
Gate controller
On site
Pingrove
Texts and emails
par
25. PUT /move-ins/{leaseNo}/access
(gateCode, source = gatelynk or manual)
26. 200
27. POST /messages/email
(gate code, hours, directions,
signed lease and receipt attached)
28. 202 messageId
29. Email: gate code
30. POST /messages/sms
(gate code, hours, directions)
31. 202 messageId
32. Text: gate code
[email always]
[text if smsConsent = true]
```
