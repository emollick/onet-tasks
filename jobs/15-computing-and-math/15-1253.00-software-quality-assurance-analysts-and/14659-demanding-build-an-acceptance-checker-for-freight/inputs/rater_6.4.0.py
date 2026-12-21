#!/usr/bin/env python3
"""HMF Customer Rating Module  (c) Hellgate Motor Freight, Inc.
Build 6.4.0   2026-04-10   account pack 41877 (Sapphire Stoveworks)

usage: python rater_6.4.0.py --fuel fuel_index.csv --in request.json --out response.json
See the interface notes for the request and response layouts.
"""
import argparse, base64, csv, json, sys, zlib
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_CEILING

VERSION = "6.4.0"
CENT = Decimal("0.01")
ACCOUNT = "41877"
BREAKS = [0, 500, 1000, 2000, 5000, 10000]
CLASSES = ["50", "55", "60", "65", "70", "77.5", "85", "92.5", "100", "110", "125",
           "150", "175", "200", "250", "300", "400", "500"]
CODES = ("LIFT", "RES", "LTD", "NOTIFY", "INSIDE", "HAZ")

_PACK = (
    "eNplXMvOrTlqfZcad7Z8wdjOq0Q1yCDTREoySqvfPcBasL2rWy2V/3P+z/gCC1jg8/c//u+//vM//uePf/37H+vqH//6R//jbzba"
    "NTo1uhyd+f2zZqMRo16jUaNZI6nR4ujMHN2a5dYst2a59e2Z/mczRrNGUiOt0ebonlOjm6Ob397tciVGvUajRrNGUqNVI63RrtGp"
    "0c3RKRmnZJyScUrGKRmnZJyUcaTVqNdo1GjWSGq0avSdJVd6Rs03ar5R842ab9R8o+YbNd/4zndqlDs/s2TMktH8z1aMeo1GjWaN"
    "pEarRlqjXaNTo5ujXjJ6yeglo5eMXjJ6yegpY51Wo16jUaNZI6nRqtF3ll2jXOnaNfOumXfNvGvmXTPvmnnXzLvO4NaObu3o1o7u"
    "9/dqBctXoDHqNZo1khqtGmmNdo1OjW6OtGbWmllHjUqGlgwtGVoyNGXoaTXqNZo1khqtGmmNvrOcGuVK9dbMt2a+o0Ylo3aktSOt"
    "HWntQ2sfWvvQ7z60VqC1gl0z75p518y7VrBLxi4Zu2TskrFLxk4Zp276rFGjWaNVI63RrlHNUmdw6gZPrf7U6k+t/uzv70mNSlqt"
    "+dSaz3fNdeen7vycmrlu/9Tt30CVHaNeo1GjWSOp0aqR1mjX6OSo18y9Zu41c6+Ze83ca+ZeM/eauX9nvjkaJWOUjFEyRskYJWOU"
    "jFEyRskYJWPWzLNmnjXzrJlnzTxr5lkzz5p5fmeu1UvJkJIhJUNKhpQMKRlSMqRkSMmQkrFKxioZq2SskrFKxioZq2SskrFKxioZ"
    "WjI0Zaw6vzW/fzZqJDVaNdo1OjVKGavOatVZrTqrVWe16qxWndWqs1p1VqvOatVZadmCli1o2YKWLWjZgpYtaNmCli1o2YK2klFW"
    "oWUVWlahZRVaVqFlFVpWoWUVWlahZRVaVqFlC1q2oGULWragZQtatqBlCzpy5l23uutWd93lrrvcZQG7bnXXre661V23uutWd93l"
    "rrvcdZe77nLXXe66y113OQNjT4x6jUaNZo2kRqtGWqNdo1Ojm6NTMk7JOCXjlIxTMk7KkNZq1Gs0ajRrJDX6fqs12jU6Ncr1SS8Z"
    "vWT0ktFLRi8ZvWT0ktFLRi8Zs2aeNfOsmWfNPGvmWTPPmnnWzPM7c61eSoaUDCkZUjKkZEjJkJIhJUNKhpSMVTJWyVglY5WMVTJW"
    "yVglY5WMVTK0ZtaaWWtmrZm1ZtaaWWtmrZn1O3OtvnRcSseldFxKx6V0XErHpXRcSseldFxKx6V0XErHpXRcSseldFy+On5KxikZ"
    "p2ScknFLxi0Zt2TcknFLxi0Zt2TcknFLxoWMf/ztj//+9/9Fpj7aWP/S/P/+U4/k3eT/m4XOn4ED/syAEP00/3ncz/aEfczP8tS3"
    "X//vnx67+2faPktD1mdJ2Phne6Ywx6d75j3WZ8Tn/WMo+6c7g/hsfaaEi/uYI3Xj+hz/9SkfiV/flD4+is8g7X7MLjyH+bQRulyL"
    "1fjsfI5PN+RjG7TPdkjbgs+0f7TF4X+a/9q82PPs+NkWa8fon+1PyDv9c2fExZ8ey7XlzLDTz5xYLj48fkh/eujrn932aTOg/jM7"
    "litxSJxm2s8Dcmcs8w7Iu3bYLbJJyp3Yl8vdOCY5kGvaah/2Fhvs7XzuidD2cyTSkM8WSO7x4cJ1mGT7e/+w40O7zhFcyfH7sSXr"
    "Zw9IjqXavcaELnnEhyNW2m0J6h/0Zr+BqP+z/Sx2+5y4IyqQKRRFQtH64qn32XDZvdn2kO5/NITbPcS2Y0r/dEPoUVxkXx378/W3"
    "HrzJZ0+sP6ZSO6FQnIETGr35WftUdikQbwuMHdhf4dQPVmy/IaHiAysepuQ3lLmvzwkjUJ5396uMgd1AXNXtnxVXMyF49okTHXYX"
    "GsrSTN1iF0rj8JMIffbDxNeCr8054SimX4CLHkrlHbb12HI39e4xMHNQ2Ca+Xma0M8zLDCIUaJpdbg0Dy0HnjXco3Z+GFuMLC8pb"
    "XPIZofkDN2DXPxsMFRZnV7i+sLBti6F/59M79O826F9s3VAlfrZ1zfuFBbu9sSLm+siG9rUNQ4XBjM/YcQi+44IFW/lCioxFmbnM"
    "gcXGr7uZChZ7+xcWDk/SjqIfaOzgYoVmGtIdAtcLC5fL3BdW5bjC5cZhSIOK2XLvAwu9mRUiGYaxGawAHwTabPe3GrG3vbjQ+4au"
    "3kXJC+dqmqlwJ59LRLvtBQbbMiymTWjfGcAmO6tBBI4zM0gb90UG28SIL00Fe4vkFne3Byzf7vYKUA3Hk9Bgig4Ls4PrMPBGeOoO"
    "sDBwCgduJjbYyZz41K5wpYFPEKO4y30ALw6N+8GGrx77b8A2Lwedk5ltpoED5xMcDKNg4GaaJ1ZsILV27OEkzgmO/iT2Eh1mo5KO"
    "RXTuBqb9cpaY108C2zEVgB9MeFB6OvsZsDimHU4g1aW76qYfoTfdvel+4eFcaPZ0z6HhUpa7Pl/NAjIOW3jcfDdR44UHy9Xo1mzb"
    "Ajub2PY0hYsb8mlCN4cBnAAe5hcezCJCiFkAPNzB2g2tRujj5GpilwUPh39sStgX/Rv9eUxnRxAnOWK6ggcz2NB2Q5dOFxOYaxoY"
    "9m7BR6Nf7fKFhyvwCWY08G0Nu12G+xvmuhYWi9PddKoDXt60FuHDwqbsOgKNhOg6V8LKTnOdQEu7nkBvM5mGTJgouonqlwEAAcLw"
    "Or1xGI5NmPYSmuxWMSr+eAFibszsfig2dTZ0xq31vkh8/IgfhLA/GLA0g/IV9AkO39BtKsD4Mgjp50UIM0G4L9Pu+NJtJJDU/fRF"
    "GBJG6/HaD0SYAoR6deFvuvRY590IIPeBvzNHfvYDEaMfnJG7vVD5btce99Q7Ady0OKDLg5nzYoTdXMRVFgVjod0Ut8EFM3zxAwxl"
    "sruDj0mQMO2LYHO48wrBtgtYtc0boNTNDSJAcIvqL0oYFMDzHTqp4UFjSDRg1U7QC4jp5t/kRQlxT4KAk4HcMGUOVfhZDQ7GcGi2"
    "ByWWhQyh+Ja+4a6nx9+h8o5qEQZ4KI34/lI2UWL3ADy3tstYf9Hapx1wyJ52nvCwZlMewBhKyBclDoO0TT9pdht+zswA8bcihJxx"
    "EIUS5mbhnxWBjllP/NoijE+qnR3OOV+UcLuNZMJcXaCvqVCgy5KMhnB0M7FY6Z4v7sFMJ6zNg7xB02EQHSmQ2dp6caIzdr4M51wx"
    "JwwH1nphioYzcn5wwjbcG91CeGVbcoRydtQARoHf98hgPkDh3nrROYeRnosrMbU4XDOA+BCbCinsb2ajkoV7cddxEX1vhs5wzsLj"
    "SaSw6zsZ9EK62coCjw4E9dg/LvgygEmoOBmrLnoaP7RQHVc3AdQtStfzQMUw5w0L9ZwmPp1coPv10OJD7Nhx4Q9WWHzRO+19DXpk"
    "7mFyYBYQxuF2OV+wsBML8B2TWWY/K2dRRtyW1iLUMe/d5EGLaTot4fmUyOwZCCDac5RB4Nrte4tftJCutDCTHQny8BgTGXHDjft1"
    "KDC0UzmIFma4OKlpYBpX7ElIxDVDaQPDNC6MqSOn/qKFKlVqGbI0Ml9I1KZn+UCfSQftSCUPWhxDwIjX1E46JK3B6EvczGOaSY0b"
    "pu6rB1qsL1o4dsbVmEKGrtiCAs4X02khtzDjOgouPI9rRO7wOkql8/RbYL8xj4cJT1Thrgfh4fIcJuw3zvwJajbt97QHLywam4P5"
    "a9zsvhUowAwYa5u1yn0Aw+P7npnnRu4cEYXbjzB33sydfzKP7hlRal5szrw1YtrNHKgzOu/uib6IofQg3TPAy4wgVnsYKCpZihVB"
    "2QsZFgDBWxpgw71lUnuZufiRMVZgsk/MMAzXcrSIYRli+qkJk4JB+VBjgsawe0F8YQYD9zqJwG75kT/aVcdud+JjooaklMssxZ0r"
    "DN5i0aE/WYlQhxM2DE92huIIMdyVHOIXnGyvmCctn7jhJnsQ8wrRp4eaI2RZytQEGUJfTNgSN0xS4IabbGj/MPOu5ARqs5i49tkJ"
    "eIkbm3ubdqlxMMP2DwAxzUE+dxVK5vHb3C9ueP68QLyC55rFWVzefIChcprxUhV7UcO0p73ZvUWY7zhEom0SxVwd3yjjCrVwmw10"
    "+JAJMxbLgwBndtvhuqZntStwQx/cMJgKp3mZlGzG5yYrDsViE7B33e/lixuuEEJXEL/gGeSCRgJ4BFhpXnjIAxyT+VPvHR+YJsU+"
    "zRENeuHDBGU8fEUXIo1rUdiAOVCQZ5tR7yCT0ZggEDnsPsB7GTYH9theOzqcsFQ3YtT1GKwXcjgJOtNdQP83sMQpqwEjihB1XaIO"
    "oeOQ4esWPn6D9UnnHWbYELQb8MlPtDEsporbjOBhcuVIR5N2s713em+IJXZ4gBxSuhM1ufSDrLwRfw6Ach/SfYkdpoygy5oie/HF"
    "gwA0AGwZ6YeemOdf+oKHHSYsePZEIGbBjr+gAwx/I6hDrv8FjznJHg1384uZcwf1uBnuSSYOZv7yshjTDiMkzsFowc3/CD32FObx"
    "OMEZlMQXPMTmBY2uVETHoJt2i1jDJJDiCOz+gsfyVH+h3sOE2DweyP/LVHgUAt+4gS94eNiANEGYh0ijLk5T/4hUxiH+DWfi9AGP"
    "Y04gNrcHydFlXh5Ji6eZoOMIy55tgL9ZSX/flnY04GZ0M2hfm5S4pAbOE8bm6LEf9DCnjPDSCe0JvwhKvCH8M78Yh+Fk0cNlRAqb"
    "Ie1AHwWMdzMdVe7NjPknT1kH8OgANKnNF81kSESUMFHGTPiwxESU/hBupJEmNlXeDMRB2266F+KHbx2WtEAYhiefyJljF5s2rsGh"
    "vgBixo4M0fYDrziEXtFCicWMKxwd0pdCEPfkAErnLRvJd81IAiDUGMMLg6yCENOnyC37pVr2BHKPwEirMYV2YullN4ZOsmAO0SDd"
    "kw6zJWBRjcnWbUTpBJHMW914OjjyllR7uv/R8grqa6DIRDUJMTezkEnw8As8vMBxGdCMNwaZHpSAietY3RC6MTN2+LXudYlLSFv9"
    "gRGRzVRVSfs6ptGCB6HskJN3ZOwvHbpMJGgqy0sQjIyW+YOSf+hJ/ph+4MIIIzr5NysrQ+KBFgg2xrfDNBv1PXOA9y2XbGe0Eccy"
    "7xOLqmM185LKmm5ol1EEiD5JIPAKTZSSOsHdlxM44nkI04fOqoJsakviiCdrIJGbbz2s/9CqdY0sApK9FsdUpC/nAZKlLO84yKEP"
    "mYxSR8qrpOY8O31Kqa4VKwktFsZ2ZTQN6AjjNBHnKZu4Wgrc08maFnOYy/+660kseqHkzkxpN73iyFDXw83FigFJyP5kMaOx9OPr"
    "Bn/l5ZmTFqUsRxKOUOZJMBmoqfwtGH96Viq8W1TM65FrkqDtAROz/q4kthFWe1SkrKPBOzXmz2ZFgNxCEwPl+GjYLe707UgVHBMP"
    "wxtwE/M3m5mNTLAXDBDAXap2FD2SDAVctURQwslMmnR4iNtJCezkMpEmCXNOBwRSKISTnU65EXXHZLDYb6LquhlkbYa4hBORzsTA"
    "KWgUAC/m8yBnJg/JskVzfu4LJ6sr4gpxcwUgKOJNryOC4R9k1f08kRgknBxGBp4PsApILz0b3YBfKmLMe0leEk72YMa7TJWxCOfV"
    "2FnEenpn0DDMopFpE06OKU/AnrOYMLpFFJFF/msmO+9Jzn6pEAvPJqziSsbIDidseSOtcVms8NjtvDmNqbSwrhuh30F/Jk15Fb3e"
    "sUTPc2wdf/7jH0FYabRpyF/bNG5xisAwxpZ2iQvZIvO0xvIY2zQEv+6VUVYowSdP1mGVWeJgKMw2DZJzS3mDgqBq0rwGmZHqtwCq"
    "WOIVf6ykBYXYknzXJMaPxcQbiHKZjzjQLPK87HpAUWqwJoXs72nTUCiE2VV4XHNovGISTiSSveFgPG0aC4GqT3PeYupFlmFJumZd"
    "6P4QIo0s62HdUJnfegQ9Wce6EPxbju3Emjux0j2rJLXJiB+WpNobijhZO5KujGj0dECdMgEstQ6m7ym1yMhIS+E1nawdiPRiketi"
    "+5Jl7izGuj9q5HtRxnS+l20mk3xV2LFN0V/ACI6hMVYEdTQYOHisGLjrET866+kbss4yKkAhyejp0q68c+D4YNXx89OpkXma+xdA"
    "olexOtEdeO+u8TB1frFiTjaVOLsJRevJGdm8iH39KNYPcZOlWK9GdCJsIISHXKSRJsKofrJktSJHejo11kqKgfT8dL4KNnYzaTrQ"
    "Onfa8s+dGtRac0SDtVQUVRQ3YCci2Rv1IMNeJFk7yZG00ctENIElVP5bis0wjUq1CGtCUnqyWj4SUjUtFVlGY0q0wJ9Ltrkofful"
    "ByIyMCbxShAZimzk6qwE9cvFzp+kxfNBcsmaDMVE7NXYz4Jbk99WjfQol2TJ7iRkNgBTyOobpI3fVo0hX3oxpjYNPCxDAYM70+zB"
    "7D3BwddwGT4FSh92fdhpDWagk0Q2mZJeNdx1kheZoLIb26FQQGb9Y7WkOokOdn8rFRvkYlNyWXQJGayY8PsSHdHlILRxTRvfaeOD"
    "JSUlKzV/CrFO7UjGHI2R68yGj45uegCdF4LHiw++FxRUhLGrMlKMrLKRWwrO4FzGA1mGHaTePQOBD2rZ6aFJc9lRIE3rWcRNhDjs"
    "z/P2COQvzqou5nbrklVFxw1arZ4ybGe+L4N9bnOyy24ob9y7WNDqseP4n2YNA0F0KflHCMaoDl5rYn8T2y6iSHT+2qxxaOJKMFss"
    "IQgpgEmlGYdNaGzWIOeoDF/XKh5ks00KvWWN1XYlo0vvSjejpCTsxCL0MBfXWb0Fh51VWOrb4RUqY6jFoKIsdiXDWS2Qyj7Ew+pP"
    "UiBAVt78PMx2v90aF+hS8QDvIHNnM5or1aT6xYhJ1tPV/TBTijKOiQ5D9pNqFP3briEMcdyNBHJd1rQ2CRxlpoEelQckVpLVg5AZ"
    "BzaQ6yDjVS57MUxKlPDy6KWCz2Q+Lhngc56GVW2sRyZM+GVekobsaJJMtSZiRCcY6M/vG0aM2b7lU+Q2wtqo55rgkQ8mO9m5kDih"
    "TCTd1pkpZbOEMBAPf85KWH+BInobJpkTsF6eQqSRanZeziTDUQxJpNiku3waGKmkR24jka8xDfSqiLwNG0qiyDstkK15dhDMiSRz"
    "cjN/9Ti5vyXYNvG1ZGI/LeJCzdMbqSNiX4eOuQ9qVzZsuHdEPMvERjb9g7eJsbp0GZs4oXP/2rBxueWdfUds11xps8zJ5vitwHp+"
    "TAITNi/V5h2H4JXbxf7l+XZskIHLjkylX187GWk2du1sF6XlMpywgAiticRIs57F+CAsel4WQ4kVlfu3jIUP/SQ5wcVGRdec3wKs"
    "w8ekc0CPF0tumzTlItcpm4we0cKnlB9+g73uhwUvZRf06ux5L7RQXr6rGfuEmWgcUi/K9Xu97iemOEz4HHHaobmg0WqxmY5VbB10"
    "lcl+2mWu9O+QOjRDG052yHSDuXoqKEOy7HMJV6X1/eIAL7e7M5tLvPDdKinGnZ4ZfaQeXa6sHV12dOpbP7G/QGYq2Zh92W8V3dbZ"
    "0rlzG+dlKuYi4R6NCWA1GGw4TwUUk0xtRqb7WXz1/h70Ay6on5NNfTMD0Gyyhmy5ZIey+DrYFi9ZWfboQBupGgXpepjM7EunmcXX"
    "tjL1Pcy5hSXy6W0QIxOJALJ5sxuTLIlm88At35EvHfwhAPIRspNeUb73n5s2GA06Xcpq/mbMKqydsmeMCcEqEwYxInDbOwN11gOE"
    "LZDeU/3kH+5/4EMaE5R9YNPKFunsNJJMtYgZ3pKayexg+T/bRcIZuotDFZyh/U42h6ms94sMlixYN02UDCcpl13NBRrZfBmqt0gJ"
    "K/u9DimPAZ/d3q6NPb49Pr1eCGxEtoEiFvKB3r70IYUal4UDJ6Th40ZLEoFVxs2eAFU23mXZpLFb0d0tq6Yt+6UOFOKwurU7XV/i"
    "RpL8/ew02/ktd4ftpB/ekWQ+uLGeZik2LffsW8neicY2ohOF5Kdk0iQbsckQ96RZ3MPubP4gO6uMFhI5MrIZebLOECO/OFmlkZ15"
    "1mAomJXXRtI/Hlhk/3W/9M84ft1U2XlZKsrKq1nv4utFNl707BJVJqoj28z9AYv+tG1cZr+SNby5+Q4qpkEIxAcrztqj6JDIcZnn"
    "RX0DbRLsXvBCCWx/Zg1qbyJmtm1clte93gJXMBhvL/uaveB8OjYlvOtf2zYGC+aeq18S/nu+z4DIGHnVXB/omItOpvO9xWEOtrOG"
    "fPBf0SQhWrVfdFZshWniIL8QTkMZja9G/SR2eByTnnAxZbiM/Fkkgl9ak7k9sUM13wtl71/jky6n0kgwAHkzDi3wOGxbc1oeuXKf"
    "+PZq9auAw5nMGVkpaVkOUT4siaRh5TuEgWxJCX5LfgolpuJw2LY3zbZPdn9tMomMQpzc/uncEDYBOpuPZgPJLuWeBFrjsxJwBA9+"
    "aD676cnhKd/NuOGQJBBWzDsD0ASQS2bI+5mBYIddDV4cYRjDrpx40vFWSeYiUez9Dqh3GmTC6k5WuxYrAY4B4238ks73GnOycdgx"
    "gA/HWI/1OgAKdKBlHwTZZEqjdQtvpPgYxY0XhaOW8Y/f9HoRJN2unM5eTR35sOQyGkleO6Z5Y4/d+P5i7ewA8xdpl9EDerhaPkCT"
    "fLVIBLmT1YGdLPbKJgK5LV9E0X14/qJvw2j38jPbpwXRzTazRAzQGffHAxX0lEj0Xv+ld0NWvmFQPqBgGLgZdShNR+5Ph7mns0CC"
    "wRkuw8bD9aoAe8yg8QyBEKJ5oflitWNlX7+o7BRa+7fLfGfbv8xcNAutl20fm5YB7vwLIjffDa6VpHoD6F5GtJuhHt5XvfXWng7Q"
    "KSJh7+BJEmAxkdl833VfFJlE17CkpNKZA13mXyTTdtJthSJeqd7sw0J5cPFBsfNjsKjGKsqpVirCiB0VeK0xiTxOJmW1eGcH1eQS"
    "xhuGfEuLngRmyxJI/JVco7PTSXrOF0f8nQUsd7NQ7cycZBcXe2jywQX09am2Nu46Sr4tn1E1RgPsAmcM5g/t+tt4Lvmec3oBIWTf"
    "mz0g6bkutcyhvf1UW4WNLjLZYe9wpChIJJc/9NtZd97HbLpHvvfkIwsZPIm5ej49Iah7K0l7mzdOY06pzlCDMCD9IX1/yUqkVvvQ"
    "01Xzxubrh2P6iz6iTbv1fATdYH7xgUdVN0og8bZyNvZtvk492aGpl/WK5cEwaoPx8vmvzRvKe/LgAolzY9/g4cvizWNYyr75VXbd"
    "60mTpJsmMTXzHYvw/dnbf375LMYDdVIE+by5kfk/bAvQIFMLTEa68Z6BRzwpWVRpvGpmDwmotG/7xsjmoZ3uUJIL63zIctm4tIUV"
    "/YITfwbc2V7N/pFJRznYpeeAKHzTsh7a1NuhTnHdMxsaVza+5MsOyRj/hzkdd36TWMBH9uk9r7DYTXHvLxvibUwTjzIaX2fkWyGP"
    "0Ha1hWkmOm8NdnrxBE+4ssXTQgAwmt5nknEO2P+eJHoiys3H/4M8rb8XvYsxOTBB85moN5z9IIoSCr158SJEURYwvHa22RfGJvUM"
    "5rJ/QxhSSP2DCcLO9njVdtjjhibbs1h7I6Lo4MNfN2bY3s2KgYEDmAmlb/A+u/byqHuzxUDzqbj3OSj/1RbmF4MQPTS5LyLKHXx/"
    "vhdL6uswi5LDN1DeF3by7Wt/Ky7dCRMkgM07BEE3sRtLPaW+7Ofiv3GwWGpKSFmzp6dIDvluSnOwQ3v5ImG1OiHF/vf/LelsPw=="
)
_t = json.loads(zlib.decompress(base64.b64decode(_PACK)))
ZONES = _t["zones"]
RATES = {d: {z: {c: [Decimal(x) for x in row] for c, row in cls.items()}
             for z, cls in zs.items()} for d, zs in _t["rates"].items()}


