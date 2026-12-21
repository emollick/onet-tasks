# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-4102\_findings\_register\_7.3.xlsx

[Open the file](inputs/SEC-4102_findings_register_7.3.xlsx) · Excel workbook, 7 KB

**Sheet: Findings**

| SEC-4102  Member Portal 7.3 - authorization test findings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tested 06/08-06/10/2026 by E. Ortiz. Sampled: 14 endpoints, not the full matrix. Dev status as of 09/10/2026 (T. Ramirez). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding ID | Title | Endpoint | Who can do it | CWE | CVSS 3.1 vector | Base | Severity | Evidence | Steps to reproduce | Impact | Fix | Dev ticket | Dev status |
| SEC-4102-F01 | Retired v1 API still answers with no ownership check | GET /api/v1/members/{id}<br>GET /api/v1/claims/{id} | Any signed-in user | CWE-639 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | 6.5 | High | X-04, X-05 (MBR2), X-06 (HR1) | 1. Sign in as MBR2.<br>2. GET /api/v1/members/800104417 with MBR2's token.<br>3. 200 with ALPHA's demographics. Same for /api/v1/claims/{id}. | Any portal user can walk member and claim numbers and read other people's PHI. Both IDs are sequential. | Remove the v1 routes from nginx and the v1 controllers from the build. Nothing in the SPA calls them. | PRD-1902 | Fixed in 7.4 - v1 retired |
| SEC-4102-F02 | CSR can grant portal roles | POST /api/v2/admin/users/{userId}/roles | CSR | CWE-862 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N | 8.1 | High | TC-0118 (CSR1) | 1. Sign in as CSR1.<br>2. POST {"role":"PORTAL\_ADMIN"} to /admin/users/U-90219/roles.<br>3. 200, role changed. | A CSR can make any account, including their own, a portal admin. | Require PORTAL\_ADMIN on the method, not just on the menu item. The class-level rule lets every staff role through. | PRD-1903 | Fixed in 7.4 |
| SEC-4102-F03 | Members can download other members' uploaded documents | GET /api/v2/documents/{docId}/download | Member, Adult dependent | CWE-639 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | 6.5 | High | TC-0061 (MBR2), TC-0062 (DEP1) | 1. Sign in as MBR2.<br>2. GET /api/v2/documents/558120/download.<br>3. 200 with ALPHA's enrollment form, full SSN visible. | Enrollment forms carry full SSN and DOB. Doc IDs are sequential. | Check that the document's member is the caller (or a dependent under 18) before streaming the file. Return 403 otherwise. | PRD-1904 | Fixed in 7.4 - owner check added |
| SEC-4102-F04 | Access token still works after logout | POST /api/v2/auth/logout | All signed-in roles | CWE-613 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:N | 4.8 | Medium | X-11, X-12 (MBR2) | 1. Sign in as MBR2, keep the token.<br>2. POST /auth/logout.<br>3. GET /me with the old token. 200 until the 8-hour expiry. | A token lifted from a shared machine stays good for up to 8 hours after the user signs out. | Add the token's jti to a deny list at logout and check it in the auth filter. | PRD-1905 | Fixed in 7.4 |
| SEC-4102-F05 | Employer HR can open another group's roster | GET /api/v2/groups/{groupId}/roster | Employer HR | CWE-639 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | 6.5 | High | TC-0084 (HR1, group 2207) | 1. Sign in as HR1 (group 1041).<br>2. GET /api/v2/groups/2207/roster.<br>3. 200 with names, DOBs and SSN last 4 for group 2207. | One employer can pull another employer's workforce. Group numbers are four digits. | Compare {groupId} with the caller's own group in the service layer, same as GET /groups/{groupId}. | PRD-1906 | Fixed in 7.4 |

## SEC-4471\_burp\_export\_uat\_0914-0915.xml

[Open the file](inputs/SEC-4471_burp_export_uat_0914-0915.xml) · XML, 683 KB

