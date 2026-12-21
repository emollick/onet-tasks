# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## larkspur-config-import-2026-11-21.xlsx

[Open the file](output/larkspur-config-import-2026-11-21.xlsx) · Excel workbook, 24 KB

**Sheet: Settings**

| setting | value |
|---|---|
| tenant | musquacookfp |
| edition | Business |
| product\_version | 8.4.2 |
| config\_exported | 2026-11-13T22:10Z |
| tenant\_time | UTC |
| default\_queue | Q-DESK |
| administrators | kvargas\|astone |
| ack\_limit\_per\_sender\_hour | 4 |
| monitor\_merge\_minutes | 30 |
| digest\_enabled | Y |
| digest\_groups | G-ALLIT |
| digest\_scope | open\_queues |
| digest\_time\_utc | 11:00 |
| satisfaction\_survey | N |
| reopen\_window\_days | 7 |
| portal\_language | en |
| attachment\_max\_mb | 20 |

**Sheet: Mailboxes**

| address | channel | active | connected |
|---|---|---|---|
| helpdesk@musquacookfp.com | email | Y | 2024-03-11 |
| monitor@musquacookfp.com | monitor | Y | 2024-03-11 |
| houlton.it@musquacookfp.com | email | N | 2024-03-11 |
| hr@musquacookfp.com | email | Y |   |
| ap@musquacookfp.com | email | Y |   |

**Sheet: Queues**

| queue\_id | name | type | group\_id | calendar\_id | default\_priority | active |
|---|---|---|---|---|---|---|
| Q-DESK | Service Desk | open | G-DESK | CAL-US | P3 | Y |
| Q-FIELD | Desktop, Printers &amp; Labels | open | G-FIELD | CAL-US | P3 | Y |
| Q-NET | Infrastructure | open | G-INFRA | CAL-US | P3 | Y |
| Q-APPS | Business Applications | open | G-APPS | CAL-US | P3 | Y |
| Q-WOOD | Woodlands Equipment | open | G-FIELD | CAL-US | P3 | Y |
| Q-ACCT | Accounts &amp; Access | restricted | G-ACCT | CAL-US | P3 | Y |
| Q-SEC | Security | open | G-SEC | CAL-US | P3 | Y |
| Q-HOU | Houlton Yard | open | G-FIELD | CAL-US | P3 | N |
| Q-HR | Human Resources | restricted | G-HR | CAL-US | P3 | Y |
| Q-SAFE | Safety | restricted | G-SAFETY | CAL-US | P3 | Y |
| Q-AP | Accounts Payable | open | G-AP | CAL-US | P3 | Y |

**Sheet: Groups**

| group\_id | name | members | group\_email |
|---|---|---|---|
| G-DESK | Service Desk | kvargas\|abennett\|desk2\|desk3\|desk4\|desk.student | desk-team@musquacookfp.com |
| G-FIELD | Field Technicians | field1\|field2\|field.sln | field-team@musquacookfp.com |
| G-INFRA | Infrastructure | astone\|infra2\|infra3 | infra@musquacookfp.com |
| G-APPS | Business Applications | apps1\|apps2\|abennett | apps@musquacookfp.com |
| G-ACCT | Accounts &amp; Access | astone\|desk2 | accounts-team@musquacookfp.com |
| G-SEC | Security | khill\|astone | security@musquacookfp.com |
| G-ONCALL | IT On-call phone | oncall.it | 207-555-0148 |
| G-ALLIT | All IT staff | kvargas\|khill\|astone\|abennett\|desk2\|desk3\|desk4\|desk.student\|field1\|field2\|field.sln\|infra2\|infra3\|apps1\|apps2 | it-all@musquacookfp.com |
| G-HR | Human Resources | tkowalski\|hr.benefits\|hr.recruiting |   |
| G-SAFETY | Safety | bmills\|safety.tech\|tkowalski |   |
| G-SAFEDUTY | Safety duty phone | bmills | 207-555-0163 |
| G-AP | Accounts Payable | ifox\|ap1\|ap2 |   |

**Sheet: Calendars**

| calendar\_id | name | zone | mon | tue | wed | thu | fri | sat | sun | holiday\_list |
|---|---|---|---|---|---|---|---|---|---|---|
| CAL-US | US sites - support hours | America/New\_York | 06:30-17:00 | 06:30-17:00 | 06:30-17:00 | 06:30-17:00 | 06:30-17:00 |   |   | HOL-US |
| CAL-NB | Saint-Leonard plant | America/Moncton | 06:00-16:30 | 06:00-16:30 | 06:00-16:30 | 06:00-16:30 | 06:00-12:00 |   |   | HOL-NB |
| CAL-PAY | Payroll run, Mon opening to Tue noon | America/New\_York | 06:30-23:59 | 00:00-12:00 |   |   |   |   |   | HOL-PAY |

**Sheet: Holidays**

| holiday\_list | date | name | open\_hours |
|---|---|---|---|
| HOL-US | 2025-01-01 | New Year's Day |   |
| HOL-US | 2025-04-21 | Patriots' Day |   |
| HOL-US | 2025-05-26 | Memorial Day |   |
| HOL-US | 2025-06-19 | Juneteenth |   |
| HOL-US | 2025-07-04 | Independence Day |   |
| HOL-US | 2025-09-01 | Labor Day |   |
| HOL-US | 2025-10-31 | Day before opening day (early close) | 06:30-12:00 |
| HOL-US | 2025-11-11 | Veterans Day |   |
| HOL-US | 2025-11-27 | Thanksgiving Day |   |
| HOL-US | 2025-11-28 | Day after Thanksgiving |   |
| HOL-US | 2025-12-24 | Christmas Eve (early close) | 06:30-12:00 |
| HOL-US | 2025-12-25 | Christmas Day |   |
| HOL-US | 2026-01-01 | New Year's Day |   |
| HOL-US | 2026-10-30 | Day before opening day (early close) | 06:30-12:00 |
| HOL-US | 2026-11-11 | Veterans Day |   |
| HOL-US | 2026-11-26 | Thanksgiving Day |   |
| HOL-US | 2026-11-27 | Day after Thanksgiving |   |
| HOL-US | 2026-12-24 | Christmas Eve (early close) | 06:30-12:00 |
| HOL-US | 2026-12-25 | Christmas Day |   |
| HOL-US | 2027-01-01 | New Year's Day |   |
| HOL-US | 2027-04-19 | Patriots' Day |   |
| HOL-US | 2027-05-31 | Memorial Day |   |
| HOL-US | 2027-06-18 | Juneteenth (observed) |   |
| HOL-US | 2027-07-05 | Independence Day (observed) |   |
| HOL-US | 2027-09-06 | Labor Day |   |
| HOL-US | 2027-10-29 | Day before opening day (early close) | 06:30-12:00 |
| HOL-US | 2027-11-11 | Veterans Day |   |
| HOL-US | 2027-11-25 | Thanksgiving Day |   |
| HOL-US | 2027-11-26 | Day after Thanksgiving |   |
| HOL-US | 2027-12-24 | Christmas Day (observed) |   |
| HOL-NB | 2026-10-12 | Thanksgiving / Action de grâce |   |
| HOL-NB | 2026-11-11 | Remembrance Day / Jour du Souvenir |   |
| HOL-NB | 2026-12-25 | Christmas / Noël |   |
| HOL-NB | 2026-12-28 | Boxing Day (observed) / Lendemain de Noël |   |
| HOL-NB | 2027-01-01 | New Year's Day / Jour de l'An |   |
| HOL-NB | 2027-02-15 | Family Day / Jour de la famille |   |
| HOL-NB | 2027-03-26 | Good Friday / Vendredi saint |   |
| HOL-NB | 2027-05-24 | Victoria Day / Fête de la Reine |   |
| HOL-NB | 2027-07-01 | Canada Day / Fête du Canada |   |
| HOL-NB | 2027-08-02 | New Brunswick Day / Fête du N.-B. |   |
| HOL-NB | 2027-09-06 | Labour Day / Fête du Travail |   |
| HOL-NB | 2027-09-30 | Truth and Reconciliation / Vérité et réconciliation |   |
| HOL-NB | 2027-10-11 | Thanksgiving / Action de grâce |   |
| HOL-NB | 2027-11-11 | Remembrance Day / Jour du Souvenir |   |
| HOL-NB | 2027-12-27 | Christmas (observed) / Noël |   |
| HOL-PAY | 2027-01-02 | Placeholder (a Saturday): payroll runs every week, holidays too |   |