class Reject(Exception):
    def __init__(self, code, text):
        self.code, self.text = code, text


def money(x):
    return x.quantize(CENT)


# ---------------------------------------------------------------- account terms
def terms(day):
    t = {
        "disc": {z: Decimal("0.71") if z in "1234" else Decimal("0.67") for z in "12345678"},
        "fak": [(("50", "55", "60", "65", "70", "77.5", "85"), "70")],
        "amc": Decimal("112.00"),
        "fuel_cap": None,
        "waive_len1": False,
    }
    if day >= date(2025, 12, 1):
        t["amc"] = Decimal("118.50")
        t["fuel_cap"] = Decimal("31.0")
    if day >= date(2026, 3, 2):
        t["disc"].update({z: Decimal("0.695") for z in "5678"})
        t["fak"].append((("92.5", "100", "110", "125"), "100"))
        t["waive_len1"] = True
    return t


# ---------------------------------------------------------------- fuel
def load_fuel(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            pub = date.fromisoformat(r["published"].strip())
            eff = pub + timedelta(days=(2 - pub.weekday()) % 7)
            rows.append((eff, Decimal(r["us_avg_diesel"].strip())))
    rows.sort()
    return rows


def fuel_pct(fuel, day, cap):
    price = None
    for eff, p in fuel:
        if eff < day:
            price = p
    if price is None:
        raise Reject("E05", "no fuel index for pickup date")
    if price < Decimal("2.50"):
        pct = Decimal("18.0")
    else:
        pct = Decimal("18.0") + Decimal("0.4") * (int((price - Decimal("2.50")) / Decimal("0.05")) + 1)
    if cap is not None:
        pct = min(pct, cap)
    return pct


# ---------------------------------------------------------------- linehaul
_tables = {}


def rate_table(zone, day):
    if zone in _tables:
        return _tables[zone]
    live = [d for d in RATES if date.fromisoformat(d) <= day]
    if not live:
        raise Reject("E05", "no rates in effect for pickup date")
    _tables[zone] = RATES[max(live)][zone]
    return _tables[zone]


def linehaul(lines, table):
    """lines: [(rated class, pounds)] in request order"""
    total = sum(w for _, w in lines)
    brk = max(i for i, m in enumerate(BREAKS) if total >= m)
    best = sum(money(table[c][brk] * w / 100) for c, w in lines)
    low = min((c for c, _ in lines), key=float)
    for j in range(brk + 1, len(BREAKS)):
        extra = BREAKS[j] - total
        alt = sum(money(table[c][j] * w / 100) for c, w in lines) + money(table[low][j] * extra / 100)
        best = min(best, alt)
    return best


# ---------------------------------------------------------------- accessorials
def accessorials(codes, pounds, longest, t):
    out = {}
    if "LIFT" in codes:
        out["LIFT"] = Decimal("65.00")
    if "RES" in codes:
        out["RES"] = Decimal("128.00")
    if "LTD" in codes:
        out["LTD"] = Decimal("112.00")
    if "RES" in out and "LTD" in out:
        del out["LTD"]
    if "NOTIFY" in codes:
        out["NOTIFY"] = Decimal("0.00")
    if "INSIDE" in codes:
        out["INSIDE"] = min(max(money(Decimal("9.25") * pounds / 100), Decimal("62.00")), Decimal("410.00"))
    if "HAZ" in codes:
        out["HAZ"] = Decimal("48.50")
    if longest >= 240:
        out["LENGTH"] = Decimal("580.00")
    elif longest >= 192:
        out["LENGTH"] = Decimal("290.00")
    elif longest >= 144:
        out["LENGTH"] = Decimal("165.00")
    elif longest >= 96 and not t["waive_len1"]:
        out["LENGTH"] = Decimal("95.00")
    return out


# ---------------------------------------------------------------- one shipment
def parse(s):
    try:
        day = date.fromisoformat(s["pickup_date"])
        zip5 = str(s["dest_zip"])
        codes = set(s.get("accessorials") or [])
        lines = [(str(l["class"]), Decimal(str(l["weight"])), Decimal(str(l.get("length_in") or 0)))
                 for l in s["lines"]]
    except (KeyError, TypeError, ValueError, InvalidOperation):
        raise Reject("E01", "missing or malformed field")
    if len(zip5) != 5 or not zip5.isdigit() or not lines or codes - set(CODES) \
            or any(c not in CLASSES for c, _, _ in lines):
        raise Reject("E01", "missing or malformed field")
    if any(not w > 0 for _, w, _ in lines):
        raise Reject("E02", "weight must be greater than zero")
    return day, zip5, codes, lines


def rate(s, fuel):
    day, zip5, codes, lines = parse(s)
    zone = ZONES.get(zip5[:3])
    if zone is None:
        raise Reject("E03", "destination not served")
    t = terms(day)
    lines = [(c, w.to_integral_value(ROUND_CEILING), n) for c, w, n in lines]
    pounds = sum(w for _, w, _ in lines)
    if pounds >= 20000:
        raise Reject("E04", "volume quote required")
    fak = {c: to for group, to in t["fak"] for c in group}
    rated = [(fak.get(c, c), w) for c, w, _ in lines]
    table = rate_table(zone, day)
    gross = linehaul(rated, table)
    net = max(gross - money(gross * t["disc"][zone]), t["amc"])
    pct = fuel_pct(fuel, day, t["fuel_cap"])
    acc = accessorials(codes, pounds, max(n for _, _, n in lines), t)
    fsc = money(net * pct / 100)
    return {"linehaul": str(net), "fuel_pct": str(pct), "fuel": str(fsc),
            "accessorials": {k: str(v) for k, v in acc.items()},
            "total": str(net + fsc + sum(acc.values()))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuel", required=True)
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    fuel = load_fuel(a.fuel)
    with open(a.src, encoding="utf-8") as f:
        batch = json.load(f)
    out = []
    for s in batch:
        rec = {"id": s.get("id"), "status": "OK"}
        try:
            rec.update(rate(s, fuel))
        except Reject as e:
            rec.update(status="REJECT", code=e.code, message=e.text)
        out.append(rec)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"module": VERSION, "account": ACCOUNT, "results": out}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