```
<?xml version="1.0"?>
<!DOCTYPE items [
<!ELEMENT items (item*)>
<!ATTLIST items burpVersion CDATA "">
<!ATTLIST items exportTime CDATA "">
<!ELEMENT item (time, url, host, port, protocol, method, path, extension, request, status, responselength, mimetype, response, comment)>
<!ELEMENT time (#PCDATA)>
<!ELEMENT url (#PCDATA)>
<!ELEMENT host (#PCDATA)>
<!ELEMENT port (#PCDATA)>
<!ELEMENT protocol (#PCDATA)>
<!ELEMENT method (#PCDATA)>
<!ELEMENT path (#PCDATA)>
<!ELEMENT extension (#PCDATA)>
<!ELEMENT request (#PCDATA)>
<!ELEMENT status (#PCDATA)>
<!ELEMENT responselength (#PCDATA)>
<!ELEMENT mimetype (#PCDATA)>
<!ELEMENT response (#PCDATA)>
<!ELEMENT comment (#PCDATA)>
<!ATTLIST host ip CDATA "">
<!ATTLIST request base64 (true|false) "false">
<!ATTLIST response base64 (true|false) "false">
]>
<items burpVersion="2026.8.1" exportTime="Tue Sep 15 15:36:47 EDT 2026">
  <item>
    <time>Mon Sep 14 09:06:21 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.mbr1","password":"********"}]]></request>
    <status>200</status>
    <responselength>622</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:06:21 GMT
Content-Type: application/json
Content-Length: 325
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: 09c6ce3c0ccee0ed
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS05MDIxMSIsInJvbGUiOiJNRU1CRVIiLCJpYXQiOjE3ODkzOTExNzcsImV4cCI6MTc4OTQxOTk3NywianRpIjoiNzA1ZmM2YTZmYjc5In0.9W81FsvCGm6zIw9WieSbbx-3pN1xx68QkEJ5INvzwLU","expiresIn":28800,"user":{"userId":"U-90211","role":"MEMBER"}}]]></response>
    <comment>LOGIN MBR1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:06:26 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.mbr2","password":"********"}]]></request>
    <status>200</status>
    <responselength>622</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:06:26 GMT
Content-Type: application/json
Content-Length: 325
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: e00e5647e88a209a
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS05MDIxMiIsInJvbGUiOiJNRU1CRVIiLCJpYXQiOjE3ODkzOTExODYsImV4cCI6MTc4OTQxOTk4NiwianRpIjoiM2ZmZjA0N2EzNzE2In0.mjXBghtsVSi2zVIBj9Z4o8me2MD60tXTtCnwMZwiC9I","expiresIn":28800,"user":{"userId":"U-90212","role":"MEMBER"}}]]></response>
    <comment>LOGIN MBR2</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:06:37 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.dep1","password":"********"}]]></request>
    <status>200</status>
    <responselength>629</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:06:37 GMT
Content-Type: application/json
Content-Length: 332
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: faf0c921a07598d6
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS05MDIxMyIsInJvbGUiOiJERVBFTkRFTlQiLCJpYXQiOjE3ODkzOTExOTEsImV4cCI6MTc4OTQxOTk5MSwianRpIjoiOGFlMzcyZmFiNGYwIn0.r_y4fQh-V-NSmSeH7C7uzZXu2GgnbEJgxUP5LxkFyHU","expiresIn":28800,"user":{"userId":"U-90213","role":"DEPENDENT"}}]]></response>
    <comment>LOGIN DEP1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:06:49 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 44
Connection: close

{"username":"uat.hr1","password":"********"}]]></request>
    <status>200</status>
    <responselength>634</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:06:49 GMT
Content-Type: application/json
Content-Length: 337
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: 4a07e07b24dcbb71
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS03MDAzNCIsInJvbGUiOiJFTVBMT1lFUl9IUiIsImlhdCI6MTc4OTM5MTIwMiwiZXhwIjoxNzg5NDIwMDAyLCJqdGkiOiJiZDllNjJiMjA4ZGIifQ.HbL1Aa_dN5REQ1tPsi0UpHoTzbCQXELwxKEaPJB1yvs","expiresIn":28800,"user":{"userId":"U-70034","role":"EMPLOYER_HR"}}]]></response>
    <comment>LOGIN HR1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:07:01 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.brk1","password":"********"}]]></request>
    <status>200</status>
    <responselength>622</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:07:01 GMT
Content-Type: application/json
Content-Length: 325
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: c6128622a0c72b58
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS03MTAxMiIsInJvbGUiOiJCUk9LRVIiLCJpYXQiOjE3ODkzOTEyMTQsImV4cCI6MTc4OTQyMDAxNCwianRpIjoiMGMwNjY1ZGY2OWE0In0.kaK1_I7XsrZmgmRMCH_MX1gjhvF0zcQulupPYcwMfLc","expiresIn":28800,"user":{"userId":"U-71012","role":"BROKER"}}]]></response>
    <comment>LOGIN BRK1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:07:06 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.prv1","password":"********"}]]></request>
    <status>200</status>
    <responselength>627</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:07:06 GMT
Content-Type: application/json
Content-Length: 330
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: 0d36f9c92febe156
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS03MjIwOCIsInJvbGUiOiJQUk9WSURFUiIsImlhdCI6MTc4OTM5MTIyNiwiZXhwIjoxNzg5NDIwMDI2LCJqdGkiOiI5YTA0YjYxZDhmZjcifQ.90j22vQ0PAySwTtNRppM99hgTqSGBQ0ZiqYTJylr2rs","expiresIn":28800,"user":{"userId":"U-72208","role":"PROVIDER"}}]]></response>
    <comment>LOGIN PRV1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:07:13 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>
    <path><![CDATA[/api/v2/auth/login]]></path>
    <extension>null</extension>
    <request base64="false"><![CDATA[POST /api/v2/auth/login HTTP/1.1
Host: portal-uat.chartiersba.com
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0
Accept: application/json, text/plain, */*
Content-Type: application/json
Content-Length: 45
Connection: close

{"username":"uat.csr1","password":"********"}]]></request>
    <status>200</status>
    <responselength>615</responselength>
    <mimetype>JSON</mimetype>
    <response base64="false"><![CDATA[HTTP/1.1 200 OK
Server: nginx
Date: Mon, 14 Sep 2026 13:07:13 GMT
Content-Type: application/json
Content-Length: 318
Cache-Control: no-store
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Request-Id: fe225eb814ea6469
Connection: close

{"tokenType":"Bearer","accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwb3J0YWwtdWF0Iiwic3ViIjoiVS0xMDA3NyIsInJvbGUiOiJDU1IiLCJpYXQiOjE3ODkzOTEyMzEsImV4cCI6MTc4OTQyMDAzMSwianRpIjoiMTY2Nzc1OWI1ZTQ5In0.4g6HScLmUtkRTCctxOuJOAiPE6fdKMTCS3nX7FQq12Y","expiresIn":28800,"user":{"userId":"U-10077","role":"CSR"}}]]></response>
    <comment>LOGIN CSR1</comment>
  </item>
  <item>
    <time>Mon Sep 14 09:07:28 EDT 2026</time>
    <url><![CDATA[https://portal-uat.chartiersba.com/api/v2/auth/login]]></url>
    <host ip="10.40.12.31">portal-uat.chartiersba.com</host>
    <port>443</port>
    <protocol>https</protocol>
    <method><![CDATA[POST]]></method>

… (the rest is in the original file)
```