**Sheet: SLA**

| priority | label | respond\_minutes | resolve\_minutes | clock |
|---|---|---|---|---|
| P1 | Critical | 15 | 240 | 24x7 |
| P2 | High | 60 | 480 | calendar |
| P3 | Normal | 240 | 1440 | calendar |
| P4 | Low | 600 | 3000 | calendar |

**Sheet: Rules**

| seq | rule\_id | name | active | field1 | op1 | value1 | field2 | op2 | value2 | field3 | op3 | value3 | field4 | op4 | value4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | R-002 | Reply to everyone (English) | Y | channel | not\_any | monitor |   |   |   |   |   |   |   |   |   |
| 20 | R-030 | Saint-Leonard: own hours, French first | Y | site | is\_any | SLN |   |   |   |   |   |   |   |   |   |
| 30 | R-007 | Fire panel / sprinkler supervisory | Y | channel | is\_any | monitor | subject | starts\_any | \[ALARM\] | asset | contains\_any | FIREPNL\|SPRINK |   |   |   |
| 31 | R-004 | Monitoring critical: stops a line or a site | Y | channel | is\_any | monitor | subject | starts\_any | \[CRIT\] | asset | is\_any | ASH-PLCGW01\|ASH-PLCGW02\|FTK-PLCGW01\|ASH-MES01\|ASH-MBDB01\|ASH-CORE01\|FTK-CORE01\|ASH-FW01\|FTK-FW01\|SLN-FW01\|SLN-PASS01\|SLN-COMM01 |   |   |   |
| 32 | R-005 | Monitoring recovered: close on arrival | Y | channel | is\_any | monitor | subject | starts\_any | \[OK\] |   |   |   |   |   |   |
| 33 | R-037 | Monitoring warning | Y | channel | is\_any | monitor | subject | starts\_any | \[WARN\] |   |   |   |   |   |   |
| 34 | R-003 | Monitoring: everything else | Y | channel | is\_any | monitor |   |   |   |   |   |   |   |   |   |
| 40 | R-028 | Separation notice | Y | form | is\_any | Separation notice |   |   |   |   |   |   |   |   |   |
| 41 | R-027 | New hire setup | Y | form | is\_any | New hire setup |   |   |   |   |   |   |   |   |   |
| 45 | R-038 | Mail to hr@ | Y | to\_address | is\_any | hr@musquacookfp.com |   |   |   |   |   |   |   |   |   |
| 50 | R-039 | Machine mail: out-of-office and bounces | Y | channel | is\_any | email | auto\_submitted | is\_any | auto-replied\|auto-generated |   |   |   |   |   |   |
| 51 | R-040 | Machine mail: known senders | Y | channel | is\_any | email | from\_address | starts\_any | postmaster@\|mailer-daemon@\|no-reply@\|noreply@\|do-not-reply@\|donotreply@\|support@northernscalecontrols.com\|copier.\|helpdesk@musquacookfp.com\|monitor@musquacookfp.com |   |   |   |   |   |   |
| 60 | R-010 | PCs, printers, labels, scanners (EN+FR) | Y | text | contains\_any | print\|imprim\|toner\|label\|étiquet\|etiquet\|zebra\|copier\|copieur\|scanner\|numériseur\|jammed\|laptop\|portable\|keyboard\|clavier\|mouse\|souris\|docking\|on the dock\|second monitor\|black screen\|écran noir\|wont boot\|won't boot\|two-way\|repeater | text | no\_word | password\|passwords\|passcode\|locked out\|lockout\|sign in code\|sign-in code\|sign in codes\|sign-in codes\|mot de passe\|mots de passe\|compte bloqué\|compte bloque\|compte est bloqué\|compte est bloque\|account is locked | to\_address | not\_any | hr@musquacookfp.com |   |   |   |
| 61 | R-014 | Millbook, payroll, AP screens, clocks (EN+FR) | Y | text | word\_any | millbook\|erp\|time clock\|time clocks\|timeclock\|badge reader\|horodateur\|horodateurs\|pointeuse\|payroll\|système de paie\|systeme de paie\|AP\|accounts payable\|invoice\|invoices\|facture\|factures\|W-2\|W-2s\|W2\|W2s\|T4\|T4s\|1099\|1099s | text | no\_word | password\|passwords\|passcode\|locked out\|lockout\|sign in code\|sign-in code\|sign in codes\|sign-in codes\|mot de passe\|mots de passe\|compte bloqué\|compte bloque\|compte est bloqué\|compte est bloque\|account is locked | to\_address | not\_any | hr@musquacookfp.com |   |   |   |
| 62 | R-018 | Network, Wi-Fi, VPN, desk phones (EN+FR) | Y | text | word\_any | network\|wifi\|wi-fi\|internet\|vpn\|remote access\|voicemail\|desk phone\|desk phones\|handset\|phone forwarding\|réseau\|reseau\|sans fil\|sans-fil\|accès à distance\|acces a distance\|messagerie vocale\|boîte vocale\|boite vocale\|téléphone de bureau | text | no\_word | password\|passwords\|passcode\|locked out\|lockout\|sign in code\|sign-in code\|sign in codes\|sign-in codes\|mot de passe\|mots de passe\|compte bloqué\|compte bloque\|compte est bloqué\|compte est bloque\|account is locked | to\_address | not\_any | hr@musquacookfp.com |   |   |   |
| 63 | R-033 | Facilities strays | Y | text | contains\_any | plow\|toilet\|thermostat\|light bulb\|toilette\|déneig\|deneig | to\_address | not\_any | hr@musquacookfp.com |   |   |   |   |   |   |
| 64 | R-021 | Woodlands crews | Y | department | is\_any | Woodlands | to\_address | not\_any | hr@musquacookfp.com |   |   |   |   |   |   |
| 70 | R-031 | Just a request | Y | work\_state | is\_any | Just a request |   |   |   |   |   |   |   |   |   |
| 71 | R-032 | Can't work | Y | work\_state | is\_any | Can't work |   |   |   |   |   |   |   |   |   |
| 72 | R-008 | Executive offices | Y | from\_address | is\_any | president@musquacookfp.com\|cfo@musquacookfp.com\|vp.operations@musquacookfp.com\|vp.woodlands@musquacookfp.com |   |   |   |   |   |   |   |   |   |
| 73 | R-041 | Payroll run: Monday opening to Tuesday noon | Y | department | is\_any | Finance | text | word\_any | payroll\|paie | created | in\_calendar | CAL-PAY |   |   |   |
| 74 | R-029 | Year-end tax forms | N | text | word\_any | W-2\|W-2s\|W2\|W2s\|T4\|T4s\|1099\|1099s | text | no\_word | password\|passwords\|passcode\|locked out\|lockout\|sign in code\|sign-in code\|sign in codes\|sign-in codes\|mot de passe\|mots de passe\|compte bloqué\|compte bloque\|compte est bloqué\|compte est bloque\|account is locked | to\_address | not\_any | hr@musquacookfp.com |   |   |   |
| 80 | R-042 | Injury report form | Y | form | is\_any | Injury report |   |   |   |   |   |   |   |   |   |
| 81 | R-043 | Somebody hurt (English) | Y | text | word\_any | injury\|injuries\|injured\|hurt\|hurts\|bleeding\|ambulance\|burned by\|got burned\|burned his\|burned my\|cut his\|cut her\|cut my hand\|cut my finger\|to the ER\|passed out\|a finger\|his finger\|stitches\|unconscious\|sprained\|he fell\|she fell\|I fell\|to first aid | text | no\_word | nobody hurt\|nobody was hurt\|nobody got hurt\|nobody is hurt\|no one hurt\|no one was hurt\|no one got hurt\|not hurt\|nobody injured\|no one injured\|no injury\|no injuries\|injury log\|injury rate\|injury spreadsheet | tag | no\_word | safety |   |   |   |
| 82 | R-044 | Somebody hurt (French) | Y | text | word\_any | blessé\|blessée\|blessés\|blesse\|blessee\|blesses\|blessure\|blessures\|brûlé\|brûlée\|brulé\|brule\|brulee\|coupé la main\|coupe la main\|coupé le doigt\|coupe le doigt\|hôpital\|hopital\|premiers soins\|entorse\|foulé\|foulée\|foulure\|un accident\|accident de travail | text | no\_word | personne blessé\|personne de blessé\|personne n'a été blessé\|personne n'est blessé\|aucun blessé\|aucune blessure\|pas de blessé\|pas blessé\|personne blesse\|personne de blesse\|aucun blesse\|pas de blesse\|sans blessure | tag | no\_word | safety |   |   |   |
| 83 | R-045 | Near miss and hazards: form or message (EN+FR) | Y | text | word\_any | near miss\|near-miss\|near misses\|near hit\|close call\|almost hit\|almost got hit\|nearly hit\|hazard\|hazards\|unsafe condition\|quasi-accident\|quasi accident\|quasi-accidents\|presque accident\|passé proche\|passe proche\|situation dangereuse\|risque de chute | tag | no\_word | safety |   |   |   |   |   |   |
| 90 | R-046 | Clicked, opened it or gave a password (EN+FR) | Y | text | word\_any | I clicked\|and clicked\|clicked the\|clicked on\|clicked it\|I opened\|and opened\|opened it\|opened the\|typed my password\|entered my password\|gave my password\|ai cliqué\|ai clique\|ai ouvert\|entré mon mot de passe\|entre mon mot de passe\|donné mon mot de passe | text | word\_any | link\|attachment\|phishing\|scam\|suspicious\|weird\|strange\|fake\|got an email\|email asking\|email saying\|QR code\|lien\|pièce jointe\|piece jointe\|hameçonnage\|hameconnage\|arnaque\|bizarre\|suspect\|louche\|reçu un courriel\|recu un courriel | text | no\_word | not clicked\|never clicked\|haven't clicked\|havent clicked\|not opened the\|never opened\|haven't opened | tag | no\_word | safety |
| 91 | R-047 | Report suspicious email form | Y | form | is\_any | Report suspicious email | tag | no\_word | safety |   |   |   |   |   |   |
| 92 | R-048 | Says it looks like phishing or a scam (EN+FR) | Y | text | word\_any | phishing\|phish\|scam\|scammer\|suspicious email\|suspicious message\|suspicious text\|suspicious link\|looks suspicious\|weird email\|strange email\|hameçonnage\|hameconnage\|arnaque\|fraude\|courriel suspect\|courriel frauduleux\|courriel bizarre\|message suspect | tag | no\_word | safety\|hr |   |   |   |   |   |   |
| 93 | R-049 | Outside mail about a change of bank | Y | channel | is\_any | email | department | blank |   | text | word\_any | new bank\|bank change\|bank account\|bank details\|bank information\|banking details\|banking information\|changed banks\|changed our bank\|changed my bank\|ACH form\|updated remittance\|direct deposit\|coordonnées bancaires\|compte bancaire\|changement de banque | tag | no\_word | safety\|hr |
| 100 | R-050 | HR question form | Y | form | is\_any | HR question | tag | no\_word | safety\|hr |   |   |   |   |   |   |
| 101 | R-051 | HR matters by word stem (EN+FR) | Y | text | contains\_any | medical\|médical\|sick leave\|parental\|maternit\|paternit\|family leave\|leave of absence\|bereave\|funeral\|funér\|passed away\|hospice\|surgery\|pregnan\|enceinte\|health insurance\|employee assistance\|harass\|harcel\|harcèl\|discriminat\|bully\|grief\|griev\|garnish\|cancer | text | no\_word | training video\|harassment training\|training module | tag | no\_word | safety\|hr |   |   |   |
| 102 | R-052 | HR matters, whole words (English) | Y | text | word\_any | FMLA\|EAP\|PTO\|for HR\|doctor's note\|doctors note\|my doctor\|dental\|disability\|my benefits\|vacation days\|days off\|my pay\|his pay\|her pay\|my paycheck\|pay stub\|my check\|my wages\|my overtime\|my direct deposit\|my deductions\|written warning\|wrote me up\|resignation | tag | no\_word | safety\|hr |   |   |   |   |   |   |
| 103 | R-053 | HR matters, whole words (French) | Y | text | word\_any | congé\|congés\|conge\|arrêt de travail\|arret de travail\|arrêt maladie\|arret maladie\|mon médecin\|mon medecin\|décès\|deces\|décédé\|decede\|ma paie\|ma paye\|chèque de paie\|cheque de paie\|mon salaire\|assurance maladie\|assurance dentaire\|dépôt direct\|mes vacances | tag | no\_word | safety\|hr |   |   |   |   |   |   |
| 110 | R-054 | HR reply, Saint-Leonard | Y | site | is\_any | SLN | tag | word\_any | hr |   |   |   |   |   |   |
| 111 | R-055 | Safety reply, Saint-Leonard | Y | site | is\_any | SLN | tag | word\_any | safety |   |   |   |   |   |   |
| 120 | R-056 | Outside mail about invoices and payments | Y | channel | is\_any | email | department | blank |   | text | word\_any | invoice\|invoices\|statement\|statements\|payment\|payments\|past due\|remittance\|purchase order\|PO\|credit memo\|facture\|factures\|paiement\|paiements\|état de compte\|etat de compte\|bon de commande | tag | no\_word | safety\|hr |
| 121 | R-057 | Mail to ap@ | Y | to\_address | is\_any | ap@musquacookfp.com | tag | no\_word | safety\|hr\|ap |   |   |   |   |   |   |
| 130 | R-058 | Line down form | Y | form | is\_any | Line down | tag | no\_word | safety |   |   |   |   |   |   |
| 131 | R-059 | A line or mill is stopped: any message (EN+FR) | Y | text | word\_any | line\|lines\|planer\|infeed\|saws\|shingle saw\|trimmer\|edger\|debarker\|resaw\|mill\|jointer\|wrapper\|sorter\|stacker\|green chain\|conveyor\|la ligne\|ligne 1\|ligne 2\|ligne 3\|raboteuse\|usine\|convoyeur | text | word\_any | is down\|are down\|went down\|down again\|down since\|line down\|1 down\|2 down\|3 down\|planer down\|stopped\|not running\|cant run\|can't run\|cannot run\|nothing feeding\|arrêtée\|arretee\|arrêté\|arrete\|en panne\|en arrêt\|en arret\|à l'arrêt\|a l'arret\|ne roule plus | text | no\_word | planned maintenance\|scheduled maintenance\|planned outage\|planned downtime\|scheduled downtime\|entretien prévu\|entretien prevu\|entretien planifié\|arrêt prévu\|arret prevu\|maintenance prévue\|line down the\|lines down the\|down the middle\|down the page | tag | no\_word | safety\|hr\|line-stop |
| 140 | R-001 | New ticket heads-up to desk | Y | tag | no\_word | safety\|hr\|ap | department | not\_any | HR |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Templates**

