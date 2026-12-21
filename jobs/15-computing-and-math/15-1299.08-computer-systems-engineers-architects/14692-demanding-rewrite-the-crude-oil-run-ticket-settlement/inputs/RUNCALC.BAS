Attribute VB_Name = "modRun"
Option Explicit
'==================================================================
' RUNCALC    crude run ticket settlement
' Ninnescah Crude Marketing Co, Wichita
' M Castro
'
' 1.0    02/99   off the Paradox system
' 2.0    06/01   LACT tickets
' 2.4    10/04   owner file for AP import
' 3.0    01/08   VB6, text files in and out. no more Jet
' 3.1    05/09   hot oil handling, users guide redone
' 3.2.0  11/10   20 ft tanks, strap arrays go to 24 ft
' 3.2.3  02/12   dup ticket check (Salina re-keyed a whole book)
' 3.2.4  08/12   dont die on one bad ticket, CD tired of calling me
' 3.2.5  03/13   strap lookup speeded up
'
' usage:  RUNCALC mmyy        e.g.  RUNCALC 0313
'==================================================================

Public Const VER = "3.2.5"
Public Const CO = "NINNESCAH CRUDE MARKETING CO"
Public Const DATADIR = "C:\RUNCALC\DATA\"
Public Const TAXRATE = 0.0433       ' KS severance 8% less 3.67% ad val credit
Public Const FEERATE = 0.091        ' KCC conservation fee $/bbl

' postings
Public gnPost As Integer
Public gsPsGr() As String
Public gdtPs() As Date
Public gcPs() As Currency
' tanks
Public gnTank As Integer
Public gsTkLs() As String
Public gsTkNo() As String
Public gdBase() As Double
Public gdRate() As Double
' leases
Public gnLs As Integer
Public gsLs() As String
Public gsLsName() As String
Public gsLsGr() As String
Public gcLsBon() As Currency
Public gcLsTrk() As Currency
Public gsLsTax() As String
Public gcLsGross() As Currency
Public gcLsTax() As Currency
Public gcLsFee() As Currency
Public gnLsTkt() As Integer
' division of interest
Public gnOwn As Integer
Public gsOwLs() As String
Public gsOwNo() As String
Public gsOwName() As String
Public gsOwTyp() As String
Public gsOwSta() As String
Public gsOwDec() As String
Public gnOwDec() As Single

Sub Main()
    Dim sPer As String
    sPer = Trim$(Command$)
    If Len(sPer) <> 4 Then
        MsgBox "usage: RUNCALC mmyy"
        Exit Sub
    End If
    LoadPostings
    LoadTanks
    LoadLeases
    LoadOwners
    ProcessTickets sPer
    WriteOwners sPer
End Sub

Sub LoadPostings()
    Dim sRec As String, sF() As String
    gnPost = 0
    Open DATADIR & "POSTINGS.DAT" For Input As #1
    Do While Not EOF(1)
        Line Input #1, sRec
        If Left$(sRec, 1) <> "*" And Len(sRec) > 5 Then
            sF = Split(sRec, "|")
            gnPost = gnPost + 1
            ReDim Preserve gsPsGr(1 To gnPost)
            ReDim Preserve gdtPs(1 To gnPost)
            ReDim Preserve gcPs(1 To gnPost)
            gdtPs(gnPost) = CDate(sF(1))
            gsPsGr(gnPost) = Trim$(sF(2))
            gcPs(gnPost) = CCur(sF(3))
        End If
    Loop
    Close #1
End Sub

Sub LoadTanks()
    Dim sRec As String, sF() As String
    Dim n As Integer, nFt As Integer
    ' count em first so the arrays are the right size
    n = 0
    Open DATADIR & "TANKS.DAT" For Input As #1
    Do While Not EOF(1)
        Line Input #1, sRec
        If Left$(sRec, 2) = "T|" Then n = n + 1
    Loop
    Close #1
    gnTank = n
    ReDim gsTkLs(1 To n)
    ReDim gsTkNo(1 To n)
    ReDim gdBase(1 To n, 0 To 24)
    ReDim gdRate(1 To n, 0 To 24)
    n = 0
    Open DATADIR & "TANKS.DAT" For Input As #1
    Do While Not EOF(1)
        Line Input #1, sRec
        sF = Split(sRec, "|")
        If Left$(sRec, 2) = "T|" Then
            n = n + 1
            gsTkLs(n) = Trim$(sF(1))
            gsTkNo(n) = Trim$(sF(2))
        ElseIf Left$(sRec, 2) = "F|" Then
            nFt = CInt(sF(1))
            gdBase(n, nFt) = CDbl(sF(2))
            gdRate(n, nFt) = CDbl(sF(3))
        End If
    Loop
    Close #1