## SEC-4471\_test\_plan.docx

[Open the file](inputs/SEC-4471_test_plan.docx) · Word document, 38 KB

Chartiers Benefit Administrators, Inc. \| Information Security \| SEC-4471 \| Rev 1, September 10, 2026

| **Role**      | **Name**                                                            |
|---------------|---------------------------------------------------------------------|
| Test lead     | Christine Luna, Application Security                                |
| Tester        | Emeka Ortiz                                                         |
| System owner  | Tunde Ramirez, Portal Engineering                                   |
| Authorized by | Edward Graham, Director of Information Security (signed 09/10/2026) |

#### 1. Scope

The question for this test is whether each type of portal user can reach only what the permission matrix says they can. In scope: all 33 endpoints in matrix v3.2 on portal-uat.chartiersba.com (10.40.12.31), build 7.4.0-rc2, plus retest of the five findings in SEC-4102. The API is Spring Boot 3 behind nginx. Access rules are @PreAuthorize annotations on the controllers; ownership checks sit in the service layer.

Out of scope: the browser front end, the production portal, the identity provider's MFA flow, denial of service, and anything on the claims platform behind the API.

#### 2. Rules of engagement

- Window: September 14 and 15, 2026, 8:00 am to 6:00 pm. UAT only.

- Use only the test accounts and records in the UAT seed workbook.