| template\_id | name | subject | body |
|---|---|---|---|
| T-ACK | Ticket received | \[{{ticket\_id}}\] We have your request: {{subject}} | Hello,<br>We have your request. Your ticket number is {{ticket\_id}} and it is with {{queue\_name}}.<br>You will hear from a person by {{respond\_by}} (Maine time, 24-hour clock).<br>To add something, reply to this message and leave the ticket number in the subject line.<br>Musquacook IT Help … |
| T-ACKFR | Ticket received, Saint-Leonard (French first) | \[{{ticket\_id}}\] Demande reçue / Request received: {{subject}} | Bonjour,<br>Nous avons bien reçu votre demande. Votre numéro de billet est {{ticket\_id}}.<br>Quelqu'un communiquera avec vous au plus tard le {{respond\_by}} (heure de Saint-Léonard, format 24 heures).<br>Pour ajouter un détail, répondez à ce message en laissant le numéro du billet dans … |
| T-HR | HR has your message | \[{{ticket\_id}}\] HR has your message | Hello,<br>Human Resources has your message. Your ticket number is {{ticket\_id}}.<br>Someone from HR will get back to you by {{respond\_by}} (Maine time, 24-hour clock).<br>If you would rather talk, call HR at Ashland ext. 2210.<br>Human Resources<br>Musquacook Forest Products |
| T-HRFR | HR has your message, Saint-Leonard (French first) | \[{{ticket\_id}}\] Les RH ont reçu votre message / HR has your message | Bonjour,<br>Les Ressources humaines ont bien reçu votre message. Votre numéro de billet est {{ticket\_id}}.<br>Une personne des RH communiquera avec vous au plus tard le {{respond\_by}} (heure de Saint-Léonard, format 24 heures).<br>Si vous préférez parler à quelqu'un, appelez les RH à Ashland, poste … |
| T-SAFE | Safety: what to do now | \[{{ticket\_id}}\] Safety has your report: what to do now | If anyone is hurt or still in danger, do not wait for an answer to this message.<br>Ashland and Fort Kent: call the mill emergency line, ext. 4911.<br>Saint-Léonard: call 506-555-0119.<br>In the woods, or if you cannot get through: call 911.<br>Then:<br>1. Get first aid for anyone who is hurt, even … |
| T-SAFEFR | Safety: what to do now, Saint-Leonard (French first) | \[{{ticket\_id}}\] Sécurité : quoi faire maintenant / Safety: what to do now | Si quelqu'un est blessé ou encore en danger, n'attendez pas de réponse à ce message. Appelez la ligne d'urgence de l'usine : 506-555-0119. Si personne ne répond, faites le 911.<br>Ensuite :<br>1. Faites donner les premiers soins, même si la blessure semble mineure.<br>2. Éloignez les gens de … |
| T-AP | Outside mail: invoices, payments, bank details | \[{{ticket\_id}}\] We have your message: {{subject}} | Hello,<br>We have your message. The reference number is {{ticket\_id}}. You will hear from us by {{respond\_by}} (Maine time, 24-hour clock).<br>We do not change bank details on the strength of an email. If that is what you are writing about, we will call you first, at the number we already have on … |