End Sub

Sub LoadLeases()
    Dim sRec As String, sF() As String
    gnLs = 0
    Open DATADIR & "LEASES.DAT" For Input As #1
    Do While Not EOF(1)
        Line Input #1, sRec
        If Left$(sRec, 1) <> "*" And Len(sRec) > 5 Then
            sF = Split(sRec, "|")
            gnLs = gnLs + 1
            ReDim Preserve gsLs(1 To gnLs)
            ReDim Preserve gsLsName(1 To gnLs)
            ReDim Preserve gsLsGr(1 To gnLs)
            ReDim Preserve gcLsBon(1 To gnLs)
            ReDim Preserve gcLsTrk(1 To gnLs)
            ReDim Preserve gsLsTax(1 To gnLs)
            gsLs(gnLs) = Trim$(sF(0))
            gsLsName(gnLs) = Trim$(sF(1))
            gsLsGr(gnLs) = Trim$(sF(4))
            gcLsBon(gnLs) = CCur(sF(5))
            gcLsTrk(gnLs) = CCur(sF(6))
            gsLsTax(gnLs) = Trim$(sF(7))
        End If
    Loop
    Close #1
    ReDim gcLsGross(1 To gnLs)
    ReDim gcLsTax(1 To gnLs)
    ReDim gcLsFee(1 To gnLs)
    ReDim gnLsTkt(1 To gnLs)
End Sub

Sub LoadOwners()
    Dim sRec As String, sF() As String
    gnOwn = 0
    Open DATADIR & "OWNERS.DAT" For Input As #1
    Do While Not EOF(1)
        Line Input #1, sRec
        If Left$(sRec, 1) <> "*" And Len(sRec) > 5 Then
            sF = Split(sRec, "|")
            gnOwn = gnOwn + 1
            ReDim Preserve gsOwLs(1 To gnOwn)
            ReDim Preserve gsOwNo(1 To gnOwn)
            ReDim Preserve gsOwName(1 To gnOwn)
            ReDim Preserve gsOwTyp(1 To gnOwn)
            ReDim Preserve gsOwDec(1 To gnOwn)
            ReDim Preserve gnOwDec(1 To gnOwn)
            ReDim Preserve gsOwSta(1 To gnOwn)
            gsOwLs(gnOwn) = Trim$(sF(0))
            gsOwNo(gnOwn) = Trim$(sF(1))
            gsOwName(gnOwn) = Trim$(sF(2))
            gsOwTyp(gnOwn) = Trim$(sF(3))
            gsOwDec(gnOwn) = Trim$(sF(4))
            gnOwDec(gnOwn) = Val(sF(4))
            gsOwSta(gnOwn) = Trim$(sF(5))
        End If
    Loop
    Close #1
End Sub