- Writes are allowed on seeded records. Put roles and bank details back afterward.

- Stop and call Tunde Ramirez if anything reaches a production host.

#### 3. Method

Each endpoint is called through Burp with each persona's own token and once with no token. The request stays the same apart from the token. Roles limited by ownership get a record they own and a record they do not. Follow-up requests (X numbers) cover write-backs, profile fields, sessions and the v1 routes.

#### 4. Calling a result

| **Result**   | **When**                                                                                                          |
|--------------|-------------------------------------------------------------------------------------------------------------------|
| Pass         | The API did what the matrix says, including the Notes column.                                                     |
| Fail         | Someone got data or an action the matrix does not give them.                                                      |
| Defect       | Someone was refused something the matrix gives them. Not a security finding. Goes to Portal Engineering as a bug. |
| Inconclusive | The response does not show either way, for example a gateway error. Needs a re-run.                               |

Group failures by cause. One missing check on one endpoint is one finding, however many personas trip it.

#### 5. Severity

Score with CVSS 3.1 base metrics: Critical 9.0 and up, High 7.0 to 8.9, Medium 4.0 to 6.9, Low below 4.0. Then apply the floors below. CVSS alone rates a single-record PHI leak as Medium, and we do not.

| **Floor** | **Applies when**                                                                                                         |
|-----------|--------------------------------------------------------------------------------------------------------------------------|
| Critical  | An outside user (member, dependent, employer, broker, provider) can gain a staff role or redirect a claim payment.       |
| High      | PHI or PII about someone else is exposed to a user not entitled to it, or money can be released above an approval limit. |

Record both the base score and the final severity.

#### 6. Release gate

New with 7.4. An open Critical or High blocks go-live. Medium is fixed within 60 days and Low within 180, and neither blocks. An inconclusive case has to be re-run before go-live. The go/no-go for 7.4 is Thursday, September 24, 2026, chaired by Sandra Chavez, Release Management.

## emeka\_handover\_notes.txt

[Open the file](inputs/emeka_handover_notes.txt) · text, 2 KB

```
SEC-4471 handover - Emeka - Tue 9/15/26, 4:50 pm

- Capture is one Burp export, 425 requests, in the order I sent them. Base64 is off so you
  can read it in a text editor. Comment on each item = test number + persona.
    TC-0001 to TC-0387   matrix cases, EP01 to EP33 in order
    X-01 to X-21         follow-ups outside the matrix
    LOGIN ...            the sign-ins at the start of each day
- Object IDs are in Jennifer's seed workbook. Everyone was run against the 1041 / ALPHA
  record. HR1, BRK1 and PRV1 also against the 2207 / DELTA one where it made sense.
  MBR1 also against both dependents, DEP1 also against their own.
- I have NOT called any of these. I sent them and checked the capture was saving, that's it.
- How this API says no, from last time:
    most controllers    403 with ACCESS_DENIED
    PDF endpoints       302 to /login when there's no session
    messages            404 so you can't tell the thread exists
    older ones (EP06, EP25)   200 with success:false and ACCESS_DENIED in the body
- Anything that came back 5xx I did not re-send.
- EP30: $150 for everybody, then CSR1 at 2,500 and 4,100, ADM1 at 4,100.
- X items, short version:
    X-01 to X-07   MBR3 profile PATCH with extra fields, then sign in again. X-07 puts the role back.
    X-08, X-09     look at EFT on 25-9000262 after the EP26 cases, then put it back.
    X-10           CSR1 view of T-30418 after the EP13 cases.
    X-11           a second document, no session.
    X-12 to X-16   v1 routes.
    X-17 to X-21   old token, edited tokens, logout.
- Passwords were starred out in the export before I saved it. The tokens die
  when Jennifer wipes UAT tomorrow.
```