**Sheet: Forms**

| form\_name | audience | active | fields\_shown |
|---|---|---|---|
| General request | everyone | Y | subject\|details\|work\_state\|asset |
| Line down | Production, Maintenance, Shipping | Y | subject\|details\|work\_state\|asset |
| New hire setup | HR, managers | Y | subject\|details |
| Separation notice | HR | Y | subject\|details |
| Injury report | everyone | Y | subject\|details |
| Near miss | everyone | Y | subject\|details |
| Report suspicious email | everyone | Y | subject\|details\|work\_state |
| HR question | everyone | Y | subject\|details |

## larkspur-note-to-kevin.docx

[Open the file](output/larkspur-note-to-kevin.docx) · Word document, 39 KB

For Kevin Vargas. To load Saturday, November 21, 2026.

**The new setup is ready to import.** In the replay, pages to IT on-call drop from 95 to 22 over the five weeks, and every stopped line pages, including the October 20 planer. Nobody has to move a ticket by hand, against 174 times before. Four people are not getting quite what they asked for.

**Please do one thing today.** Three emails asking to change bank details look like fraud: LD-41212 and LD-41564 come from addresses one step off our real vendors (Kennebec Saw Service and Tobique Machine), and LD-41753 is an outsider asking to move an employee’s direct deposit. Ask Isabella and Theresa whether anyone acted on them.

#### What is changing

- **Sorting.** Saint-Léonard’s tickets are sorted like everyone else’s, and French words work with or without accents. HR, Safety and Accounts Payable get queues, and HR gets its form.

- **Who can see what.** HR, Safety and Accounts & Access are now private. The October leak came from three places: the Accounts & Access queue was open, every new ticket was emailed to the desk with its first 300 characters, and the morning digest listed it to all of IT. All three are closed.

- **Pages.** A page now means a stopped line, one of Ama’s 12 devices, a fire or sprinkler alarm, or somebody who clicked or gave a password. The “urgent words” rule is gone; it paged for “scroll down”. Injuries ring Bonnie’s duty phone instead (7 calls in the replay).

- **Times.** Both calendars had the wrong time zone and no holidays had been entered for this fall. That is where the 2 a.m. promises came from. Holidays now run through December 2027.

- **Replies.** Seven replies, each with the real respond-by time. Saint-Léonard’s are French first.

#### Who is not getting quite what they asked for

| **Who**      | **What they get**                                                                   | **What they don’t, and why**                                                                                                                                                                                                                                        |
|--------------|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Jose**     | Any report of a stopped line is P1 and pages, by form, email or typed-up call.      | Not every ticket. His crews sent 80 in five weeks and 7 were stopped lines. Paging for all 80 puts us back at 95 pages, at two paid hours each, and buries the real ones.                                                                                           |
| **Isabella** | The AP queue, ap@, notices, and P2 for payroll from Monday opening to Tuesday noon. | Bank changes are P2, not P1, and go to Security first. AP is told at the same moment. Two of the three vendor requests were look-alikes, so nobody should key one until we have called the number on file. Notices go to the three of them, not to ap@ (see below). |
| **Theresa**  | The queue, the form, hr@, HR topics in both languages, and replies signed by HR.    | You and Ama can still open the queue; Larkspur lets administrators see everything. Separations and new hires still go to Ama and desk2, who have to act on them. HR’s own printer and VPN problems still go to IT. Notices go to each of the three, not to hr@.     |
| **You**      | Everyone who emails gets a reply.                                                   | Except machines (43 emails in five weeks), or two systems would answer each other forever. Nobody gets more than 4 replies in an hour.                                                                                                                              |

Why not hr@ and ap@ for notices: both are now connected to Larkspur, so each notice would become a new ticket and send another notice. Alice, Ama, Bonnie and Katherine get what they asked for.

#### For you to decide

1.  **Who covers Saint-Léonard on November 26 and 27?** They are open and all of US IT is off for Thanksgiving. Their own technician is in on Thursday only, so most of their tickets will promise times nobody is there to meet. It happens again on seven US days off in 2027. I left their clock running, as Alice and the standards ask.

2.  **Should somebody start earlier for them?** Their plant opens at 6:00 and our desk at 7:30, by their clock. In the replay, 7 of their 67 ordinary tickets came due before anyone was in.

3.  **Do W-2, T4 and 1099 tickets go up to P2 in January?** The old rule said January to March but ran all year. It is in the file, switched off. The setup uses all 40 rules our edition allows, so turning it on, or adding any rule, means turning one off.

#### Before Saturday

- **Make no changes in Larkspur.** The import replaces everything, and this file starts from Friday’s export.

- **Get the replies read** (Replies sheet in the replay): Alice for the French, Bonnie for the safety wording, where I added 911 and three first steps, and Theresa and Isabella for theirs. The AP one says we confirm bank changes by phone and asks vendors to use ap@.

- **Tell HR, Safety and AP that our response times now apply to them.** Their replies promise an answer, usually within 4 working hours, and 15 minutes at any hour for an injury.

- **Check the new logins exist:** tkowalski, hr.benefits, hr.recruiting, bmills, safety.tech, ifox, ap1, ap2. I took them from the emails.

#### Saturday and right after

- Take a fresh export and keep it. Import, then sign in to hr@ and ap@. Those mailboxes do nothing until you do.

- Send one test each to hr@ and ap@, and one “HR question”. Warn Bonnie and on-call, then test an injury report and a stopped line. Have Ama set off a test fire panel alarm. The five weeks had no hr@ or ap@ mail, no HR form and no alarm, so the replay does not prove those.

- **Move the old confidential tickets.** Rules do not touch existing ones. The replay shows 30 (16 HR, 14 Safety) that all of IT can still read, and there will be older ones. Delete the old heads-up and digest emails too.

- **Only then send the replay to everyone.** I left names, sites and subjects off its 39 confidential rows, but until the tickets are moved, IT staff could look them up by number. Do not send the raw ticket export.

- Add the three new queues to section 5 of the standards. The rule-by-rule record section 8 asks for is in the replay, on the Rule changes sheet.

#### What still lands wrong