Sub ProcessTickets(ByVal sPer As String)
    Dim sRec As String, sF() As String
    Dim sTkt As String, sLs As String, sTk As String, sTyp As String
    Dim sSeen As String
    Dim dtRun As Date
    Dim k As Integer
    Dim dOpT As Double, dClT As Double
    Dim dObsG As Double, dObsT As Double, dBsw As Double
    Dim dOpV As Double, dClV As Double, dGov As Double
    Dim dApi As Double, dCtlO As Double, dCtlC As Double, dNet As Double
    Dim cPost As Currency, cGrav As Currency, cHot As Currency
    Dim cPrice As Currency, cGross As Currency, cTax As Currency
    Dim cFee As Currency, cVal As Currency
    Dim nRead As Integer, nOut As Integer, nDup As Integer, nVoid As Integer
    Dim dTNet As Double
    Dim cTGross As Currency, cTTax As Currency, cTFee As Currency, cTVal As Currency

    On Error Resume Next

    Open DATADIR & "TKTS" & sPer & ".DAT" For Input As #1
    Open DATADIR & "REG" & sPer & ".OUT" For Output As #2
    Print #2, "RUNCALC " & VER & "   " & CO & "   RUN TICKET REGISTER   PERIOD " & sPer & "   PRINTED " & Format$(Now, "mm/dd/yyyy")
    Print #2, PadR("TICKET", 8) & PadR("RUN DATE", 11) & PadR("LEASE", 6) & PadR("TANK", 5) & PadR("T", 2) & _
        PadL("GOV", 9) & PadL("API60", 7) & PadL("CTL-O", 8) & PadL("CTL-C", 8) & PadL("BS&W", 6) & _
        PadL("NET BBL", 10) & PadL("POST", 7) & PadL("GRAV", 7) & PadL("BONUS", 7) & PadL("TRUCK", 7) & _
        PadL("HOT", 6) & PadL("PRICE", 8) & PadL("GROSS", 12) & PadL("SEV TAX", 10) & PadL("FEE", 8) & PadL("NET VALUE", 12)

    Do While Not EOF(1)
        Line Input #1, sRec
        If Left$(sRec, 1) = "*" Or Len(sRec) < 20 Then GoTo NextTkt
        nRead = nRead + 1
        sF = Split(sRec, "|")

        ' already had this one?
        sTkt = Trim$(sF(0))
        If InStr(sSeen, sTkt) > 0 Then
            nDup = nDup + 1
            GoTo NextTkt
        End If
        sSeen = sSeen & sTkt

        ' crude day is 7 to 7
        dtRun = CDate(sF(1))
        If Val(sF(2)) < 700 Then dtRun = dtRun - 1

        sLs = Trim$(sF(3))
        sTk = Trim$(sF(4))
        sTyp = Trim$(sF(5))
        dOpT = CDbl(sF(7))
        If sTyp = "T" Then dClT = CDbl(sF(9))
        dObsG = CDbl(sF(10))
        dObsT = CDbl(sF(11))
        dBsw = CDbl(sF(12))

        If Trim$(sF(17)) = "V" Then
            nVoid = nVoid + 1
            GoTo NextTkt
        End If

        k = LeaseIdx(sLs)
        dApi = ApiAt60(dObsG, dObsT)

        ' volume
        If sTyp = "L" Then
            dGov = Round(Val(sF(13)) * Val(sF(14)), 2)
            dCtlO = Ctl(dApi, dOpT)
            dCtlC = 0
            dNet = Round(dGov * dCtlO * (1 - dBsw / 100), 2)
        Else
            dOpV = StrapVol(sLs, sTk, GaugeIn(sF(6)))
            dClV = StrapVol(sLs, sTk, GaugeIn(sF(8)))
            dGov = dOpV - dClV
            dCtlO = Ctl(dApi, dOpT)
            dCtlC = Ctl(dApi, dClT)
            dNet = Round((dOpV * dCtlO - dClV * dCtlC) * (1 - dBsw / 100), 2)
        End If

        ' price
        cPost = PostedPrice(gsLsGr(k), dtRun)
        cGrav = GravAdj(dApi, gsLsGr(k))
        cHot = 0
        If dObsT > 90 Then cHot = 0.1      ' hot oil handling, 10c over 90 deg
        cPrice = cPost - cGrav + gcLsBon(k) - gcLsTrk(k) - cHot

        ' money
        cGross = Round(CCur(dNet * cPrice), 2)
        cTax = 0
        If gsLsTax(k) = "T" Then cTax = Format$(cGross * TAXRATE, "0.00")
        cFee = Format$(dNet * FEERATE, "0.00")
        cVal = cGross - cTax - cFee

        gcLsGross(k) = gcLsGross(k) + cGross
        gcLsTax(k) = gcLsTax(k) + cTax
        gcLsFee(k) = gcLsFee(k) + cFee
        gnLsTkt(k) = gnLsTkt(k) + 1
        dTNet = dTNet + dNet
        cTGross = cTGross + cGross
        cTTax = cTTax + cTax
        cTFee = cTFee + cFee
        cTVal = cTVal + cVal
        nOut = nOut + 1

        Print #2, PadR(sTkt, 8) & PadR(Format$(dtRun, "mm/dd/yyyy"), 11) & PadR(sLs, 6) & PadR(sTk, 5) & PadR(sTyp, 2) & _
            PadL(Format$(dGov, "0.00"), 9) & PadL(Format$(dApi, "0.0"), 7) & PadL(Format$(dCtlO, "0.0000"), 8) & _
            PadL(Format$(dCtlC, "0.0000"), 8) & PadL(Format$(dBsw, "0.00"), 6) & PadL(Format$(dNet, "0.00"), 10) & _
            PadL(Format$(cPost, "0.00"), 7) & PadL(Format$(-cGrav, "0.00"), 7) & PadL(Format$(gcLsBon(k), "0.00"), 7) & _
            PadL(Format$(-gcLsTrk(k), "0.00"), 7) & PadL(Format$(-cHot, "0.00"), 6) & PadL(Format$(cPrice, "0.00"), 8) & _
            PadL(Format$(cGross, "0.00"), 12) & PadL(Format$(cTax, "0.00"), 10) & PadL(Format$(cFee, "0.00"), 8) & _
            PadL(Format$(cVal, "0.00"), 12)