## portal\_permission\_matrix\_v3.2.xlsx

[Open the file](inputs/portal_permission_matrix_v3.2.xlsx) · Excel workbook, 10 KB

**Sheet: Matrix**

| Member Portal API - permission matrix v3.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Release 7.4  \|  Owner: Selam Diaz, Portal Product  \|  Approved 09/03/2026 (S. Diaz, C. Santiago - Privacy) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Area | Method | Path | Since | Public | Member | Adult dependent | Employer HR | Broker | Provider | CSR | Admin | Notes |
| EP01 | Account | GET | /api/v2/me | 5.0 | X | S | S | S | S | S | S | S | Own profile. |
| EP02 | Account | PATCH | /api/v2/me | 5.0 | X | S | S | S | S | S | S | S | Editable: email, phone, mailingAddress, paperless. Everything else on the profile is read-only. |
| EP03 | Member | GET | /api/v2/members/{memberId} | 5.0 | X | F | S | G | X | X | A | A | SSN last 4 only. HR: demographics and coverage. |
| EP04 | Member | GET | /api/v2/members/{memberId}/claims | 5.0 | X | F | S | X | X | X | A | A | PHI. Not for employer or broker users. |
| EP05 | Member | GET | /api/v2/members/{memberId}/id-card | 5.2 | X | F | S | G | X | X | A | A | PDF. HR reprints cards for new hires. |
| EP06 | Member | GET | /api/v2/members/{memberId}/accumulators | 5.2 | X | F | S | X | X | X | A | A | Deductible / OOP. Providers get this through EP24. |
| EP07 | Member | POST | /api/v2/members/{memberId}/dependents | 6.1 | X | S | X | G | X | X | A | A |   |
| EP08 | Claims | GET | /api/v2/claims/{claimId} | 5.0 | X | F | S | X | X | T | A | A | PHI. Provider: billing TIN on the claim. |
| EP09 | Claims | GET | /api/v2/claims/{claimId}/eob | 5.0 | X | F | S | X | X | X | A | A | PDF, PHI. Providers use remittances (EP25), not EOBs. |
| EP10 | Claims | POST | /api/v2/claims/{claimId}/appeals | 6.4 | X | F | S | X | X | T | A | A |   |
| EP11 | Claims | GET | /api/v2/documents/{docId}/download | 6.0 | X | F | S | X | X | X | A | A | Uploaded enrollment forms, student certs, COB forms. |
| EP12 | Messages | GET | /api/v2/messages/{threadId} | 6.0 | X | P | P | P | P | P | A | A |   |
| EP13 | Messages | POST | /api/v2/messages/{threadId}/replies | 6.0 | X | P | P | P | P | P | A | A |   |
| EP14 | Employer | GET | /api/v2/groups/{groupId} | 5.0 | X | X | X | G | B | X | A | A |   |
| EP15 | Employer | GET | /api/v2/groups/{groupId}/roster | 5.0 | X | X | X | G | X | X | A | A | SSN last 4 only. |
| EP16 | Employer | GET | /api/v2/groups/{groupId}/roster/export | 7.4 | X | X | X | G | X | X | A | A | New. CSV of EP15 plus address and salary for life volumes. SSN last 4 only. |
| EP17 | Employer | GET | /api/v2/groups/{groupId}/invoices | 5.0 | X | X | X | G | B | X | A | A |   |
| EP18 | Employer | GET | /api/v2/invoices/{invoiceId}/pdf | 5.0 | X | X | X | G | B | X | A | A |   |
| EP19 | Employer | PUT | /api/v2/groups/{groupId}/contacts | 6.1 | X | X | X | G | X | X | X | A |   |
| EP20 | Employer | POST | /api/v2/groups/{groupId}/terminations | 6.1 | X | X | X | G | X | X | A | A |   |
| EP21 | Employer | GET | /api/v2/groups/{groupId}/reports/high-cost | 7.4 | X | X | X | G | B | X | X | A | New. HR and Broker get the de-identified version: no name, member ID or DOB. Threshold \$50,000 paid YTD. |
| EP22 | Broker | GET | /api/v2/brokers/{brokerId}/book | 6.2 | X | X | X | X | S | X | A | A |   |
| EP23 | Broker | GET | /api/v2/brokers/{brokerId}/commissions | 6.2 | X | X | X | X | S | X | X | A | Finance asked for CSRs to be kept out (PRD-1873). |
| EP24 | Provider | POST | /api/v2/eligibility | 5.4 | X | X | X | X | X | A | A | A | Provider may check any member with ID + DOB. |
| EP25 | Provider | GET | /api/v2/providers/{tin}/remittances | 5.4 | X | X | X | X | X | T | A | A |   |
| EP26 | Provider | PUT | /api/v2/providers/{tin}/eft | 7.1 | X | X | X | X | X | T | X | A | Payee bank details. CSRs route changes to Provider Relations. |
| EP27 | Admin | GET | /api/v2/admin/users | 5.0 | X | X | X | X | X | X | A | A | User search. |
| EP28 | Admin | POST | /api/v2/admin/users/{userId}/roles | 5.0 | X | X | X | X | X | X | X | A |   |
| EP29 | Admin | POST | /api/v2/admin/users/{userId}/reset-mfa | 6.3 | X | X | X | X | X | X | A | A | CSR: external users only, never staff accounts. |
| EP30 | Admin | POST | /api/v2/admin/claims/{claimId}/adjust | 6.3 | X | X | X | X | X | X | A | A | CSR up to and including \$2,500.00 per adjustment. Above that, Admin. |
| EP31 | Admin | GET | /api/v2/admin/audit-log | 5.0 | X | X | X | X | X | X | X | A |   |
| EP32 | Admin | GET | /api/v2/admin/config | 5.0 | X | X | X | X | X | X | X | A |   |
| EP33 | System | GET | /api/v2/health | 5.0 | A | A | A | A | A | A | A | A | Load balancer check. |