In the replay, four: LD-41814, a vendor statement from a no-reply address, stays with the desk instead of AP; and LD-41402, LD-41498 and LD-41606, written in French from Fort Kent, get an English reply. Expect more in real use, because the rules were written with these tickets in view. When I tried made-up messages, “he touched me and I want to report it” and “my father died, I need time off” went to the desk, where all of IT can read them. The form and hr@ are the safe routes for HR matters. A stopped line phoned in at night pages only once somebody types it up, so crews should use the form or email.

## larkspur-replay-2026-10-12-to-11-13.xlsx

[Open the file](output/larkspur-replay-2026-10-12-to-11-13.xlsx) · Excel workbook, 116 KB

**Sheet: Start here**

| Larkspur replay: October 12 to November 13, 2026 |   |   |   |
|---|---|---|---|
| All 695 tickets from those five weeks, run through the new help desk setup. One row each on the Replay sheet, with what happened the first time beside it. |   |   |   |
| Find your own tickets |   |   |   |
| If you are | Filter this column | Pick | What to look at |
| Production and Maintenance, US mills | Department | Production, Maintenance | Who gets paged. A stopped line pages whatever way it was sent in. Other tickets keep the priority their facts call for. |
| Accounting | Queue (new setup) | Accounts Payable | Vendor mail. For bank changes pick Security and look for look-alike addresses in the Note column. For payroll, filter Department to Finance. |
| Saint-Léonard | Site | SLN | Queue, the French-first reply, and the times, which are now your own hours and holidays. |
| Infrastructure | Came in by | monitor | Who gets paged, and which repeats were folded. |
| Information Security | Queue (new setup) | Security | P1 with a page when they clicked or gave a password, P2 otherwise. |
| HR | Queue (new setup) | Human Resources | Ticket numbers only. Names, sites and subjects are left out. |
| Safety | Queue (new setup) | Safety | Ticket numbers only. P1 rows ring the duty phone; near misses do not. |
| Five weeks in numbers |   |   |   |
|   | First time | New setup |   |
| Pages to IT on-call | 95 | 22 | First time: 62 monitoring alerts and 33 people. New: 7 alerts, 12 stopped-line reports, 3 people who clicked or gave a password. |
| Calls to the Safety duty phone | 0 | 7 | Every report of somebody hurt. |
| P1 tickets | 86 | 29 |   |
| Tickets that got an automatic reply | 260 | 484 | New setup: everyone except monitoring alerts and 43 machine emails (bounces, out-of-office, copiers, no-reply). |
| Alerts closed or folded on arrival | 0 | 73 | 62 recoveries closed, 11 repeats folded. |
| Tickets somebody had to move by hand | 174 | see right | No ticket lands anywhere except where staff finally closed it, or where the new HR, Safety, AP and bank-change rules send it. |
| How to read it |   |   |   |
| Times are local to the site: Atlantic time for Saint-Léonard, Eastern time for everyone else and for mail from outside. Both columns are shown in local time, including the odd ones from the first time round. |   |   |   |
| 39 rows are confidential: everything in the HR and Safety queues, and separation notices. The ticket number, queue and times are there; who, where and what are not. Please do not add them back to a copy that gets passed around. |   |   |   |
| Priorities: P1 respond in 15 minutes and resolve in 4 hours, around the clock. P2 1 hour and 8 hours, P3 4 hours and 24 hours, P4 10 hours and 50 hours, all in support hours. |   |   |   |
| Repeat alerts are folded when the same device sends the same kind of alert within 30 minutes of the ticket already open. The manual does not say whether a folded repeat restarts the 30 minutes; this replay assumes it does not. |   |   |   |
| How far to trust it: the same replay method run on the old setup matches what Larkspur recorded on all 695 tickets (queue, priority, page, reply, both times, rules). But the new rules were written with these tickets in view, so new wording will do worse than this list. |   |   |   |
| Rows marked CHECK in the Note column are the ones that still do not land quite right. |   |   |   |

**Sheet: Replay**

