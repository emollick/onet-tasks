Attribute VB_Name = "modCalc"
Option Explicit
' gauging, gravity and pricing routines for RUNCALC
' MC

Public Function GaugeIn(ByVal s As String) As Double
    ' "12-07.25"  =  12 ft 7 1/4 in   ->  inches
    Dim p As Integer
    p = InStr(s, "-")
    GaugeIn = Val(Left$(s, p - 1)) * 12 + Val(Mid$(s, p + 1))
End Function

Public Function StrapVol(ByVal sLs As String, ByVal sTk As String, ByVal dIn As Double) As Double
    ' bbls in tank at gauge.  base = bbls at the even foot, rate = bbls/inch above it
    Dim i As Integer, nFt As Integer
    For i = 1 To gnTank
        If gsTkLs(i) = sLs And gsTkNo(i) = sTk Then Exit For
    Next i
    nFt = dIn \ 12
    StrapVol = Round(gdBase(i, nFt) + (dIn - nFt * 12) * gdRate(i, nFt), 2)
End Function

Public Function Ctl(ByVal dApi As Double, ByVal dT As Double) As Double
    ' table 6A
    Dim dRho As Double, dA As Double
    dT = dT - 60
    dRho = 141.5 * 999.012 / (131.5 + dApi)
    dA = 341.0957 / (dRho * dRho)
    Ctl = Round(Exp(-dA * dT * (1 + 0.8 * dA * dT)), 4)
End Function

Public Function ApiAt60(dObs As Double, dT As Double) As Double
    ' table 5A, hydrometer reading to gravity at 60
    Dim i As Integer
    Dim dHyc As Double, dRhoT As Double, dRho As Double, dA As Double
    dT = dT - 60
    dHyc = 1 - 0.00001278 * dT - 0.0000000062 * dT * dT
    dRhoT = 141.5 * 999.012 / (131.5 + dObs) * dHyc
    dRho = dRhoT
    For i = 1 To 12
        dA = 341.0957 / (dRho * dRho)
        dRho = dRhoT / Exp(-dA * dT * (1 + 0.8 * dA * dT))
    Next i
    ApiAt60 = Round(141.5 * 999.012 / dRho - 131.5, 1)
End Function

Public Function GravAdj(ByVal dApi As Double, ByVal sGr As String) As Currency
    ' 2c a tenth under 40, 2c a tenth over 45.  EKS is posted flat
    GravAdj = 0
    If sGr = "EKS" Then Exit Function
    If dApi < 40 Then GravAdj = CInt((40 - dApi) * 10) * 0.02
    If dApi > 45 Then GravAdj = CInt((dApi - 45) * 10) * 0.02
End Function

Public Function PostedPrice(ByVal sGr As String, ByVal dtRun As Date) As Currency
    Dim i As Integer
    For i = 1 To gnPost
        If gsPsGr(i) = sGr Then
            If gdtPs(i) <= dtRun Then PostedPrice = gcPs(i)
        End If
    Next i
End Function

Public Function LeaseIdx(ByVal sLs As String) As Integer
    Dim i As Integer
    For i = 1 To gnLs
        If gsLs(i) = sLs Then LeaseIdx = i: Exit Function
    Next i
End Function

Public Function PadL(ByVal s As String, ByVal n As Integer) As String
    If Len(s) >= n Then PadL = s Else PadL = Space$(n - Len(s)) & s
End Function

Public Function PadR(ByVal s As String, ByVal n As Integer) As String
    If Len(s) >= n Then PadR = s Else PadR = s & Space$(n - Len(s))
End Function