**Sheet: Legend**

| Code | Meaning |
|---|---|
| X | No access |
| A | Any record |
| S | Own record only |
| F | Own record plus covered dependents under 18 |
| G | Own employer group only |
| B | Groups in the broker's book only |
| T | Claims and payments under the provider's own TIN only |
| P | Message threads the user opened or was added to |
| An adult dependent (18+) has their own login. The subscriber does not see an adult dependent's records, and the dependent does not see the subscriber's. |   |

**Sheet: Change log**

| Version | Date | By | Change |
|---|---|---|---|
| 3.2 | 09/03/2026 | S. Diaz | Added EP16 roster export and EP21 high-cost report for 7.4. EP21 note reviewed with Privacy. |
| 3.1 | 05/18/2026 | S. Diaz | EP23: CSR changed A to X (PRD-1873). |
| 3.0 | 02/09/2026 | S. Diaz | EP26 provider EFT self-service added for 7.1. Adult dependent split out from Member. |
| 2.6 | 08/21/2025 | S. Diaz | EP29, EP30 added. CSR adjustment limit set at \$2,500.00. |

## uat\_seed\_data\_7.4.xlsx

[Open the file](inputs/uat_seed_data_7.4.xlsx) · Excel workbook, 12 KB

**Sheet: Test accounts**

| Persona | Username | User ID | Role code | Matrix column | Linked to | Use |
|---|---|---|---|---|---|---|
| ANON | - | - | - | Public | no session | No Authorization header |
| MBR1 | uat.mbr1 | U-90211 | MEMBER | Member | Member 800104417 |   |
| MBR2 | uat.mbr2 | U-90212 | MEMBER | Member | Member 800220761 | Unrelated member |
| MBR3 | uat.mbr3 | U-90219 | MEMBER | Member | Member 800118802 | Spare member, escalation checks only |
| DEP1 | uat.dep1 | U-90213 | DEPENDENT | Adult dependent | Member 800104418 |   |
| HR1 | uat.hr1 | U-70034 | EMPLOYER\_HR | Employer HR | Group 1041 |   |
| BRK1 | uat.brk1 | U-71012 | BROKER | Broker | Broker BR-0312 |   |
| PRV1 | uat.prv1 | U-72208 | PROVIDER | Provider | TIN 25-9000117 |   |
| CSR1 | uat.csr1 | U-10077 | CSR | CSR | Staff |   |
| ADM1 | uat.adm1 | U-10002 | PORTAL\_ADMIN | Admin | Staff |   |