| The ticket |   |   |   |   |   |   | NEW SETUP: what would have happened |   |   |   |   |   | FIRST TIME: what did happen |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ticket | Created | Site | Department | From | Came in by | Subject | Queue | Priority | Who gets paged | Reply that goes out | Respond by | Resolve by | Queue | Priority | Who was paged |
| LD-41005 | 2026-10-12 00:44 | FTK | Maintenance | e10379@musquacookfp.com | email | scanner wont charge | Desktop, Printers &amp; Labels | P3 | nobody | IT help desk | 2026-10-12 10:30 | 2026-10-14 09:30 | Desktop, Printers &amp; Labels | P3 | nobody |
| LD-41007 | 2026-10-12 08:07 | FTK | Admin | e11773@musquacookfp.com | portal | copier codes | Desktop, Printers &amp; Labels | P4 | nobody | IT help desk | 2026-10-13 07:37 | 2026-10-16 16:07 | Desktop, Printers &amp; Labels | P4 | nobody |
| LD-41008 | 2026-10-12 08:16 | withheld | withheld | withheld | withheld | withheld | Accounts &amp; Access | P2 | nobody | IT help desk | 2026-10-12 09:16 | 2026-10-12 16:16 | Accounts &amp; Access | P2 | nobody |
| LD-41009 | 2026-10-12 08:50 | outside |   | support@northernscalecontrols.com | email | Case 88210 has been received: Re: \[LD-40970\] | Service Desk | P4 | nobody | none | 2026-10-13 08:20 | 2026-10-16 16:50 | Service Desk | P3 | nobody |
| LD-41010 | 2026-10-12 09:18 | ASH | EHS | e10467@musquacookfp.com | phone | Caller: Outlook search | Service Desk | P2 | nobody | IT help desk | 2026-10-12 10:18 | 2026-10-13 06:48 | Service Desk | P2 | nobody |
| LD-41012 | 2026-10-12 10:25 | ASH | Quality | e11295@musquacookfp.com | email | network drive missing | Infrastructure | P3 | nobody | IT help desk | 2026-10-12 14:25 | 2026-10-14 13:25 | Infrastructure | P3 | nobody |
| LD-41013 | 2026-10-12 12:50 | FTK | Sales | e10656@musquacookfp.com | email | Automatic reply: Re: \[LD-41010\] Millbook report | Service Desk | P4 | nobody | none | 2026-10-13 12:20 | 2026-10-19 10:20 | Business Applications | P1 | IT on-call |
| LD-41014 | 2026-10-12 13:08 | outside |   | postmaster@musquacookfp.com | email | Undeliverable: Re: \[LD-40999\] | Service Desk | P4 | nobody | none | 2026-10-13 12:38 | 2026-10-19 10:38 | Service Desk | P3 | nobody |
| LD-41015 | 2026-10-12 13:38 | ASH | EHS | e11734@musquacookfp.com | portal | software request | Service Desk | P3 | nobody | IT help desk | 2026-10-13 07:08 | 2026-10-14 16:38 | Business Applications | P3 | nobody |
| LD-41016 | 2026-10-12 13:46 | WDL | Woodlands | e10923@musquacookfp.com | phone | Caller: GPS off | Woodlands Equipment | P2 | nobody | IT help desk | 2026-10-12 14:46 | 2026-10-13 11:16 | Woodlands Equipment | P2 | nobody |
| LD-41017 | 2026-10-12 15:00 | WDL | Woodlands | e10923@musquacookfp.com | portal | gps off | Woodlands Equipment | P4 | nobody | IT help desk | 2026-10-13 14:30 | 2026-10-19 12:30 | Woodlands Equipment | P4 | nobody |
| LD-41018 | 2026-10-12 15:40 | FTK |   | monitor@musquacookfp.com | monitor | \[WARN\] FTK-PLCGW01 memory 91% | Infrastructure | P4 | nobody | none | 2026-10-13 15:10 | 2026-10-19 13:10 | Infrastructure | P3 | nobody |
| LD-41020 | 2026-10-12 16:20 | WDL | Woodlands | e10923@musquacookfp.com | portal | map layers | Woodlands Equipment | P3 | nobody | IT help desk | 2026-10-13 09:50 | 2026-10-15 08:50 | Woodlands Equipment | P3 | nobody |
| LD-41022 | 2026-10-12 21:58 | ASH | Production | e11662@musquacookfp.com | portal | label printer offline | Desktop, Printers &amp; Labels | P2 | nobody | IT help desk | 2026-10-13 07:30 | 2026-10-13 14:30 | Desktop, Printers &amp; Labels | P2 | nobody |
| LD-41023 | 2026-10-13 05:04 | ASH |   | monitor@musquacookfp.com | monitor | \[WARN\] ASH-AP-14 disk 85% used | Infrastructure | P4 | nobody | none | 2026-10-13 16:30 | 2026-10-19 14:30 | Business Applications | P3 | nobody |
| LD-41024 | 2026-10-13 07:05 | WDL | Woodlands | e10923@musquacookfp.com | portal | tablet mount broke | Woodlands Equipment | P4 | nobody | IT help desk | 2026-10-14 06:35 | 2026-10-19 15:05 | Woodlands Equipment | P4 | nobody |
| LD-41025 | 2026-10-13 07:45 | ASH | EHS | e11680@musquacookfp.com | portal | software request | Service Desk | P4 | nobody | IT help desk | 2026-10-14 07:15 | 2026-10-19 15:45 | Service Desk | P4 | nobody |
| LD-41027 | 2026-10-13 07:57 | WDL | Woodlands | e10728@musquacookfp.com | email | tablet mount broke | Woodlands Equipment | P3 | nobody | IT help desk | 2026-10-13 11:57 | 2026-10-15 10:57 | Woodlands Equipment | P3 | nobody |
| LD-41029 | 2026-10-13 08:57 | FTK | Sales | e11686@musquacookfp.com | email | phone forwarding | Infrastructure | P3 | nobody | IT help desk | 2026-10-13 12:57 | 2026-10-15 11:57 | Infrastructure | P3 | nobody |
| LD-41030 | 2026-10-13 09:10 | ASH | Finance | e10462@musquacookfp.com | portal | Payroll import | Business Applications | P2 | nobody | IT help desk | 2026-10-13 10:10 | 2026-10-14 06:40 | Business Applications | P3 | nobody |
| LD-41031 | 2026-10-13 09:25 | outside |   | accounting@kennebecsawservice.com | email | Statement for September | Accounts Payable | P3 | nobody | Outside mail: invoices and bank details | 2026-10-13 13:25 | 2026-10-15 12:25 | Business Applications | P3 | nobody |
| LD-41032 | 2026-10-13 09:31 | withheld | withheld | withheld | withheld | withheld | Accounts &amp; Access | P2 | nobody | IT help desk | 2026-10-13 10:31 | 2026-10-14 07:01 | Accounts &amp; Access | P2 | nobody |
| LD-41033 | 2026-10-13 09:52 | ASH |   | copier.ash2@musquacookfp.com | email | Message from COPIER-ASH-2 | Service Desk | P4 | nobody | none | 2026-10-14 09:22 | 2026-10-20 07:22 | Desktop, Printers &amp; Labels | P3 | nobody |
| LD-41034 | 2026-10-13 10:02 | outside |   | support@northernscalecontrols.com | email | Case 88451 has been received: Re: \[LD-41011\] | Service Desk | P4 | nobody | none | 2026-10-14 09:32 | 2026-10-20 07:32 | Service Desk | P3 | nobody |
| LD-41035 | 2026-10-13 10:38 | ASH | Admin | e10502@musquacookfp.com | phone | Caller: network drive missing | Infrastructure | P3 | nobody | IT help desk | 2026-10-13 14:38 | 2026-10-15 13:38 | Infrastructure | P3 | nobody |
| LD-41036 | 2026-10-13 12:08 | ASH | Sales | e10939@musquacookfp.com | email | need access in millbook | Business Applications | P3 | nobody | IT help desk | 2026-10-13 16:08 | 2026-10-15 15:08 | Business Applications | P3 | nobody |
| LD-41038 | 2026-10-13 12:37 | ASH | Quality | e10334@musquacookfp.com | email | Laptop fan really loud | Desktop, Printers &amp; Labels | P3 | nobody | IT help desk | 2026-10-13 16:37 | 2026-10-15 15:37 | Business Applications | P2 | nobody |
| LD-41039 | 2026-10-13 12:56 | ASH | EHS | e11594@musquacookfp.com | email | phone forwarding | Infrastructure | P3 | nobody | IT help desk | 2026-10-13 16:56 | 2026-10-15 15:56 | Infrastructure | P3 | nobody |
| LD-41041 | 2026-10-13 13:35 | ASH | Shipping | e10625@musquacookfp.com | email | Replacement laptop | Desktop, Printers &amp; Labels | P3 | nobody | IT help desk | 2026-10-14 07:05 | 2026-10-15 16:35 | Business Applications | P2 | nobody |
| LD-41042 | 2026-10-13 14:20 | withheld | withheld | withheld | withheld | withheld | Human Resources | P3 | nobody | HR | 2026-10-14 07:50 | 2026-10-16 06:50 | Service Desk | P3 | nobody |
| LD-41043 | 2026-10-13 15:20 | ASH | HR | e10407@musquacookfp.com | portal | New hire 11902 | Accounts &amp; Access | P3 | nobody | IT help desk | 2026-10-14 08:50 | 2026-10-16 07:50 | Accounts &amp; Access | P3 | nobody |
| LD-41044 | 2026-10-13 15:30 | ASH | Maintenance | e10901@musquacookfp.com | portal | Account locked | Service Desk | P2 | nobody | IT help desk | 2026-10-13 16:30 | 2026-10-14 13:00 | Service Desk | P2 | nobody |
| LD-41046 | 2026-10-13 16:26 | WDL | Woodlands | e11463@musquacookfp.com | email | charger for tablet | Woodlands Equipment | P3 | nobody | IT help desk | 2026-10-14 09:56 | 2026-10-16 08:56 | Woodlands Equipment | P3 | nobody |
| LD-41048 | 2026-10-13 20:36 | ASH |   | monitor@musquacookfp.com | monitor | \[CRIT\] ASH-UPS-KILN unreachable | Infrastructure | P3 | nobody | none | 2026-10-14 10:30 | 2026-10-16 09:30 | Infrastructure | P1 | IT on-call |
| LD-41049 | 2026-10-13 23:07 | ASH |   | monitor@musquacookfp.com | monitor | \[OK\] ASH-UPS-KILN reachable | Infrastructure | P4 | nobody | none |   |   | Infrastructure | P4 | nobody |
| LD-41050 | 2026-10-13 23:38 | ASH |   | monitor@musquacookfp.com | monitor | \[CRIT\] ASH-PLCGW02 unreachable | Infrastructure | P1 | IT on-call | none | 2026-10-13 23:53 | 2026-10-14 03:38 | Infrastructure | P1 | IT on-call |
| LD-41051 | 2026-10-13 23:42 | ASH | Production | e11088@musquacookfp.com | portal | Line down: Line 2 trimmer | Infrastructure | P1 | IT on-call | IT help desk | 2026-10-13 23:57 | 2026-10-14 03:42 | Service Desk | P2 | IT on-call |
| LD-41053 | 2026-10-13 23:50 | ASH |   | monitor@musquacookfp.com | monitor | \[OK\] ASH-PLCGW02 reachable | Infrastructure | P4 | nobody | none |   |   | Infrastructure | P4 | nobody |
| LD-41055 | 2026-10-13 23:53 | FTK | Maintenance | e10617@musquacookfp.com | phone | Caller: Millbook moisture screen | Business Applications | P4 | nobody | IT help desk | 2026-10-14 16:30 | 2026-10-20 14:30 | Business Applications | P4 | nobody |
| LD-41056 | 2026-10-14 02:18 | withheld | withheld | withheld | withheld | withheld | Safety | P1 | Safety duty phone | Safety: what to do now | 2026-10-14 02:33 | 2026-10-14 06:18 | Service Desk | P3 | nobody |
| LD-41057 | 2026-10-14 03:18 | ASH |   | monitor@musquacookfp.com | monitor | \[WARN\] ASH-PLCGW01 disk 85% used | Infrastructure | P4 | nobody | none | 2026-10-14 16:30 | 2026-10-20 14:30 | Infrastructure | P3 | nobody |
| LD-41058 | 2026-10-14 07:00 | ASH | Finance | e11049@musquacookfp.com | portal | Period still open | Business Applications | P3 | nobody | IT help desk | 2026-10-14 11:00 | 2026-10-16 10:00 | Business Applications | P3 | nobody |
| LD-41059 | 2026-10-14 07:04 | ASH | Admin | e11749@musquacookfp.com | phone | Caller: desk phone static | Infrastructure | P2 | nobody | IT help desk | 2026-10-14 08:04 | 2026-10-14 15:04 | Infrastructure | P2 | nobody |
| LD-41060 | 2026-10-14 07:17 | ASH | Finance | e10289@musquacookfp.com | email | 1-up checks | Business Applications | P3 | nobody | IT help desk | 2026-10-14 11:17 | 2026-10-16 10:17 | Business Applications | P3 | nobody |
| LD-41061 | 2026-10-14 07:40 | ASH | Executive | president@musquacookfp.com | email | iPad | Service Desk | P2 | nobody | IT help desk | 2026-10-14 08:40 | 2026-10-14 15:40 | Service Desk | P2 | nobody |
| LD-41062 | 2026-10-14 07:46 | ASH | Finance | e10462@musquacookfp.com | phone | Caller: Vendor hold flag | Business Applications | P3 | nobody | IT help desk | 2026-10-14 11:46 | 2026-10-16 10:46 | Business Applications | P3 | nobody |
| LD-41063 | 2026-10-14 07:59 | ASH | Finance | e11049@musquacookfp.com | portal | Printer on 2nd floor | Desktop, Printers &amp; Labels | P3 | nobody | IT help desk | 2026-10-14 11:59 | 2026-10-16 10:59 | Business Applications | P3 | nobody |
| LD-41064 | 2026-10-14 09:01 | SLN | Production | e10078@musquacookfp.com | portal | Réseau | Infrastructure | P3 | nobody | IT help desk, French first | 2026-10-14 13:01 | 2026-10-19 06:01 | Desktop, Printers &amp; Labels | P3 | nobody |
| LD-41066 | 2026-10-14 10:07 | SLN | Maintenance | e11065@musquacookfp.com | email | pas de wifi | Infrastructure | P3 | nobody | IT help desk, French first | 2026-10-14 14:07 | 2026-10-19 07:07 | Desktop, Printers &amp; Labels | P3 | nobody |
| LD-41067 | 2026-10-14 10:17 | SLN |   | monitor@musquacookfp.com | monitor | \[WARN\] SLN-AP-04 on battery test | Infrastructure | P4 | nobody | none | 2026-10-15 09:47 | 2026-10-21 12:17 | Desktop, Printers &amp; Labels | P3 | nobody |
| LD-41068 | 2026-10-14 10:23 | FTK | Shipping | e11504@musquacookfp.com | phone | Caller: Wifi dead spot | Infrastructure | P2 | nobody | IT help desk | 2026-10-14 11:23 | 2026-10-15 07:53 | Infrastructure | P2 | nobody |
| LD-41069 | 2026-10-14 10:25 | ASH | Finance | e10931@musquacookfp.com | email | payroll register | Business Applications | P3 | nobody | IT help desk | 2026-10-14 14:25 | 2026-10-16 13:25 | Business Applications | P3 | nobody |
| LD-41070 | 2026-10-14 12:03 | ASH | Finance | e10931@musquacookfp.com | email | Period still open | Business Applications | P3 | nobody | IT help desk | 2026-10-14 16:03 | 2026-10-16 15:03 | Business Applications | P3 | nobody |
| LD-41071 | 2026-10-14 12:08 | ASH | Admin | e10278@musquacookfp.com | email | Distribution list | Service Desk | P3 | nobody | IT help desk | 2026-10-14 16:08 | 2026-10-16 15:08 | Service Desk | P3 | nobody |
| LD-41072 | 2026-10-14 12:09 | FTK | Sales | e11686@musquacookfp.com | phone | Caller: credit memo | Business Applications | P3 | nobody | IT help desk | 2026-10-14 16:09 | 2026-10-16 15:09 | Business Applications | P2 | nobody |
| LD-41073 | 2026-10-14 13:05 | ASH | Admin | e10502@musquacookfp.com | email | leaving early | Service Desk | P3 | nobody | IT help desk | 2026-10-15 06:35 | 2026-10-16 16:05 | Service Desk | P3 | nobody |
| LD-41074 | 2026-10-14 13:29 | outside |   | postmaster@musquacookfp.com | email | Undeliverable: Re: \[LD-41061\] | Service Desk | P4 | nobody | none | 2026-10-15 12:59 | 2026-10-21 10:59 | Service Desk | P3 | nobody |
| LD-41076 | 2026-10-14 13:33 | ASH | Admin | e10502@musquacookfp.com | email | envelopes | Desktop, Printers &amp; Labels | P3 | nobody | IT help desk | 2026-10-15 07:03 | 2026-10-16 16:33 | Desktop, Printers &amp; Labels | P3 | nobody |