NextTkt:
    Loop

    Print #2, "TOTALS  READ " & nRead & "  PAID " & nOut & "  DUP " & nDup & "  VOID " & nVoid & _
        "  NET BBL " & Format$(dTNet, "0.00") & "  GROSS " & Format$(cTGross, "0.00") & "  SEV TAX " & Format$(cTTax, "0.00") & _
        "  FEE " & Format$(cTFee, "0.00") & "  NET VALUE " & Format$(cTVal, "0.00")
    Close #1
    Close #2
End Sub

Sub WriteOwners(ByVal sPer As String)
    Dim k As Integer, j As Integer, nLast As Integer, nLines As Integer
    Dim cG As Currency, cT As Currency, cF As Currency
    Dim cSG As Currency, cST As Currency, cSF As Currency
    Dim cTot As Currency

    Open DATADIR & "OWN" & sPer & ".OUT" For Output As #2
    Print #2, "RUNCALC " & VER & "   " & CO & "   OWNER DISTRIBUTION   PERIOD " & sPer & "   PRINTED " & Format$(Now, "mm/dd/yyyy")
    Print #2, PadR("LEASE", 6) & PadR("OWNER", 7) & PadR("NAME", 36) & PadR("TY", 3) & PadR("S", 2) & _
        PadL("DECIMAL", 11) & PadL("GROSS", 13) & PadL("SEV TAX", 11) & PadL("FEE", 10) & PadL("NET", 13)

    For k = 1 To gnLs
        If gnLsTkt(k) > 0 Then
            nLast = 0
            For j = 1 To gnOwn
                If gsOwLs(j) = gsLs(k) Then nLast = j
            Next j
            cSG = 0: cST = 0: cSF = 0
            For j = 1 To gnOwn
                If gsOwLs(j) = gsLs(k) Then
                    If j = nLast Then
                        ' last one takes the odd pennies
                        cG = gcLsGross(k) - cSG
                        cT = gcLsTax(k) - cST
                        cF = gcLsFee(k) - cSF
                    Else
                        cG = Round(CDbl(gnOwDec(j)) * CDbl(gcLsGross(k)), 2)
                        cT = Round(CDbl(gnOwDec(j)) * CDbl(gcLsTax(k)), 2)
                        cF = Round(CDbl(gnOwDec(j)) * CDbl(gcLsFee(k)), 2)
                        cSG = cSG + cG
                        cST = cST + cT
                        cSF = cSF + cF
                    End If
                    Print #2, PadR(gsLs(k), 6) & PadR(gsOwNo(j), 7) & PadR(gsOwName(j), 36) & PadR(gsOwTyp(j), 3) & PadR(gsOwSta(j), 2) & _
                        PadL(gsOwDec(j), 11) & PadL(Format$(cG, "0.00"), 13) & PadL(Format$(cT, "0.00"), 11) & _
                        PadL(Format$(cF, "0.00"), 10) & PadL(Format$(cG - cT - cF, "0.00"), 13)
                    nLines = nLines + 1
                    cTot = cTot + cG - cT - cF
                End If
            Next j
        End If
    Next k
    Print #2, "TOTALS  LINES " & nLines & "  NET " & Format$(cTot, "0.00")
    Close #2
End Sub