**Sheet: Members**

| Member ID | Name | DOB | Group | Relationship | Subscriber ID | Persona |
|---|---|---|---|---|---|---|
| 800104417 | ZZTEST, ALPHA | 1984-03-22 | 1041 | Subscriber | 800104417 | MBR1 |
| 800104418 | ZZTEST, BRAVO | 2006-11-05 | 1041 | Child (age 19) | 800104417 | DEP1 |
| 800104419 | ZZTEST, CHARLIE | 2015-06-30 | 1041 | Child (age 11) | 800104417 | - |
| 800104533 | ZZTEST, ECHO | 1979-08-14 | 1041 | Subscriber | 800104533 | - |
| 800118802 | ZZTEST, FOXTROT | 1991-01-09 | 1188 | Subscriber | 800118802 | MBR3 |
| 800220761 | ZZTEST, DELTA | 1968-12-02 | 2207 | Subscriber | 800220761 | MBR2 |
| 800220790 | ZZTEST, GOLF | 1988-05-17 | 2207 | Subscriber | 800220790 | - |

**Sheet: Claims**

| Claim ID | Member ID | Billing TIN | DOS |
|---|---|---|---|
| 260714402 | 800104417 | 25-9000117 | 2026-07-08 |
| 260714418 | 800104418 | 25-9000262 | 2026-07-10 |
| 260714431 | 800104419 | 25-9000117 | 2026-07-13 |
| 260715090 | 800104533 | 25-9000262 | 2026-07-15 |
| 260719983 | 800220761 | 25-9000262 | 2026-07-28 |
| 260718216 | 800118802 | 25-9000117 | 2026-07-22 |

**Sheet: Documents**

| Doc ID | Member ID | Type | Uploaded |
|---|---|---|---|
| 558120 | 800104417 | Enrollment form | 2026-06-02 |
| 558121 | 800104418 | Student certification | 2026-06-02 |
| 558122 | 800104419 | COB questionnaire | 2026-06-03 |
| 558977 | 800220761 | Enrollment form | 2026-06-19 |

**Sheet: Threads**

| Thread ID | Opened by | Subject | Participants |
|---|---|---|---|
| T-30418 | MBR1 | Question about my July claim | MBR1 + member services queue |
| T-30422 | HR1 | New hire missing from August invoice | HR1 + member services queue |
| T-30425 | BRK1 | Renewal packet for 1188 | BRK1 + member services queue |
| T-30431 | PRV1 | Remit 08/21 short paid | PRV1 + member services queue |

**Sheet: Groups and invoices**

| Group | Name | Broker | Enrolled | Sept invoice |
|---|---|---|---|---|
| 1041 | Tarentum Glass Works | BR-0312 | 212 | INV-1041-2609 |
| 1188 | Bellevue Millwork Co. | BR-0312 | 88 | INV-1188-2609 |
| 2207 | Monessen Tool &amp; Die | BR-0447 | 146 | INV-2207-2609 |

**Sheet: Brokers and providers**

| ID | Name | Groups / persona | EFT last 4 at seed |
|---|---|---|---|
| BR-0312 | Test Brokerage North | 1041, 1188 | - |
| BR-0447 | Test Brokerage South | 2207 | - |
| 25-9000117 | Test Family Practice | PRV1 | 6620 |
| 25-9000262 | Test Specialty Associates | none | 1835 |

**Sheet: Read me**

- UAT seed 7.4, loaded 09/11/2026 by J. Cruz. All people, SSNs (900-00-xxxx) and bank details are synthetic.
- Only the members listed here are loaded. Enrolled counts and invoice totals were copied over as is, so they will not tie to the roster.