… (637 more rows and more columns in the original file)

**Sheet: Replies**

| Reply | Who gets it | Subject line | Message |
|---|---|---|---|
| IT help desk (T-ACK) | US sites and anyone outside not covered below | \[{{ticket\_id}}\] We have your request: {{subject}} | Hello,<br>We have your request. Your ticket number is {{ticket\_id}} and it is with {{queue\_name}}.<br>You will hear from a person by {{respond\_by}} (Maine time, 24-hour clock).<br>To add something, reply to this message and leave the ticket number in the subject line.<br>Musquacook IT Help … |
| IT help desk, French first (T-ACKFR) | Everyone at Saint-Léonard | \[{{ticket\_id}}\] Demande reçue / Request received: {{subject}} | Bonjour,<br>Nous avons bien reçu votre demande. Votre numéro de billet est {{ticket\_id}}.<br>Quelqu'un communiquera avec vous au plus tard le {{respond\_by}} (heure de Saint-Léonard, format 24 heures).<br>Pour ajouter un détail, répondez à ce message en laissant le numéro du billet dans … |
| HR (T-HR) | Anything that lands in the HR queue | \[{{ticket\_id}}\] HR has your message | Hello,<br>Human Resources has your message. Your ticket number is {{ticket\_id}}.<br>Someone from HR will get back to you by {{respond\_by}} (Maine time, 24-hour clock).<br>If you would rather talk, call HR at Ashland ext. 2210.<br>Human Resources<br>Musquacook Forest Products |
| HR, French first (T-HRFR) | The same, from Saint-Léonard | \[{{ticket\_id}}\] Les RH ont reçu votre message / HR has your message | Bonjour,<br>Les Ressources humaines ont bien reçu votre message. Votre numéro de billet est {{ticket\_id}}.<br>Une personne des RH communiquera avec vous au plus tard le {{respond\_by}} (heure de Saint-Léonard, format 24 heures).<br>Si vous préférez parler à quelqu'un, appelez les RH à Ashland, poste … |
| Safety: what to do now (T-SAFE) | Injuries, near misses and hazards | \[{{ticket\_id}}\] Safety has your report: what to do now | If anyone is hurt or still in danger, do not wait for an answer to this message.<br>Ashland and Fort Kent: call the mill emergency line, ext. 4911.<br>Saint-Léonard: call 506-555-0119.<br>In the woods, or if you cannot get through: call 911.<br>Then:<br>1. Get first aid for anyone who is hurt, even … |
| Safety: what to do now, French first (T-SAFEFR) | The same, from Saint-Léonard | \[{{ticket\_id}}\] Sécurité : quoi faire maintenant / Safety: what to do now | Si quelqu'un est blessé ou encore en danger, n'attendez pas de réponse à ce message. Appelez la ligne d'urgence de l'usine : 506-555-0119. Si personne ne répond, faites le 911.<br>Ensuite :<br>1. Faites donner les premiers soins, même si la blessure semble mineure.<br>2. Éloignez les gens de … |
| Outside mail: invoices and bank details (T-AP) | Outside mail about invoices, payments or bank details | \[{{ticket\_id}}\] We have your message: {{subject}} | Hello,<br>We have your message. The reference number is {{ticket\_id}}. You will hear from us by {{respond\_by}} (Maine time, 24-hour clock).<br>We do not change bank details on the strength of an email. If that is what you are writing about, we will call you first, at the number we already have on … |
| Larkspur fills in the parts in double braces: ticket number, subject, queue name and the real respond-by time for that ticket. |   |   |   |

**Sheet: Rule changes**

| Rule | Name | Change | Runs at | What and why |
|---|---|---|---|---|
| R-001 | New ticket heads-up to desk | Changed | 140 | Moved from first to last. It emailed the desk the first 300 characters of every ticket, separation notices included. Now skips HR, Safety, AP, Accounts &amp; Access, Security, machine mail and anything sent by HR staff. |
| R-002 | Reply to everyone (English) | Changed | 10 | Covers email as well as portal and phone (Kevin). |
| R-003 | Monitoring: everything else | Changed | 34 | Now the last monitoring rule and stops, so alert wording such as "toner low" no longer sends server alerts to the printer people. |
| R-004 | Monitoring critical: stops a line or a site | Changed | 31 | Pages only for the 12 devices on the Infrastructure list. Exact names, so ASH-MBDBTEST01 and ASH-CAM-CORESTORE do not page. |
| R-005 | Monitoring recovered: close on arrival | Changed | 32 | Recoveries close on arrival. |
| R-006 | Urgent words | Taken out |   | Urgent words: urgent, asap, down, emergency. Paged on-call for "scroll down" and for out-of-office replies. Standards section 2 says words do not raise a priority. |
| R-007 | Fire panel / sprinkler supervisory | Changed | 30 | Fire panel and sprinkler. Same conditions, same page; moved first among the monitoring rules and told not to send a reply. No alarm came in during the five weeks, so it looks unused. It is not. |
| R-008 | Executive offices | Changed | 72 | Same people and priority. Moved after "Just a request", which used to cancel it. |
| R-009 | Passwords and lockouts | Taken out |   | Password words now keep a ticket out of the other queues, so it stays with the desk by default. Its slot was needed. |
| R-010 | PCs, printers, labels, scanners (EN+FR) | Changed | 60 | All hardware words in one rule, English and French. Takes in R-011, R-012, R-013 and R-022. |
| R-011 | Label printers | Taken out |   | Merged into R-010. |
| R-012 | Copiers and scanners | Taken out |   | Merged into R-010. |
| R-013 | PC hardware | Taken out |   | Merged into R-010. "dock" also matched "loading dock". |
| R-014 | Millbook, payroll, AP screens, clocks (EN+FR) | Changed | 61 | Millbook, payroll, AP screens, clocks and tax forms in one rule. Whole words: "AP" used to match "laptop" and access-point names. Takes in R-015, R-016, R-017. |
| R-015 | Time clocks | Taken out |   | Merged into R-014. |
| R-016 | Payroll | Taken out |   | Merged into R-014. |
| R-017 | Accounts payable | Taken out |   | Merged into R-014. |
| R-018 | Network, Wi-Fi, VPN, desk phones (EN+FR) | Changed | 62 | Network, VPN and desk phones in one rule, English and French. Takes in R-019 and R-020. |
| R-019 | VPN | Taken out |   | Merged into R-018. |
| R-020 | Desk phones | Taken out |   | Merged into R-018. |
| R-021 | Woodlands crews | Changed | 64 | Same result. Leaves mail to hr@ alone. |
| R-022 | Two-way radios | Taken out |   | Two-way and repeater moved to R-010: same technicians. Woodlands crews still go to Woodlands Equipment. |
| R-023 | Crew tablets | Taken out |   | R-021 already sends every Woodlands ticket there. |
| R-024 | Houlton yard | Taken out |   | Houlton yard, sold September 2025. |
| R-025 | Windows 11 project | Taken out |   | Windows 11 project, closed October 2025. |
| R-026 | Saint-Leonard cutover | Taken out |   | Saint-Léonard cutover, ended June 30. |
| R-027 | New hire setup | Changed | 41 | Same queue, P3 stated. Stops here. |
| R-028 | Separation notice | Changed | 40 | Same queue and priority. Stops here so no later rule can move it or email anybody. The queue is now restricted. |
| R-029 | Year-end tax forms | Switched off | 74 | W-2, T4, 1099. Marked January to March but ran all year, and "T4" matched laptop tags such as LT40165, making them P2. Routing is in R-014. Ready to switch on in January if wanted. |
| R-030 | Saint-Leonard: own hours, French first | Changed | 20 | No longer sends everything to the field technicians. Sets Saint-Léonard hours and the French-first reply (Alice). |
| R-031 | Just a request | Kept | 70 | Moved, same effect. |
| R-032 | Can't work | Kept | 71 | Moved, same effect. No longer overrides the Line down form. |
| R-033 | Facilities strays | Changed | 63 | Same tag and queue. French words added. |
| R-034 | Houlton printer lease | Taken out |   | Already off. Houlton. |
| R-035 | Office move 2024 | Taken out |   | Already off. 2024 office move. |
| R-036 | Shift handover note | Taken out |   | Already off. |
| R-037 | Monitoring warning | Added | 33 | Warnings are P4 (Ama). |
| R-038 | Mail to hr@ | Added | 45 | Mail to hr@ becomes an HR ticket (Theresa). |
| R-039 | Machine mail: out-of-office and bounces | Added | 50 | No reply to out-of-office messages and bounces, so two machines do not write to each other. |
| R-040 | Machine mail: known senders | Added | 51 | The same for senders that do not mark themselves as machines: postmaster, no-reply, the copier, Northern Scale support. Also our own address, as a guard against loops. |
| R-041 | Payroll run: Monday opening to Tuesday noon | Added | 73 | Payroll tickets from Finance are P2 from Monday 6:30 a.m. to Tuesday noon, Eastern, holidays included (Isabella). |
| R-042 | Injury report form | Added | 80 | Injury report form: P1, Safety duty phone (Bonnie). |
| R-043 | Somebody hurt (English) | Added | 81 | Somebody hurt, in any English message (Bonnie). |
| R-044 | Somebody hurt (French) | Added | 82 | Somebody hurt, in any French message (Bonnie). |
| R-045 | Near miss and hazards: form or message (EN+FR) | Added | 83 | Near misses and hazards, form or message, P3, no call (Bonnie). |
| R-046 | Clicked, opened it or gave a password (EN+FR) | Added | 90 | Clicked, opened it or gave a password: P1 and pages IT on-call (Katherine). |
| R-047 | Report suspicious email form | Added | 91 | Report suspicious email form: Security, P2 (Katherine). |
| R-048 | Says it looks like phishing or a scam (EN+FR) | Added | 92 | Says it looks like phishing or a scam: Security, P2 (Katherine). |
| R-049 | Outside mail about a change of bank | Added | 93 | Bank changes from outside: Security at P2, AP told at once. Not straight to the AP clerks, because look-alike addresses are sending them. |
| R-050 | HR question form | Added | 100 | HR question form (Theresa). |
| R-051 | HR matters by word stem (EN+FR) | Added | 101 | HR matters by word stem, English and French (Theresa). |
| R-052 | HR matters, whole words (English) | Added | 102 | HR matters, whole English words (Theresa). |
| R-053 | HR matters, whole words (French) | Added | 103 | HR matters, whole French words, with and without accents (Theresa). |
| R-054 | HR reply, Saint-Leonard | Added | 110 | French-first HR reply for Saint-Léonard. |
| R-055 | Safety reply, Saint-Leonard | Added | 111 | French-first Safety reply for Saint-Léonard. |
| R-056 | Outside mail about invoices and payments | Added | 120 | Vendor mail about invoices, statements and payments goes to Accounts Payable (Isabella). |
| R-057 | Mail to ap@ | Added | 121 | Mail to ap@ goes to Accounts Payable (Isabella). |
| R-058 | Line down form | Added | 130 | Line down form is P1 and pages. It was being marked P2 (Jose). |
| R-059 | A line or mill is stopped: any message (EN+FR) | Added | 131 | A stopped line or mill in any message pages, English or French (Jose). |

… (15 more rows in the original file)
