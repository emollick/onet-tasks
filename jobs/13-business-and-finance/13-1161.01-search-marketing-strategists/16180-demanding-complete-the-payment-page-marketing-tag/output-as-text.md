# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## POL-DS-014\_covering\_note.docx

[Open the file](output/POL-DS-014_covering_note.docx) · Word document, 38 KB

**POL-DS-014: payment page scripts and marketing tags**

**To:** Technology Policy Committee, through Tunde Abernathy **From:** Search Marketing Strategist **Date:** 22 July 2026 **Meeting:** 30 July 2026

**What we ask you to decide**

Adopt POL-DS-014 v1.0. That approves the scripts in Appendix A, commits eight items (29 of the 30 points held) to release R26.16 on 18 August, and accepts the dates in section 6. All are met before the QSA arrives on 14 September.

**Why**

A customer at checkout today gets up to 31 scripts on the page where the card is entered. After 18 August it is six. Our tag container also runs on Paybrook's bill pay page, beside an unframed card form, with session replay on. **That should not wait for you:** Treasury should clear it by 24 July, and Security should check whether any card data was recorded.

**What the business gives up**

- All analytics, advertising, testing and chat on payment pages, and on the rest of the account area, which shares the wallet's template.

- The Add payment info signal. Two campaigns (\$55,008 of Q2 spend) will bid on the completed delivery step instead. In all, 21% of the \$1.34 million that bids on conversions has its signal move to another page. None is lost.

- About 212 chats a month that start at payment, and the last six weeks of the trust badge test.

- ClickWarden and Reachwell on every page from 3 August, until their paperwork and hidden suppliers are cleared.

**Dates that matter**

**24 July:** bill pay page cleared, container access cut from eight publishers to three. **3 August:** ad signal moved. **11 August:** prebuy deposits move to Paybrook's page. **18 August:** R26.16, the last release before the freeze. **24 and 31 August, 7 September:** the three weekly scans the QSA wants. If R26.16 slips past 21 August, we lose one of those scans.

**Answers to those who objected**

| **Who**                | **Asked for**                                                                         | **Answer**                                                                                                                                                                                                                                                                                                    |
|------------------------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Jose Carroll**       | Ad tags to stay at payment; SAQ A exemption; Add payment info; ClickWarden everywhere | **No** to tags at payment. We file a Report on Compliance, so SAQ A does not apply, and a tag beside the card frames can cover or replace them. **Yes** to a substitute signal. Purchase still counts on the confirmation page. **No** to ClickWarden: it checks ad clicks, not cards, and has no data terms. |
| **Daniel Alvarez**     | TrailLink MasterTag in checkout; pixel unchanged                                      | **No** to the MasterTag at payment. Schedule B (B.2) excludes card pages and B.8 charges nothing for it. It stays on contact and delivery. **Yes** to the pixel on the confirmation page. He must give TrailLink written notice by 4 August.                                                                  |
| **Diana Spencer**      | Chat and the badge test at payment                                                    | **No.** 2% of chats start there, and 82% of payment views already reach confirmation. Even if chat caused the whole difference she quotes, that is about 57 orders a month. Customers have also typed card numbers into chat. It stays on cart, contact and delivery.                                         |
| **Layla Estrada**      | Write down what we already do                                                         | **No.** The exceptions fail for most tags. The scan missed this because it opened the page directly and left after 10 seconds.                                                                                                                                                                                |
| **Amanda Jenkins**     | Kestrel wherever card fields show, no fixed version                                   | **Yes.** v0.3 would have blocked it. It is checked weekly against Kestrel's signed change log.                                                                                                                                                                                                                |
| **Betty Fontenot**     | Banner, privacy notice, credit form, records                                          | **Yes** to all four. Customers' emails reach ad partners in the confirmation address until it is fixed on 18 August. Stopping sooner would switch off purchase tracking.                                                                                                                                      |
| **Graciela Gutierrez** | No more than 30 points                                                                | **Yes.** 29. Prebuy deposits move to a Paybrook page that is already built, with no release work.                                                                                                                                                                                                             |

Evidence, hosts and dates are in POL-DS-014_working_papers.xlsx, with the file behind each finding on sheet 9.

## POL-DS-014\_v1.0.docx

[Open the file](output/POL-DS-014_v1.0.docx) · Word document, 48 KB

| **Policy no.**     | POL-DS-014                                        |
|--------------------|---------------------------------------------------|
| **Version**        | 1.0, for adoption on 30 July 2026                 |
| **Policy owner**   | Matthew Gray, Manager, Security Governance        |
| **Drafting**       | Security Governance; Search and Digital Marketing |
| **Approving body** | Technology Policy Committee                       |
| **Parent policy**  | POL-DS-001 Information Security Policy            |
| **Effective**      | On adoption, with the dated clauses in section 6  |
| **Review**         | Annual. Next review by 30 July 2027               |

#### 1. Purpose

This policy controls the scripts and marketing tags that run in a customer's browser on pages where the Cooperative takes card payments. It supports PCI DSS v4.0.1 requirements 6.4.3 and 11.6.1. It also sets rules for customer data in tags and for who may change the tag container.

#### 2. Scope

2.1 This policy applies to every payment page the Cooperative operates or configures, on any domain. That includes pages a provider hosts for us. The pages are listed in Appendix A.

2.2 A page that only sends the customer on to a provider's payment page is not a payment page. https://www.ovfarmfuel.com/billpay is such a page. Clause 4.11 applies to it.

2.3 A script counts as running on a payment page if it runs in the same browser document, even if it was loaded on an earlier step. Until release R26.16 goes live, /checkout/contact, /checkout/delivery and /checkout/payment are one document.

2.4 A new payment page may not take a card until it is in Appendix A, its scripts are authorized and its monitoring is running. This includes reusing a closed Paybrook profile or hosted page.

2.5 The policy binds every employee, agency and vendor who can change those pages, the tag container GTM-N7QX4VB, the PageForge site offers.ovfarmfuel.com, or the Cooperative's Paybrook account.

#### 3. Definitions

| **Term**              | **Meaning**                                                                                                                                                                                                                                                                   |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Payment page**      | As defined in PCI DSS v4.0.1: a web page or form that captures card data from a customer, or submits it, to process a payment. It may be one document or one or more frames inside another page. We apply this policy to the page around the frames as well as to the frames. |
| **Script**            | Any code a customer's browser runs on a page, whether written in the page, loaded from our hosts or a third party, or loaded by another script.                                                                                                                               |
| **Marketing tag**     | A script or image used for analytics, advertising, affiliate tracking, session replay, heatmaps, A/B testing, chat, pop-ups, call tracking or ad-click checking.                                                                                                              |
| **Authorized script** | A script listed in Appendix A with a named owner, a written justification and an integrity method, approved under clause 4.4.                                                                                                                                                 |
| **Tag container**     | Google Tag Manager container GTM-N7QX4VB, or any other tool that can add scripts to a page without a release.                                                                                                                                                                 |
| **Shared head**       | The part of the www templates that loads the Consently banner, the tag container and Splitfoundry.                                                                                                                                                                            |
| **Baseline**          | The last approved record of the scripts and security headers on a payment page.                                                                                                                                                                                               |

#### 4. Policy

##### 4.1 Scripts allowed on payment pages

4.1.1 Only authorized scripts may load or run on a payment page.

4.1.2 A script may be authorized only if it is needed to take the payment, to screen the card for fraud, or to make the page work.

4.1.3 Marketing tags may not be authorized for a payment page.

4.1.4 Each payment page on www.ovfarmfuel.com must send an enforced Content-Security-Policy header that allows only the hosts in Appendix B. It may not use wildcards, 'unsafe-inline' or 'unsafe-eval' for scripts. Violations are reported to the SIEM.

##### 4.2 Integrity

4.2.1 Every authorized script must have one of these integrity methods, recorded in Appendix A.

| **Method** | **Used for**                             | **How it works**                                                                                                                                              |
|------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A**      | Our own scripts on static.ovfarmfuel.com | Subresource Integrity hash written by the build. The weekly scan confirms it. New hashes are approved with each release.                                      |
| **B**      | Paybrook fields.js                       | Exact host in the Content-Security-Policy. Weekly file comparison. Any change is confirmed in writing with Paybrook before it is accepted.                    |
| **C**      | Kestrel ovff.js and tags.js              | Exact host in the Content-Security-Policy. Kestrel rebuilds the file daily, so each week its signed change log is checked against the changes the scan found. |
| **D**      | Pages hosted by Paybrook                 | Paybrook's responsibility under its attestation of compliance. The weekly scan confirms that only Paybrook's own script loads.                                |

4.2.2 A script whose change cannot be explained under its method is treated as unauthorized and removed under clause 4.10.

##### 4.3 Keeping marketing tags off

4.3.1 The tag container, the consent banner and the A/B testing script must not be present on a payment page. On www this is done by switching off the shared head for the page's template.

4.3.2 Triggers and exceptions inside Google Tag Manager are not an accepted way to keep a tag off a payment page.

4.3.3 The tag container field on every Paybrook hosted page must stay empty.

4.3.4 The consent banner must be present, and load first, on every page where analytics or advertising tags run. It is not required on a page where none run.

##### 4.4 Authorization

4.4.1 A script must be approved in writing before it loads on a payment page. Publishing a container version, or releasing code, is not approval.

4.4.2 The request states the script's address, supplier, page, owner, business or technical justification, integrity method and any further scripts it loads. The supplier must be on the web vendor register with a current contract and signed data terms. A supplier that handles card data must also have a current PCI DSS attestation.

4.4.3 Matthew Gray approves. Graciela Gutierrez reviews the technical facts first. In his absence she may approve a script that her team does not own. Nobody approves a script they requested.

4.4.4 The Committee's adoption of this policy approves the scripts in Appendix A. Security Governance may update Appendix A between reviews under this clause and reports changes to the Committee at its next meeting.

##### 4.5 Inventory

4.5.1 Security Governance keeps the script inventory. For each script it records the page, address, supplier, owner, justification, approval, integrity method and how the script arrives.

4.5.2 The inventory is built from browser captures that follow a customer's path: arriving directly, from a Google ad and from a TrailLink partner, and staying at least 45 seconds. It is checked against the tag container, the Paybrook account settings and the PageWatch results. No single tool is enough.

4.5.3 It is refreshed after every www release that touches a payment page, after any change to a hosted page, and at least every quarter.

##### 4.6 Monitoring

4.6.1 Every payment page is scanned at least once every seven days for added, changed or missing scripts and for changes to its security headers, as the customer's browser receives them.

4.6.2 The scan follows the paths and dwell time in clause 4.5.2. If PageWatch cannot reach a page, a browser capture in the same week, compared with the baseline, counts as the scan.

4.6.3 Every difference alerts Security Governance. A named person reviews it by the next business day and records the result. A baseline changes only after that review. Automatic re-baselining is switched off.

##### 4.7 Customer data in tags

4.7.1 No tag may collect card data, Social Security numbers, passwords or security codes. Session replay must mask everything typed into a form.

4.7.2 No advertising partner may receive a customer's name, email address or phone number in readable form. That includes page addresses, which must not contain them.

4.7.3 A coded (SHA-256) email address may be sent only to measure our own advertising, and only when the customer has consented.

##### 4.8 Tag container access

4.8.1 Only Layla Estrada, the Search Marketing Strategist and Graciela Gutierrez may publish GTM-N7QX4VB. Graciela Gutierrez publishes only under clause 4.10. Vendors and agencies have no access unless a current contract requires it, and may never publish.

4.8.2 Every user has 2-Step Verification on. Search and Digital Marketing reviews the user list every quarter and removes leavers within one business day.

4.8.3 Someone other than the requester approves each publish. The version note names the change and the approver.

4.8.4 A supplier's tag may run from the container on any page only if the supplier is on the web vendor register with a current contract and signed data terms, and every further supplier it loads is named there.

##### 4.9 Exceptions

4.9.1 Only the Manager, Security Governance may grant an exception, in writing, with an owner, a reason, a substitute control and an end date no more than 90 days away. He tells the Committee Secretary within two business days.

4.9.2 No exception may add a marketing tag to a payment page, or allow a script that is missing from the inventory. If a change in section 6 is late, scripts already listed for removal may stay under an exception of no more than 30 days. No exceptions are open at adoption.

##### 4.10 Removal in an emergency

4.10.1 If an unauthorized or suspect script is found on a payment page, Web Engineering, a container publisher or Treasury removes it at once and without prior approval. The target is four hours from the alert. If it cannot be removed, the page stops taking cards.

4.10.2 Whoever removes it tells Security Governance the same day. Security Governance keeps the evidence, checks whether card data was exposed, and brings in Treasury for the acquirer and Legal for customers.

4.10.3 The www change freeze does not delay a removal. The script returns only after approval under clause 4.4. If Kestrel is removed, Treasury is told immediately, because the chargeback guarantee stops.

##### 4.11 Sensitive pages that are not payment pages

4.11.1 Advertising and affiliate tags, session replay, heatmaps, ad-click checking, chat, pop-ups and call tracking may not run on /credit/apply, which collects Social Security numbers, or on /billpay, which starts a payment. A container exception that acts on every event is accepted here.

#### 5. Roles and responsibilities

| **Who**                                                    | **Responsible for**                                                                                                                                                |
|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Matthew Gray, Manager, Security Governance                 | Owns this policy. Approves scripts and exceptions. Keeps the inventory. Runs weekly monitoring and reviews alerts. Deals with the QSA.                             |
| Graciela Gutierrez, Manager, Web Engineering               | Page templates, Content-Security-Policy, integrity hashes, browser captures and technical review. Owns our first-party scripts.                                    |
| Amanda Jenkins, Director, Payments and Treasury Operations | Paybrook account settings and hosted pages. Owns the Paybrook and Kestrel scripts. Obtains their attestations, the responsibility matrix and Kestrel's change log. |
| Layla Estrada, Director, Search and Digital Marketing      | Owns the tag container, its user list and the PageForge site.                                                                                                      |
| Search Marketing Strategist                                | Maintains and publishes the container. Keeps conversions on pages without card entry.                                                                              |
| Jose Carroll, Daniel Alvarez, Diana Spencer                | Own the advertising, affiliate, and chat, replay and testing tags. Answer for every further supplier those tags load.                                              |
| Betty Fontenot, Associate General Counsel                  | Privacy notice, consent banner, data terms and retention advice.                                                                                                   |
| Tunde Abernathy, Committee Secretary                       | Receives exception and slippage notices. Tests compliance through Internal Audit.                                                                                  |

#### 6. Effective date and transition

This policy takes effect when the Committee adopts it. The clauses below take effect on the date shown, each tied to a named change. All are in force before fieldwork opens on Monday 14 September 2026.

| **Clause**                                                                         | **Takes effect**          | **Named change**                                                                                                                                         | **Responsible**                                            |
|------------------------------------------------------------------------------------|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| 4.1, 4.2, 4.3.1 to 4.3.3 for the bill pay hosted page; 4.7.1; 4.8.1 to 4.8.3; 4.11 | On adoption, 30 July 2026 | By 24 July: container ID cleared in the Paybrook account; GTM publish A; container access cut                                                            | Amanda Jenkins; Search Marketing Strategist; Layla Estrada |
| 4.8.4                                                                              | Monday 3 August 2026      | GTM publish B: ClickWarden and Reachwell paused                                                                                                          | Search Marketing Strategist                                |
| 4.1, 4.2 and 4.3.1 to 4.3.3 for prebuy deposits; 4.3.4                             | Tuesday 11 August 2026    | Card entry moves from offers.ovfarmfuel.com/prebuy-2026 to Paybrook hosted page ovff-deposit; GTM publish C; consent banner confirmed on the offers site | Amanda Jenkins; Layla Estrada                              |
| 4.1, 4.2 and 4.3.1 to 4.3.3 for checkout, autoship and wallet; 4.7.2; 4.7.3        | Tuesday 18 August 2026    | Release R26.16: WEB-3301, 3302, 3303, 3304, 3305, 3306, 3310 and 3311; GTM publish D                                                                     | Graciela Gutierrez; Search Marketing Strategist            |
| 4.6                                                                                | Monday 24 August 2026     | PageWatch set to weekly on all payment pages with an approved baseline. Weekly scans of the existing monitors start 3 August                             | Matthew Gray                                               |
| 4.5                                                                                | Wednesday 26 August 2026  | Inventory rebuilt from captures made after R26.16                                                                                                        | Matthew Gray                                               |

Until the date for its page, the scripts already running on P1, P2, P3 and P5 are treated as known and due for removal. They are listed with their removal dates in the working papers for SEC-4417. From adoption, clause 4.4 applies to any new script, and none may be added to those pages without approval.

If a named change will be late, the person responsible tells the Manager, Security Governance before the date. He tells the Committee Secretary and the QSA the new date the same day. The page must then stop taking cards or have an exception under clause 4.9.

#### 7. Records

7.1 Keep script approvals, justifications, inventories, scan results, alert reviews, exceptions and emergency removals for at least three years. For an approval, the three years start when the approval ends.

7.2 Records are kept by Security Governance and given to the QSA on request.

#### 8. How compliance is tested

| **Clause** | **Test**                                                                                                                     | **Evidence**                           | **QSA request** |
|------------|------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|-----------------|
| 2, App. A  | Compare the page list with the Paybrook account export and the www route list. Every place that takes a card is listed.      | Appendix A; Paybrook export            | ER-17           |
| 4.1, 4.3   | Open each payment page as a customer, from three traffic sources. Only Appendix A scripts load. Read the header.             | Captures; response header              | ER-18           |
| 4.2        | Each script has its method in place: integrity attribute, allowed host, change log.                                          | Page source; build record; Kestrel log | ER-19           |
| 4.4, 4.5   | Each script in the capture has an owner, a justification and an approval dated before it loaded.                             | Inventory; approvals                   | ER-18, ER-21    |
| 4.6        | Cycles of 24 August, 31 August and 7 September cover every page, with dated reviews.                                         | PageWatch records                      | ER-20           |
| 4.7, 4.11  | Place an order and read what each partner receives. No readable contact details. No barred tag on /credit/apply or /billpay. | Captures                               | Internal Audit  |
| 4.8        | Compare the container user list with clause 4.8.1.                                                                           | User export                            | ER-21           |

#### Appendix A. Payment pages and authorized scripts

##### A.1 Payment pages

| **Page** | **Address**                                       | **Form of card entry**                           | **Served by**                 | **Status**                             |
|----------|---------------------------------------------------|--------------------------------------------------|-------------------------------|----------------------------------------|
| **P1**   | https://www.ovfarmfuel.com/checkout/payment       | Paybrook card frames in our page                 | OVFF; frames by Paybrook      | Live                                   |
| **P2**   | https://www.ovfarmfuel.com/autoship/enroll?step=2 | Paybrook card frames in our page, step 2 only    | OVFF; frames by Paybrook      | Live                                   |
| **P3**   | https://www.ovfarmfuel.com/account/wallet         | Paybrook card frames in our page, to save a card | OVFF; frames by Paybrook      | Live                                   |
| **P4**   | https://secure.paybrook.com/hpp/ovff-billpay      | Card form in Paybrook's page                     | Paybrook; configured by us    | Live                                   |
| **P5**   | https://offers.ovfarmfuel.com/prebuy-2026         | Paybrook card frames in a PageForge page         | PageForge; frames by Paybrook | Payment page until 11 August 2026      |
| **P6**   | https://secure.paybrook.com/hpp/ovff-deposit      | Card form in Paybrook's page                     | Paybrook; configured by us    | Live 11 to 31 August 2026, then closed |

##### A.2 Authorized scripts

This list is complete from the date section 6 gives for each page. Anything else is unauthorized. The asterisk stands for a build number, which changes with each release. The inventory records the current name and hash.

| **Script**                                              | **Page**   | **Supplier** | **Owner**          | **Justification**                                                                                                                              | **Integrity method** |
|---------------------------------------------------------|------------|--------------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| https://static.ovfarmfuel.com/checkout/runtime.\*.js    | P1         | OVFF         | Graciela Gutierrez | Starts the checkout application. Without it the payment step does not load.                                                                    | A                    |
| https://static.ovfarmfuel.com/checkout/vendor.\*.js     | P1         | OVFF         | Graciela Gutierrez | Library bundle the checkout application runs on. Includes our error monitoring.                                                                | A                    |
| https://static.ovfarmfuel.com/checkout/app.\*.js        | P1         | OVFF         | Graciela Gutierrez | The checkout application. Draws the payment step, loads the card fields and places the order.                                                  | A                    |
| https://static.ovfarmfuel.com/cms/jquery-3.7.1.min.js   | P2, P3     | OVFF-hosted  | Graciela Gutierrez | Library that our server-rendered page code and its forms run on.                                                                               | A                    |
| https://static.ovfarmfuel.com/cms/site.\*.js            | P2, P3     | OVFF         | Graciela Gutierrez | Shared first-party code for the header, menus and forms of the template this page is built from.                                               | A                    |
| https://static.ovfarmfuel.com/cms/autoship-enroll.\*.js | P2         | OVFF         | Graciela Gutierrez | Runs autoship enrollment. Loads the card fields and creates the subscription.                                                                  | A                    |
| https://js.paybrook.com/v3/fields.js                    | P1, P2, P3 | Paybrook     | Amanda Jenkins     | Draws Paybrook's card number, expiry and CVC frames and returns the token we charge. A card payment cannot be taken without it.                | B                    |
| https://cdn.kestrelrisk.com/k/ovff.js                   | P1, P2, P3 | Kestrel Risk | Amanda Jenkins     | Screens the card for fraud. Required wherever Paybrook card fields are shown, or the chargeback guarantee, worth \$412,000 last year, is void. | C                    |
| https://h.kestrel-dn.com/tags.js                        | P1, P2, P3 | Kestrel Risk | Amanda Jenkins     | Device signal that Kestrel's main script loads and needs to complete its screening.                                                            | C                    |
| https://secure.paybrook.com/assets/hpp.\*.js            | P4, P6     | Paybrook     | Amanda Jenkins     | Paybrook's own page code. Draws the form and submits the payment. Covered by Paybrook's attestation of compliance (March 2026).                | D                    |

#### Appendix B. Hosts allowed on www payment pages

| **Directive**                             | **Allowed on P1, P2 and P3**                                                                               |
|-------------------------------------------|------------------------------------------------------------------------------------------------------------|
| **default-src**                           | 'none'                                                                                                     |
| **script-src**                            | https://static.ovfarmfuel.com https://js.paybrook.com https://cdn.kestrelrisk.com https://h.kestrel-dn.com |
| **connect-src**                           | 'self' https://api.paybrook.com https://collect.kestrelrisk.com                                            |
| **frame-src**                             | https://fields.paybrook.com https://3ds.paybrook.com                                                       |
| **img-src**                               | 'self' https://h.kestrel-dn.com and, on P2 and P3 only, https://img.ovfarmfuel.com                         |
| **style-src, font-src**                   | https://static.ovfarmfuel.com                                                                              |
| **form-action**                           | 'self'                                                                                                     |
| **base-uri, object-src, frame-ancestors** | 'none'                                                                                                     |

P4 and P6 are Paybrook's pages and the Cooperative sets no header there. The only host expected is https://secure.paybrook.com.

#### Change log

| **Version** | **Date**     | **By**                       | **Change**                                            |
|-------------|--------------|------------------------------|-------------------------------------------------------|
| 0.1         | 11 May 2026  | M. Gray                      | Outline                                               |
| 0.2         | 8 June 2026  | M. Gray                      | Section 4 added                                       |
| 0.3         | 6 July 2026  | M. Gray                      | Scope, monitoring; issued for positions               |
| 1.0         | 22 July 2026 | Search and Digital Marketing | Completed for adoption. Rules changed as listed below |

##### Rules changed from v0.3

| **Clause**    | **Change**                                                                                     | **Reason**                                                                                                                                                    | **Source**                                                                                                    |
|---------------|------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **2.1**       | Two listed pages become a rule covering every payment page, with six pages in Appendix A.      | Four live merchant IDs take cards. v0.3 missed autoship, the wallet, the bill pay hosted page and prebuy.                                                     | paybrook_account_config_2026-07-08.json; web_platform_routes_and_backlog.xlsx                                 |
| **2.1, 2.2**  | /billpay is no longer a payment page. The Paybrook page it leads to is.                        | /billpay takes an account number and amount, then redirects. The card is typed on Paybrook's page, where our container was loading.                           | autoship_and_billpay_2026-07-07.har; web_platform_routes_and_backlog.xlsx, R021                               |
| **3**         | Definitions written.                                                                           | Were to be decided.                                                                                                                                           | PCI DSS v4.0.1; HarrowPell_ROC_2026_scoping_letter.pdf                                                        |
| **4.1**       | "No third-party script" becomes "only authorized scripts", with marketing tags barred.         | A card cannot be taken without Paybrook's script, and the chargeback guarantee needs Kestrel's. v0.3 would have stopped payments.                             | paybrook_account_config_2026-07-08.json; FW_POL-DS-014_positions.eml, A. Jenkins                              |
| **4.2**       | A hash on every script becomes one of four methods.                                            | Paybrook publishes no hash and Kestrel rebuilds its file daily.                                                                                               | paybrook_account_config_2026-07-08.json; web_vendor_register_and_GTM_access.xlsx                              |
| **4.3**       | The GTM exception is replaced by taking the container off the page.                            | The exception acts only on Page View. Six of the nine tags carrying it fire on other events, and it cannot unload a script carried over from an earlier step. | GTM-N7QX4VB_v318.json; store_checkout_2026-07-07.har                                                          |
| **4.4**       | Publishing is no longer authorization. Written approval comes first.                           | Eight accounts can publish, including a former agency. Requirement 6.4.3 asks for approval and justification of each script.                                  | web_vendor_register_and_GTM_access.xlsx; HarrowPell_ROC_2026_scoping_letter.pdf                               |
| **4.5**       | The inventory is built from captures and several sources, not PageWatch alone.                 | The July scan listed 20 scripts at checkout. A customer got 29, or 31 from TrailLink. The QSA raised single-tool inventories in 2025.                         | pagewatch_monthly_scan_May-Jul2026.csv; store_checkout_2026-07-07.har; HarrowPell_ROC_2026_scoping_letter.pdf |
| **4.6**       | Monthly becomes weekly. Automatic re-baselining ends.                                          | The Standard asks for weekly. 56 changes were accepted in June and July with no reviewer note.                                                                | pagewatch_monthly_scan_May-Jul2026.csv; HarrowPell_ROC_2026_scoping_letter.pdf                                |
| **4.7**       | Written.                                                                                       | Readable email addresses reach advertising partners today, against the privacy notice.                                                                        | store_checkout_2026-07-07.har; FW_POL-DS-014_positions.eml, B. Fontenot                                       |
| **4.8**       | Written.                                                                                       | Former agency and vendor accounts can still publish. Three suppliers on our pages are not on the vendor register.                                             | web_vendor_register_and_GTM_access.xlsx; store_checkout_2026-07-07.har                                        |
| **4.9**       | Security Governance grants exceptions, not a department head. Limit is 90 days, not 12 months. | A department head could approve their own tag for longer than an assessment cycle.                                                                            | POL-DS-014_draft_v0.3.docx; FW_POL-DS-014_positions.eml, T. Abernathy                                         |
| **4.10**      | Written.                                                                                       | Was to be decided.                                                                                                                                            | POL-DS-014_draft_v0.3.docx                                                                                    |
| **4.11**      | New clause.                                                                                    | Legal asked for protection of the credit application. /billpay starts a payment.                                                                              | FW_POL-DS-014_positions.eml, B. Fontenot                                                                      |
| **5, 8**      | Roles named. Test table added.                                                                 | The QSA asks who approves scripts, and has to test the policy.                                                                                                | HarrowPell_ROC_2026_scoping_letter.pdf, ER-21                                                                 |
| **6**         | Full effect on adoption becomes dated clauses.                                                 | The Committee will not adopt a policy we breach on day one. The last release before the freeze is 18 August.                                                  | FW_POL-DS-014_positions.eml, T. Abernathy; web_platform_routes_and_backlog.xlsx, Releases                     |
| **7**         | Three-year retention.                                                                          | Legal's advice.                                                                                                                                               | FW_POL-DS-014_positions.eml, B. Fontenot                                                                      |
| **App. A, B** | Completed.                                                                                     | Were to be decided.                                                                                                                                           | POL-DS-014_working_papers.xlsx                                                                                |

## POL-DS-014\_working\_papers.xlsx

[Open the file](output/POL-DS-014_working_papers.xlsx) · Excel workbook, 73 KB

**Sheet: Read me**

| POL-DS-014 working papers, SEC-4417 |   |
|---|---|
| Prepared 22 July 2026 for the Technology Policy Committee meeting on Thursday 30 July 2026. |   |
| Page codes P1 to P6 are used on every sheet and in the policy. "Captured" means the item was seen in Graciela Gutierrez's browser captures of 7 July 2026. "Derived" means it follows from the container, template or contract but nobody has yet captured the page. |   |
| Sheet | What it holds |
| 1 Payment pages | Every payment page we operate or configure (P1 to P6), and every page considered and ruled out. |
| 2 Script inventory | Each script on each payment page today: 133 page-and-script pairs, 38 different scripts. How it arrives, owner, decision, justification. |
| 3 GTM tags | All 55 tags in GTM-N7QX4VB v318 and what happens to each. |
| 4 GTM changes | Exact trigger, variable and setting changes, by publish. |
| 4b GTM access | Who can do what in the container, today and from 24 July. |
| 5 CSP hosts | Hosts to allow on each payment page, by directive, and the header to set. For Graciela Gutierrez. |
| 6 Conversions | Each conversion action our campaigns bid on: where it fires now, where it will fire, and Q2 spend bidding on it. |
| 7 Backlog R26.16 | The eight items wanted in R26.16 (29 of 30 points), what was left out, and what each item must do to be accepted. |
| 8 Calendar | What happens on which date from now to fieldwork, and who does it. |
| 9 Findings | What the evidence shows, with the file behind each finding. |
| 10 Open points | What the evidence does not settle, what was assumed, and who confirms it by when. |
| 11 Q2 campaigns | Campaign data behind sheet 6, copied from paid\_search\_Q2\_2026.xlsx. |
| Page codes |   |
| P1 | https://www.ovfarmfuel.com/checkout/payment |
| P2 | https://www.ovfarmfuel.com/autoship/enroll?step=2 |
| P3 | https://www.ovfarmfuel.com/account/wallet |
| P4 | https://secure.paybrook.com/hpp/ovff-billpay |
| P5 | https://offers.ovfarmfuel.com/prebuy-2026   (payment page until Tue 11 Aug 2026) |
| P6 | https://secure.paybrook.com/hpp/ovff-deposit   (payment page from Tue 11 Aug 2026) |

**Sheet: 1 Payment pages**

| Payment pages |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Four live merchant IDs are taking cards. v0.3 covered one of their pages and one page that is not a payment page. Five payment pages are live today; the prebuy page is replaced by a Paybrook-hosted page on 11 August. |   |   |   |   |   |   |   |   |   |
| "Payment page" is applied as PCI DSS v4.0.1 and the QSA's letter of 22 June 2026 apply it: a page that takes card data, a page of ours that embeds a provider's card fields, or a provider-hosted page we configure. |   |   |   |   |   |   |   |   |   |
| Code | Address | Result | Form of card entry | Who serves it | Paybrook merchant ID and profile | June 2026 views | Reason | What happens | Source |
| P1 | https://www.ovfarmfuel.com/checkout/payment | Payment page | Three Paybrook card frames (number, expiry, CVC) inside our page | OVFF serves the page; Paybrook serves the frames | OVFF Store Online (…7728), profile ovff | 33042 | Client route: the browser document starts at /checkout/contact, so everything loaded there is still running here. Until 18 Aug the three checkout steps are one payment document. | Stays. Becomes its own document with six authorized scripts on 18 Aug (WEB-3301, 3303). | web\_platform\_routes\_and\_backlog.xlsx, R008; store\_checkout\_2026-07-07.har, 14:12:16; paybrook\_account\_config\_2026-07-08.json |
| P2 | https://www.ovfarmfuel.com/autoship/enroll?step=2 | Payment page | Three Paybrook card frames inside our page, at step 2 | OVFF serves the page; Paybrook serves the frames | OVFF Autoship (…7730), profile ovff-sub | 9352 | Step 2 appears in place, so everything loaded at step 1 is still running. Missing from v0.3. Views are for /autoship/enroll, both steps. | Stays. Card step becomes its own document and template on 18 Aug (WEB-3304, 3303). Asked to keep this address. | web\_platform\_routes\_and\_backlog.xlsx, R011; autoship\_and\_billpay\_2026-07-07.har, 15:03:11; paybrook\_account\_config\_2026-07-08.json |
| P3 | https://www.ovfarmfuel.com/account/wallet | Payment page | Three Paybrook card frames inside our page, to save a card | OVFF serves the page; Paybrook serves the frames | Profile not stated in the export; probably ovff (save\_card is true) | 6904 | No order is placed here, but the page collects card data that is later charged. That meets the PCI definition. Missing from v0.3. Not captured. | Stays. Shared head comes off the account template on 18 Aug (WEB-3303). | web\_platform\_routes\_and\_backlog.xlsx, R018 and Templates sheet; paybrook\_account\_config\_2026-07-08.json |
| P4 | https://secure.paybrook.com/hpp/ovff-billpay | Payment page | Card form in Paybrook's own page. No card frames appear in the capture | Paybrook serves the page; we configure it | OVFF Fuel Bill Pay (…7729) |   | Our theme setting loads GTM-N7QX4VB into Paybrook's page, in the same document as the card form. 20 scripts of ours ran beside one of Paybrook's. Paybrook's attestation excludes what we configure (matrix row 14). Missing from v0.3. | Stays. Container ID cleared by Fri 24 July. Then Paybrook's script only. | autoship\_and\_billpay\_2026-07-07.har, 15:03:57 to 15:04:35; paybrook\_account\_config\_2026-07-08.json, hosted\_pages; web\_vendor\_register\_and\_GTM\_access.xlsx, Paybrook row |
| P5 | https://offers.ovfarmfuel.com/prebuy-2026 | Payment page until 11 Aug 2026 | Paybrook card frames in a PageForge landing page. Includes ?fuel=oil | PageForge serves the page; we configure it; Paybrook serves the frames | OVFF Prebuy Deposits (…7731), profile ovff-prebuy |   | Took a card on 8 July 2026. Outside the www route list, so nobody had it on a list. PageForge cannot set response headers on our plan. Not captured. Missing from v0.3. | Card fields come off on Tue 11 Aug. The page stays as the landing page and sends customers to P6. | paybrook\_account\_config\_2026-07-08.json, profile ovff-prebuy, last\_tokenized 2026-07-08; GTM-N7QX4VB\_v318.json, triggers 23 and 32; web\_vendor\_register\_and\_GTM\_access.xlsx, PageForge row |
| P6 | https://secure.paybrook.com/hpp/ovff-deposit | Payment page from 11 Aug 2026 | Card form in Paybrook's own page | Paybrook serves the page; we configure it | OVFF Prebuy Deposits (…7731) |   | Already built and marked "ready" in the Paybrook account, with the container field empty. Takes over from P5. | Live Tue 11 Aug to Mon 31 Aug, when the prebuy season closes. Keep on the ER-17 list even though it is closed at fieldwork. | paybrook\_account\_config\_2026-07-08.json, hosted\_pages ovff-deposit; paid\_search\_Q2\_2026.xlsx, Google conversions, Prebuy deposit |
|   | https://www.ovfarmfuel.com/billpay | Not a payment page | Fuel account number and amount only | OVFF |   | 34120 | v0.3 lists it. It takes no card data: it posts to /billpay/start and a 303 redirect sends the customer to P4. | Covered by clause 4.11 instead, because it starts a payment. Marketing tags stay off. | web\_platform\_routes\_and\_backlog.xlsx, R021; autoship\_and\_billpay\_2026-07-07.har, 15:03:56 |
|   | https://www.ovfarmfuel.com/billpay/thanks | Not a payment page | None | OVFF |   | 29417 | Return page after payment. | No change. GA4 billpay\_complete stays here. | web\_platform\_routes\_and\_backlog.xlsx, R022 |
|   | https://www.ovfarmfuel.com/checkout/contact and /checkout/delivery | Not payment pages from 18 Aug | Email, phone, name, address | OVFF |   |   | Today they share one browser document with P1, so their scripts count as P1's. From R26.16 they are separate. | Marketing tags and chat stay. | web\_platform\_routes\_and\_backlog.xlsx, R006 and R007; store\_checkout\_2026-07-07.har |
|   | https://www.ovfarmfuel.com/checkout/confirmation | Not a payment page | None | OVFF |   | 27094 | Shows the order after payment. Becomes its own document in R26.16. | Purchase conversions stay here. | web\_platform\_routes\_and\_backlog.xlsx, R009 |
|   | https://www.ovfarmfuel.com/autoship and /autoship/welcome | Not payment pages | None | OVFF |   |   | Landing page and welcome page. No card fields. | /autoship/welcome receives the autoship conversions from 18 Aug. | web\_platform\_routes\_and\_backlog.xlsx, R010 and R013 |
|   | https://www.ovfarmfuel.com/autoship/manage | Not a payment page | Skip and reschedule only | OVFF |   | 22417 | No card fields. Changing the card is done in the wallet (P3). | Shares the account template, so the shared head comes off here too. | web\_platform\_routes\_and\_backlog.xlsx, R012 |
|   | Other /account pages and /returns/start | Not payment pages | Login, addresses, preferences, meter reading, return reason | OVFF |   |   | No card fields. Refunds go to the original tender. | Share the account template with P3, so the shared head comes off here too. | web\_platform\_routes\_and\_backlog.xlsx, R014 to R017, R019, R020, R039 |
|   | https://www.ovfarmfuel.com/cart and /gift-cards | Not payment pages | Quantity, promo code; gift amount, message | OVFF |   |   | Gift card purchases go through the cart and are paid at P1. | No change. | web\_platform\_routes\_and\_backlog.xlsx, R005 and R030 |
|   | https://www.ovfarmfuel.com/gift-cards/balance | Not a payment page | OVFF gift card number and PIN | OVFF |   | 8127 | Closed-loop card with no network brand, so it is not payment card data. | No change. | web\_platform\_routes\_and\_backlog.xlsx, R031 |
|   | https://www.ovfarmfuel.com/credit/apply | Not a payment page | Name, date of birth, SSN, farm income | OVFF, posts to Upstate AgriLend |   | 1204 | No card data. Highly sensitive all the same. | Covered by clause 4.11: no advertising tags or replay from 24 July. | web\_platform\_routes\_and\_backlog.xlsx, R032; FW\_POL-DS-014\_positions.eml, B. Fontenot 9 July |
|   | https://www.ovfarmfuel.com/membership/join and /events/register | Not payment pages | Contact details | OVFF |   |   | The \$10 share is billed at the register. Events are free. | No change. | web\_platform\_routes\_and\_backlog.xlsx, R042 and R036 |
|   | Field Day page on offers.ovfarmfuel.com | Not a payment page | Was card frames | PageForge / Paybrook | OVFF Field Day (…7733), profile ovff-fieldday |   | Closed. Profile disabled, last card 13 September 2025. | Keep the profile disabled. Using it again needs approval under clause 2.4. | paybrook\_account\_config\_2026-07-08.json |
|   | https://offers.ovfarmfuel.com/chick-days | Not a payment page | None evidenced | PageForge |   |   | Demand Gen landing page. No Paybrook profile or container trigger points to a payment here. | No change. Confirm by eye with the P5 capture. | paid\_search\_Q2\_2026.xlsx, Google campaigns; paybrook\_account\_config\_2026-07-08.json |
|   | All other www routes | Not payment pages | No card fields | OVFF |   |   | Every other route in the 46-route list was read. None shows Paybrook frames. | No change. | web\_platform\_routes\_and\_backlog.xlsx, Routes sheet |

**Sheet: 2 Script inventory**

| Script inventory, as of 7 July 2026, with decisions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Script files today, then after the changes:  P1: 31 to 6;  P2: 31 to 6;  P3: 27 to 5;  P4: 21 to 1;  P5: 23 to 0.  P6 (from 11 August): one Paybrook script expected. Inline code is listed as one extra row per page. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scripts inside Paybrook's own card and 3-D Secure frames are Paybrook's responsibility under its attestation and are not listed. "Remove" justifications state why the script is not authorized. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| File names carry a build number (for example app.77d0c2.js). R26.16 will change the first-party ones. The new names and hashes are recorded at the 19 August baseline. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Page | Script | Supplier | On vendor register? | How it gets there | GTM tag | Owner | Decision | Written justification | Integrity method if authorized | Approved by, or removed by | Date | How we know | Source | In PageWatch scan of 6 July? |
| 1 | P1 | https://cdn.consently.io/banner.js | Consently | Yes | Hard-coded in the shared head of the www template |   | Betty Fontenot | Remove | Not needed to take a payment. Legal requires the banner only where analytics or advertising tags run, and none will run here. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.768 UTC | Yes |
| 2 | P1 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | Google Tag Manager | Yes | Hard-coded in the shared head of the www template |   | Layla Estrada | Remove | The container can add any script to the page at any publish, so nothing on the page could be held to an approved list while it is there. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.810 UTC | Yes |
| 3 | P1 | https://cdn.splitfoundry.com/projects/20991.js | Splitfoundry | Yes | Hard-coded in the shared head of the www template |   | Diana Spencer | Remove | Rewrites page content before it is shown, next to the card fields. No PCI attestation. Not needed to take a payment. The trust badge test ends when the script comes off. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.863 UTC | Yes |
| 4 | P1 | https://browser.faultline-cdn.com/7.4.1/bundle.min.js | Faultline | Yes | Script tag in the checkout-app template |   | Graciela Gutierrez | Remove | Duplicate. The same library has been inside our own vendor.js since R26.04, so error monitoring continues without it (WEB-3310). |   | R26.16, live Tue 18 Aug 2026 (WEB-3310) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.909 UTC | Yes |
| 5 | P1 | https://static.ovfarmfuel.com/checkout/runtime.9c1e04.js | OVFF (first party) | n/a, our code | Script tag in the checkout-app template |   | Graciela Gutierrez | Authorize | Starts the checkout application. Without it the payment step does not load. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.936 UTC | Yes |
| 6 | P1 | https://static.ovfarmfuel.com/checkout/vendor.51ab7e.js | OVFF (first party) | n/a, our code | Script tag in the checkout-app template |   | Graciela Gutierrez | Authorize | Library bundle the checkout application runs on. Also carries our error monitoring, so the separate Faultline file can go. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.974 UTC | Yes |
| 7 | P1 | https://static.ovfarmfuel.com/checkout/app.77d0c2.js | OVFF (first party) | n/a, our code | Script tag in the checkout-app template |   | Graciela Gutierrez | Authorize | The checkout application. Draws the payment step, loads the card fields and places the order. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:11:34.992 UTC | Yes |
| 8 | P1 | https://www.googletagmanager.com/gtag/js?id=G-4T9ZK1M7RL | Google Analytics 4 | Yes | Tag in GTM-N7QX4VB | 101 | Layla Estrada | Remove | Analytics. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.076 UTC | Yes |
| 9 | P1 | https://www.googletagmanager.com/gtag/js?id=AW-10482277613 | Google Ads | Yes | Tag in GTM-N7QX4VB | 102 | Jose Carroll | Remove | Advertising. Not needed to take a payment. The conversions it carries move to pages with no card entry. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.156 UTC | Yes |
| 10 | P1 | https://connect.facebook.net/en\_US/fbevents.js | Meta Pixel | Yes | Tag in GTM-N7QX4VB | 132 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.188 UTC | NO |
| 11 | P1 | https://connect.facebook.net/signals/config/604418827735190 | Meta Pixel | Yes | Loaded by fbevents.js | 132 | Jose Carroll | Remove | Advertising. Arrives through another script, with content Meta controls. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.213 UTC | NO |
| 12 | P1 | https://s.pinimg.com/ct/core.js | Pinterest | Yes | Tag in GTM-N7QX4VB | 136 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.278 UTC | NO |
| 13 | P1 | https://s.pinimg.com/ct/lib/main.4f1e22b0.js | Pinterest | Yes | Loaded by core.js | 136 | Jose Carroll | Remove | Advertising. Arrives through another script. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.330 UTC | NO |
| 14 | P1 | https://edge.glassline.io/record/7714.js | Glassline | Yes | Tag in GTM-N7QX4VB | 141 | Diana Spencer | Remove | Session replay. Records what the customer does on the page and masks only password boxes (tag 141). No PCI attestation. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.411 UTC | NO |
| 15 | P1 | https://googleads.g.doubleclick.net/pagead/viewthroughconversion/10482277613/ | Google Ads | Yes | Tag in GTM-N7QX4VB (dynamic remarketing) | 127 | Jose Carroll | Remove | Advertising audience call that returns script. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.528 UTC | Yes |
| 16 | P1 | https://bat.bing.com/bat.js | Microsoft Advertising | Yes | Tag in GTM-N7QX4VB | 128 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.575 UTC | Yes |
| 17 | P1 | https://bat.bing.com/p/action/187045512.js | Microsoft Advertising | Yes | Loaded by bat.js | 128 | Jose Carroll | Remove | Advertising. Arrives through another script. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.598 UTC | Yes |
| 18 | P1 | https://static.reachwell-ads.com/onetag.js?a=55120 | Reachwell | Yes | Tag in GTM-N7QX4VB | 140 | Jose Carroll | Remove | Advertising. Security questionnaire sent October 2024 and never returned. Brings in two suppliers we have no agreement with. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.655 UTC | Yes |
| 19 | P1 | https://sync.adbridge-x.net/b.js | adbridge-x.net (operator not identified) | NO | Loaded by Reachwell onetag.js | 140 | None recorded. Enters through Jose Carroll's Reachwell tag | Remove | Not on the vendor register. No contract, no data terms, no owner. Arrives through Reachwell. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.659 UTC | Yes |
| 20 | P1 | https://cdn.audienceloop.net/t.js | audienceloop.net (operator not identified) | NO | Loaded by adbridge-x b.js, two steps from our tag | 140 | None recorded. Enters through Jose Carroll's Reachwell tag | Remove | Not on the vendor register. No contract, no data terms, no owner. Arrives through adbridge-x. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.685 UTC | Yes |
| 21 | P1 | https://js.clickwarden.com/cw.js?k=7c40aa | ClickWarden | Yes | Tag in GTM-N7QX4VB | 146 | Jose Carroll | Remove | Detects invalid ad clicks, which happen on landing pages. It does not screen card payments and is not a substitute for Kestrel. No data terms, no attestation, no security review. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.699 UTC | Yes |
| 22 | P1 | https://fp.devicegraph-cdn.net/v3/agent.js | devicegraph-cdn.net (operator not identified) | NO | Loaded by ClickWarden cw.js | 146 | None recorded. Enters through Jose Carroll's ClickWarden tag | Remove | Device fingerprinting by a supplier that is not on the vendor register. Arrives through ClickWarden. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | store\_checkout\_2026-07-07.har, 14:11:35.731 UTC | Yes |
| 23 | P1 | https://widget.tandemchat.com/loader.js?w=ovff | Tandem Chat | Yes | Tag in GTM-N7QX4VB, 15 seconds after load | 142 | Diana Spencer | Remove | Live chat. Not needed to take a payment, and customers type card numbers into it: 17 have been scrubbed from transcripts this year. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:48.792 UTC | NO |
| 24 | P1 | https://widget.tandemchat.com/app.7f3c19.js | Tandem Chat | Yes | Loaded by loader.js | 142 | Diana Spencer | Remove | Live chat. Arrives through another script. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:11:48.825 UTC | NO |
| 25 | P1 | https://maps.googleapis.com/maps/api/js (Places library) | Google Places | Yes | Loaded by app.js at /checkout/delivery; stays in memory because payment is the same browser document |   | Graciela Gutierrez | Remove | Address lookup for the delivery step. Stays on /checkout/delivery. Once payment is its own document it no longer carries over. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:12:02.188 UTC | NO |
| 26 | P1 | https://maps.googleapis.com/maps-api-v3/api/js/58/4/places\_impl.js | Google Places | Yes | Loaded by the Maps script at /checkout/delivery; carries over as above |   | Graciela Gutierrez | Remove | As above. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301) | 2026-08-18 | Captured | store\_checkout\_2026-07-07.har, 14:12:02.204 UTC | NO |
| 27 | P1 | https://js.paybrook.com/v3/fields.js | Paybrook | Yes | Loaded by app.js when the card fields are shown |   | Amanda Jenkins | Authorize | Draws Paybrook's card number, expiry and CVC frames and returns the token we charge. A card payment cannot be taken without it. | Exact host in the Content-Security-Policy. Weekly file comparison; any change confirmed in writing with Paybrook before it is accepted. Paybrook publishes no hash. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:12:16.251 UTC | Yes |
| 28 | P1 | https://cdn.kestrelrisk.com/k/ovff.js | Kestrel Risk | Yes | Loaded by app.js when the card fields are shown |   | Amanda Jenkins | Authorize | Screens the card for fraud. Required wherever Paybrook card fields are shown, or the chargeback guarantee, worth \$412,000 last year, is void. | Exact host in the Content-Security-Policy. Weekly comparison against Kestrel's signed change log. The file is rebuilt daily, so a fixed hash cannot work. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:12:16.291 UTC | Yes |
| 29 | P1 | https://h.kestrel-dn.com/tags.js | Kestrel Risk | Yes | Loaded by Kestrel ovff.js |   | Amanda Jenkins | Authorize | Device signal that Kestrel's main script loads and needs to complete its screening. | Exact host in the Content-Security-Policy. Weekly comparison against Kestrel's signed change log. The file is rebuilt daily, so a fixed hash cannot work. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | store\_checkout\_2026-07-07.har, 14:12:16.345 UTC | Yes |
| 30 | P1 | https://tag.traillink-network.com/mt/28814.js | TrailLink MasterTag | Yes | Tag in GTM-N7QX4VB, only when the tl\_click cookie is present | 138 | Daniel Alvarez | Remove | Affiliate tracking. Schedule B clause B.2 excludes card-entry pages. The network changes it without notice and holds no PCI attestation (B.9). |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Not captured. Loads only for a visitor with the tl\_click cookie | GTM-N7QX4VB\_v318.json, tag 138; TrailLink\_AF-28814\_Schedule\_B.pdf, B.1 | NO |
| 31 | P1 | https://cdn.couponsentry.io/shield.js | CouponSentry (Voucher Guard) | NO | Loaded by the TrailLink MasterTag as a Partner Module | 138 | None recorded. Enters through Daniel Alvarez's TrailLink tag | Remove | Not on the vendor register. Arrives through the MasterTag. We can have it switched off in writing (B.4). |   | TrailLink switches Voucher Guard off on written request, five Business Days from 31 July | 2026-08-07 | Not captured. Loads only for a visitor with the tl\_click cookie | GTM-N7QX4VB\_v318.json, tag 138; TrailLink\_AF-28814\_Schedule\_B.pdf, B.4 and Annex B-1 | NO |
| 32 | P1 | Inline code injected by GTM Custom HTML tags | OVFF, through GTM | n/a | Written into the page by tags 132, 133, 134, 136, 138, 140, 141, 142, 146 | 132, 133, 134, 136, 138, 140, 141, 142, 146 | Layla Estrada | Remove | Inline code can change with any container publish. Marketing use only. |   | R26.16, live Tue 18 Aug 2026 (WEB-3301, WEB-3303) | 2026-08-18 | Derived from the container; the files these tags load were captured | GTM-N7QX4VB\_v318.json | Not recorded by PageWatch |
| 33 | P2 | https://cdn.consently.io/banner.js | Consently | Yes | Hard-coded in the shared head of the www template |   | Betty Fontenot | Remove | Not needed to take a payment. Legal requires the banner only where analytics or advertising tags run, and none will run here. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.668 UTC | Page not monitored |
| 34 | P2 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | Google Tag Manager | Yes | Hard-coded in the shared head of the www template |   | Layla Estrada | Remove | The container can add any script to the page at any publish, so nothing on the page could be held to an approved list while it is there. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.688 UTC | Page not monitored |
| 35 | P2 | https://cdn.splitfoundry.com/projects/20991.js | Splitfoundry | Yes | Hard-coded in the shared head of the www template |   | Diana Spencer | Remove | Rewrites page content before it is shown, next to the card fields. No PCI attestation. Not needed to take a payment. The trust badge test ends when the script comes off. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.747 UTC | Page not monitored |
| 36 | P2 | https://static.ovfarmfuel.com/cms/jquery-3.7.1.min.js | OVFF-hosted copy of jQuery | n/a, our host | Script tag in the cms-page template |   | Graciela Gutierrez | Authorize | Library that our server-rendered page code and its forms run on. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.766 UTC | Page not monitored |
| 37 | P2 | https://static.ovfarmfuel.com/cms/site.4410.js | OVFF (first party) | n/a, our code | Script tag in the cms-page template |   | Graciela Gutierrez | Authorize | Shared first-party code for the header, menus and forms of the template this page is built from. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.805 UTC | Page not monitored |
| 38 | P2 | https://static.ovfarmfuel.com/cms/autoship-enroll.2207.js | OVFF (first party) | n/a, our code | Script tag on /autoship/enroll |   | Graciela Gutierrez | Authorize | Runs autoship enrollment. Loads the card fields and creates the subscription. | Subresource Integrity hash written by our build (WEB-3311), plus weekly comparison. The new build hash is approved with each release. | Authorized by adoption of policy Appendix A | 2026-07-30 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.854 UTC | Page not monitored |
| 39 | P2 | https://www.googletagmanager.com/gtag/js?id=G-4T9ZK1M7RL | Google Analytics 4 | Yes | Tag in GTM-N7QX4VB | 101 | Layla Estrada | Remove | Analytics. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.036 UTC | Page not monitored |
| 40 | P2 | https://www.googletagmanager.com/gtag/js?id=AW-10482277613 | Google Ads | Yes | Tag in GTM-N7QX4VB | 102 | Jose Carroll | Remove | Advertising. Not needed to take a payment. The conversions it carries move to pages with no card entry. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.106 UTC | Page not monitored |
| 41 | P2 | https://connect.facebook.net/en\_US/fbevents.js | Meta Pixel | Yes | Tag in GTM-N7QX4VB | 132 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.159 UTC | Page not monitored |
| 42 | P2 | https://connect.facebook.net/signals/config/604418827735190 | Meta Pixel | Yes | Loaded by fbevents.js | 132 | Jose Carroll | Remove | Advertising. Arrives through another script, with content Meta controls. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.214 UTC | Page not monitored |
| 43 | P2 | https://s.pinimg.com/ct/core.js | Pinterest | Yes | Tag in GTM-N7QX4VB | 136 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.267 UTC | Page not monitored |
| 44 | P2 | https://s.pinimg.com/ct/lib/main.4f1e22b0.js | Pinterest | Yes | Loaded by core.js | 136 | Jose Carroll | Remove | Advertising. Arrives through another script. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.271 UTC | Page not monitored |
| 45 | P2 | https://edge.glassline.io/record/7714.js | Glassline | Yes | Tag in GTM-N7QX4VB | 141 | Diana Spencer | Remove | Session replay. Records what the customer does on the page and masks only password boxes (tag 141). No PCI attestation. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.361 UTC | Page not monitored |
| 46 | P2 | https://cdn.ringroute.com/swap.js?c=ovff | RingRoute | Yes | Tag in GTM-N7QX4VB | 145 | Jose Carroll | Remove | Call tracking. Rewrites phone numbers in the page. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.426 UTC | Page not monitored |
| 47 | P2 | https://googleads.g.doubleclick.net/pagead/viewthroughconversion/10482277613/ | Google Ads | Yes | Tag in GTM-N7QX4VB (dynamic remarketing) | 127 | Jose Carroll | Remove | Advertising audience call that returns script. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.471 UTC | Page not monitored |
| 48 | P2 | https://bat.bing.com/bat.js | Microsoft Advertising | Yes | Tag in GTM-N7QX4VB | 128 | Jose Carroll | Remove | Advertising. Not needed to take a payment. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.485 UTC | Page not monitored |
| 49 | P2 | https://bat.bing.com/p/action/187045512.js | Microsoft Advertising | Yes | Loaded by bat.js | 128 | Jose Carroll | Remove | Advertising. Arrives through another script. |   | R26.16, live Tue 18 Aug 2026 (WEB-3304, WEB-3303) | 2026-08-18 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.527 UTC | Page not monitored |
| 50 | P2 | https://static.reachwell-ads.com/onetag.js?a=55120 | Reachwell | Yes | Tag in GTM-N7QX4VB | 140 | Jose Carroll | Remove | Advertising. Security questionnaire sent October 2024 and never returned. Brings in two suppliers we have no agreement with. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.622 UTC | Page not monitored |
| 51 | P2 | https://sync.adbridge-x.net/b.js | adbridge-x.net (operator not identified) | NO | Loaded by Reachwell onetag.js | 140 | None recorded. Enters through Jose Carroll's Reachwell tag | Remove | Not on the vendor register. No contract, no data terms, no owner. Arrives through Reachwell. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.666 UTC | Page not monitored |
| 52 | P2 | https://cdn.audienceloop.net/t.js | audienceloop.net (operator not identified) | NO | Loaded by adbridge-x b.js, two steps from our tag | 140 | None recorded. Enters through Jose Carroll's Reachwell tag | Remove | Not on the vendor register. No contract, no data terms, no owner. Arrives through adbridge-x. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.682 UTC | Page not monitored |
| 53 | P2 | https://cdn.heattile.io/ht.js | HeatTile | Yes, as Terminated | Tag in GTM-N7QX4VB | 144 | Layla Estrada | Remove | The vendor wound up in Q1 2025 and the contract ended 30 November 2024, yet the file still loads. We do not know who serves it now. |   | GTM publish A (tag deleted) | 2026-07-24 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.735 UTC | Page not monitored |
| 54 | P2 | https://js.clickwarden.com/cw.js?k=7c40aa | ClickWarden | Yes | Tag in GTM-N7QX4VB | 146 | Jose Carroll | Remove | Detects invalid ad clicks, which happen on landing pages. It does not screen card payments and is not a substitute for Kestrel. No data terms, no attestation, no security review. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.783 UTC | Page not monitored |
| 55 | P2 | https://fp.devicegraph-cdn.net/v3/agent.js | devicegraph-cdn.net (operator not identified) | NO | Loaded by ClickWarden cw.js | 146 | None recorded. Enters through Jose Carroll's ClickWarden tag | Remove | Device fingerprinting by a supplier that is not on the vendor register. Arrives through ClickWarden. |   | GTM publish B (tag paused) | 2026-08-03 | Captured | autoship\_and\_billpay\_2026-07-07.har, 15:02:51.819 UTC | Page not monitored |

… (83 more rows in the original file)

**Sheet: 3 GTM tags**

| Every tag in GTM-N7QX4VB, version 318 (exported 8 July 2026) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 55 tags: 21 kept as they are, 26 changed, 2 kept then paused on 1 September, 2 paused on 3 August (one of them later deleted), 4 deleted. |   |   |   |   |   |   |   |   |   |   |   |   |
| The container itself comes off every payment page: P4 on 24 July, P1 to P3 on 18 August. P5 stops being a payment page on 11 August. "Reaches today" counts events and images as well as scripts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: GTM-N7QX4VB\_v318.json. Exceptions were checked against the captures (store\_checkout\_2026-07-07.har, autoship\_and\_billpay\_2026-07-07.har). |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag ID | Tag name | Type | Today | Fires on | Exceptions attached | Do the exceptions keep it off payment pages? | Payment pages it reaches today | Decision | Exact change | Where it runs afterwards | GTM publish | Owner |
| 101 | Google tag - GA4 | Google tag | Live | Initialization - All Pages (built in) | None | No exception attached | P1, P2, P3, P4, P5 | Keep | No change to the tag. It stops reaching payment pages because the container is no longer on them. | All pages that have the container | None | Layla Estrada |
| 102 | Google tag - Ads | Google tag | Live | Initialization - All Pages (built in) | None | No exception attached | P1, P2, P3, P4, P5 | Change | Add "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 103 | Conversion Linker | Conversion Linker | Live | All Pages (built in) | None | No exception attached | P1, P2, P3, P4, P5 (sets cookies, loads no script) | Keep | No change. | All pages that have the container | None | Jose Carroll |
| 104 | GA4 - view\_item | GA4 event | Live | CE - view\_item | None | No exception attached | None | Keep | No change. | Product pages | None | Layla Estrada |
| 105 | GA4 - add\_to\_cart | GA4 event | Live | CE - add\_to\_cart | None | No exception attached | None | Keep | No change. | Product pages | None | Layla Estrada |
| 106 | GA4 - begin\_checkout | GA4 event | Live | CE - begin\_checkout | None | No exception attached | P1 (fires at /checkout/contact, same browser document) | Keep | No change. | /checkout/contact | None | Layla Estrada |
| 107 | GA4 - add\_shipping\_info | GA4 event | Live | CE - add\_shipping\_info | None | No exception attached | P1 (fires at /checkout/delivery, same browser document) | Keep | No change. | /checkout/delivery | None | Layla Estrada |
| 108 | GA4 - add\_payment\_info | GA4 event | Live | CE - add\_payment\_info | None | No exception attached | P1 | Delete | Delete after R26.16 is live. Its event fires on the payment page, where the container no longer loads. | Nowhere. The GA4 checkout funnel goes from add\_shipping\_info to purchase | D, Tue 18 Aug | Layla Estrada |
| 109 | GA4 - purchase | GA4 event | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted" so a reload or bookmark does not count twice. | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Layla Estrada |
| 110 | GA4 - autoship\_enroll | GA4 event | Live | CE - autoship\_success | None | No exception attached | P2 | Change | Add "EX - Already counted". Trigger unchanged: the event moves with WEB-3304. | /autoship/welcome | D, Tue 18 Aug | Layla Estrada |
| 111 | GA4 - prebuy\_deposit | GA4 event | Live | CE - paybrook.deposit.success (offers) | None | No exception attached | P5 | Change | Change trigger to "PV - Prebuy deposit thanks". | https://offers.ovfarmfuel.com/prebuy-2026/thanks | C, Tue 11 Aug | Layla Estrada |
| 112 | GA4 - generate\_lead | GA4 event | Live | PV - Fuel quote thanks | None | No exception attached | None | Keep | No change. | /fuel/quote/thanks | None | Layla Estrada |
| 113 | GA4 - fuel\_quote\_start | GA4 event | Live | CE - fuel\_quote\_start | None | No exception attached | None | Keep | No change. | Fuel quote form | None | Layla Estrada |
| 114 | GA4 - billpay\_complete | GA4 event | Live | PV - Bill pay thanks | None | No exception attached | None | Keep | No change. Fires on the return page, which is not a payment page. | /billpay/thanks | None | Layla Estrada |
| 115 | GA4 - site\_search | GA4 event | Live | CE - site\_search | None | No exception attached | None | Keep | No change. | Site search | None | Layla Estrada |
| 116 | GA4 - guide\_scroll\_75 | GA4 event | Live | Scroll 75 - Guides | None | No exception attached | None | Keep | No change. | /guides/ | None | Layla Estrada |
| 117 | GA4 - store\_select | GA4 event | Live | CE - store\_select | None | No exception attached | None | Keep | No change. | Store picker | None | Layla Estrada |
| 118 | GA4 - chat\_started | GA4 event | Live | CE - chat\_started | None | No exception attached | Any payment page where a chat starts | Keep | No change. | Pages that have chat | None | Layla Estrada |
| 119 | GA4 - pdf\_download | GA4 event | Live | Click - PDF downloads | None | No exception attached | Any payment page with a PDF link | Keep | No change. | Pages that have the container | None | Layla Estrada |
| 120 | GA4 - newsletter\_signup | GA4 event | Live | CE - newsletter\_signup | None | No exception attached | None seen | Keep | No change. | Pages with email sign-up | None | Layla Estrada |
| 121 | Ads - Purchase - Store | Google Ads conversion | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | 3 Aug: set Order ID to {{DL - ecommerce.transaction\_id}} and point "UPD - Checkout customer" at user\_data.sha256\_email\_address instead of {{URL - email}}. 18 Aug: add "EX - Already counted". | /checkout/confirmation, as its own document (WEB-3302) | B, Mon 3 Aug; D, Tue 18 Aug | Jose Carroll |
| 122 | Ads - Autoship enrollment | Google Ads conversion | Live | CE - autoship\_success | None | No exception attached | P2 | Change | Add "EX - Already counted". Trigger, label and order ID unchanged: the event moves with WEB-3304. | /autoship/welcome | D, Tue 18 Aug | Jose Carroll |
| 123 | Ads - Add payment info | Google Ads conversion | Live | CE - add\_payment\_info | None | No exception attached | P1 | Change | Change trigger from "CE - add\_payment\_info" to "CE - add\_shipping\_info". Keep label Yk0jCJ-Wg50aEO2\_4oYn. Rename tag and conversion action "Delivery step complete". Set counting to One. | /checkout/delivery | B, Mon 3 Aug | Jose Carroll |
| 124 | Ads - Prebuy deposit | Google Ads conversion | Live | CE - paybrook.deposit.success (offers) | None | No exception attached | P5 | Change | Change trigger to "PV - Prebuy deposit thanks". Set Order ID to {{URL - ref}}. Label and value (250) unchanged. | https://offers.ovfarmfuel.com/prebuy-2026/thanks | C, Tue 11 Aug | Jose Carroll |
| 125 | Ads - Fuel quote request | Google Ads conversion | Live | PV - Fuel quote thanks | None | No exception attached | None | Keep | No change. | /fuel/quote/thanks | None | Jose Carroll |
| 126 | Ads - Website call click | Google Ads conversion | Live | Click - tel: links | None | No exception attached | Any payment page with a tel: link | Change | Add "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 127 | Ads - Dynamic remarketing | Google Ads remarketing | Live | DOM Ready - All | EX - Payment pages | No. The exception only acts on the Page View event and this tag fires on DOM Ready. | P1, P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 128 | UET - Base | Microsoft UET | Live | Window Loaded - All | EX - Payment pages | No. The exception only acts on Page View and this tag fires on Window Loaded. | P1, P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 129 | UET - Purchase | Microsoft UET | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted". | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Jose Carroll |
| 130 | UET - Autoship | Microsoft UET | Live | CE - autoship\_success | None | No exception attached | P2 | Change | Add "EX - Already counted". Trigger unchanged: the event moves with WEB-3304. | /autoship/welcome | D, Tue 18 Aug | Jose Carroll |
| 131 | UET - Fuel quote | Microsoft UET | Live | PV - Fuel quote thanks | None | No exception attached | None | Keep | No change. | /fuel/quote/thanks | None | Jose Carroll |
| 132 | Meta - Base | Custom HTML | Live | All Pages (built in) | EX - Payment pages; EX - My Account | Partly. Works on a direct load of the page. Does nothing at checkout, where the script loads at /checkout/contact and stays. | P1 (fires at /checkout/contact, same browser document), P2, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 133 | Meta - PageView on route change | Custom HTML | Live | History Change - All | EX - Payment route, all events | Yes, for the event. The Meta script is already in the document by then. | P1 (fires at /checkout/delivery, same browser document), P2 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Route change from /checkout/contact to /checkout/delivery | A, Fri 24 July | Jose Carroll |
| 134 | Meta - InitiateCheckout | Custom HTML | Live | CE - begin\_checkout | None | No exception attached | P1 (fires at /checkout/contact, same browser document) | Keep | No change. | /checkout/contact | None | Jose Carroll |
| 135 | Meta - Purchase | Custom HTML | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted". | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Jose Carroll |
| 136 | Pinterest - Base | Custom HTML | Live | All Pages (built in) | EX - Payment pages; EX - Payment route, all events | Partly. Same as tag 132. Not excluded from /account/ at all. | P1, P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 137 | Pinterest - Checkout | Custom HTML | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted". | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Jose Carroll |
| 138 | TrailLink - MasterTag | Custom HTML | Live | DOM Ready - TrailLink click cookie present | EX - Payment pages | No. The exception only acts on Page View and this tag fires on DOM Ready. | P1, P2, P3, P5, only with the tl\_click cookie. Cannot reach P4: the cookie is on our domain | Change | Replace current exceptions with "EX - Sensitive pages, all events". Keep the tl\_click condition. TrailLink switches Voucher Guard off on its side. | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Daniel Alvarez |
| 139 | TrailLink - Conversion pixel | Image pixel | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted" on 18 Aug, inside the notice given to TrailLink. URL and values unchanged. One test Sale with TrailLink that day. | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Daniel Alvarez |
| 140 | Reachwell - OneTag | Custom HTML | Live | Window Loaded - All | EX - Payment pages; EX - My Account | No. Both exceptions only act on Page View and this tag fires on Window Loaded. | P1, P2, P3, P4, P5 | Pause, then delete | Add the sensitive-pages exception 24 July. Pause 3 Aug. Delete when the contract ends on 14 Sept 2026; do not renew unless the questionnaire is returned and adbridge-x.net and audienceloop.net are on the vendor register. | Nowhere | A, Fri 24 July; B, Mon 3 Aug | Jose Carroll |
| 141 | Glassline - Session replay | Custom HTML | Live | All Pages (built in); History Change - All | EX - Payment route, all events; EX - Autoship card step; EX - My Account | Partly. Stops a new start on the payment route, but replay starts at /checkout/contact and keeps recording. "EX - Autoship card step" never matches: it looks for step=2 in Page Path, which excludes the query string. | P1 (fires at /checkout/contact, same browser document), P2, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". Change the mask list from input\[type=password\] to input,select,textarea. | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Diana Spencer |
| 142 | Tandem Chat - Loader | Custom HTML | Live | Timer - 15s | EX - Payment pages; EX - My Account | No. Both exceptions only act on Page View and this tag fires on a timer. | P1, P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay. Chat stays on /cart, /checkout/contact and /checkout/delivery | A, Fri 24 July | Diana Spencer |
| 143 | Listwell - Email capture | Custom HTML | Live | Timer - 30s, not cart or checkout | EX - Autoship card step | No. "EX - Autoship card step" never matches (see tag 141). | P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay, /cart and /checkout | A, Fri 24 July | Layla Estrada |
| 144 | HeatTile - Heatmaps | Custom HTML | Live | Window Loaded - Fuel, Account, Autoship | None | No exception attached | P2, P3 | Delete | Delete. The vendor is gone and the file still loads. | Nowhere | A, Fri 24 July | Layla Estrada |
| 145 | RingRoute - Number swap | Custom HTML | Live | PV - Not checkout | EX - Autoship card step | No. "EX - Autoship card step" never matches (see tag 141). | P2, P3, P4, P5 | Change | Replace current exceptions with "EX - Sensitive pages, all events". | Pages that have the container, except /credit/apply and /billpay and /checkout | A, Fri 24 July | Jose Carroll |
| 146 | ClickWarden - Invalid click protection | Custom HTML | Live | Window Loaded - All | EX - Payment pages | No. The exception only acts on Page View and this tag fires on Window Loaded. | P1, P2, P3, P4, P5 | Pause | Add the sensitive-pages exception 24 July. Pause 3 Aug. May return on landing pages once data terms are signed, the security review is done and devicegraph-cdn.net is on the vendor register. | Nowhere until then | A, Fri 24 July; B, Mon 3 Aug | Jose Carroll |
| 147 | TrueCrop Reviews - Widget | Custom HTML | Live | DOM Ready - Product detail | None | No exception attached | None | Keep | No change. | Product pages | None | Diana Spencer |
| 148 | CTV - Farm Network Audio pixel | Image pixel | Live | All Pages (built in) | EX - Payment pages | Partly. Works on a direct load. Fires at /checkout/contact in the same document. | P1, P2, P3, P4, P5 (image, no script) | Change | Replace current exceptions with "EX - Sensitive pages, all events". Pause on 30 Sept 2026 when IO-26-0410 ends. | Pages that have the container, except /credit/apply and /billpay | A, Fri 24 July | Jose Carroll |
| 149 | Schema - Product JSON-LD | Custom HTML | Live | PV - Product detail | None | No exception attached | None | Keep | No change. | Product pages | None | Layla Estrada |
| 150 | Fuel - Degree-day banner | Custom HTML | Live | PV - Fuel section | None | No exception attached | None | Keep, then pause | Pause on 1 Sept. The text says "enroll by August 31". | /fuel pages until 31 Aug | E, Tue 1 Sept | Layla Estrada |
| 151 | Prebuy - Countdown | Custom HTML | Live | DOM Ready - Prebuy landing page | None | No exception attached | P5 (inline script) | Keep, then pause | Pause on 1 Sept when the season has closed. Until then it runs on the offers page, which stops being a payment page on 11 Aug. | https://offers.ovfarmfuel.com/prebuy-2026 until 31 Aug | E, Tue 1 Sept | Layla Estrada |
| 152 | Autoship - Landing hero swap | Custom HTML | Live | PV - Autoship landing | None | No exception attached | None | Keep | No change. Fires only on /autoship. | /autoship | None | Layla Estrada |
| 153 | UA - Pageview (retired) | Custom HTML | Paused | All Pages (built in) | None | No exception attached | None (paused) | Delete | Delete. Paused since July 2023. A paused tag can be switched back on by anyone who can publish. | Nowhere | A, Fri 24 July | Layla Estrada |
| 154 | UA - Purchase (retired) | Custom HTML | Paused | CE - purchase | None | No exception attached | None (paused) | Delete | Delete. Paused, same reason as tag 153. | Nowhere | A, Fri 24 July | Layla Estrada |
| 155 | Splitfoundry - Goal: order placed | Custom HTML | Live | CE - purchase | None | No exception attached | P1 (fires at /checkout/confirmation, same browser document) | Change | Add "EX - Already counted". | /checkout/confirmation, as its own document (WEB-3302) | D, Tue 18 Aug | Diana Spencer |

**Sheet: 4 GTM changes**

| GTM and Google Ads changes, by publish |   |   |   |   |   |
|---|---|---|---|---|---|
| Publishes are outside the release train (G. Gutierrez, 9 July 2026). Each is published by the Search Marketing Strategist or Layla Estrada, after approval by someone other than the requester. |   |   |   |   |   |
| Publish | Date | Object | Name or ID | Setting | Why |
| A | 2026-07-24 | New trigger | EX - Sensitive pages, all events | Type Custom Event. Event name matches RegEx .\*  Condition: Page Path matches RegEx ^/(checkout/payment\|account/wallet\|billpay\|credit/apply)(/\|\$) | Acts on every event, like trigger 62, which the capture shows working. Trigger 61 acts on Page View only. |
| A | 2026-07-24 | Exception | Tags 102, 126, 127, 128, 132, 133, 136, 138, 140, 141, 142, 143, 145, 146, 148 | Remove exceptions 61, 62, 63 and 64. Add "EX - Sensitive pages, all events". | Interim cover for P3 and a direct load of P1; permanent cover for /billpay and /credit/apply. It does not clean P1 for customers arriving through checkout. Only R26.16 does that. |
| A | 2026-07-24 | Tag 141 | Glassline - Session replay | Change \_gl.push(\['mask','input\[type=password\]'\]) to \_gl.push(\['mask','input,select,textarea'\]) | Replay masks only password boxes today, on pages that take names, addresses and phone numbers. |
| A | 2026-07-24 | Delete | Tags 144, 153, 154; trigger 28 | Delete | Dead vendor; retired Universal Analytics. |
| B | 2026-08-03 | Tag 123 | Ads - Add payment info | Trigger: remove 20 "CE - add\_payment\_info", add 19 "CE - add\_shipping\_info". Rename "Ads - Delivery step complete". In Google Ads rename the action to "Delivery step complete" and set Count to One. Same label. | Keeps the bidding history. add\_shipping\_info is the last event before payment. |
| B | 2026-08-03 | Google Ads | NB - Barn &amp; Livestock Equipment | Target CPA from \$65.00 to \$60.00 | add\_shipping\_info ran 8.6% higher than add\_payment\_info in Q2 (107,688 against 99,132). \$65.00 / 1.086 = \$59.84. Shopping - Tanks &amp; Gates has no target to change. |
| B | 2026-08-03 | New variable | DL - user\_data.sha256\_email\_address | Data Layer Variable, version 2 | Already in the purchase push since R26.09. |
| B | 2026-08-03 | Variable 315 | UPD - Checkout customer | Take the email from user\_data.sha256\_email\_address (already hashed), not from {{URL - email}}. Delete variable 313 "URL - email". | Must be live before WEB-3306 removes the email from the address, or enhanced conversions stop silently. |
| B | 2026-08-03 | Tag 121 | Ads - Purchase - Store | Order ID = {{DL - ecommerce.transaction\_id}} | The tag sends no order ID today. The new confirmation page can be reloaded or bookmarked. |
| B | 2026-08-03 | Pause | Tags 140 and 146 | Pause | See sheet 3. |
| C | 2026-08-11 | New variable | URL - ref | URL variable, Query, key ref | The bill pay return carries ?ref=BP-…; confirm the deposit return does the same in the test. |
| C | 2026-08-11 | New trigger | PV - Prebuy deposit thanks | Page View. Page Hostname equals offers.ovfarmfuel.com AND Page Path equals /prebuy-2026/thanks | Replaces the success message from Paybrook's frame. |
| C | 2026-08-11 | Tags 111 and 124 | GA4 - prebuy\_deposit; Ads - Prebuy deposit | Trigger: remove 23, add "PV - Prebuy deposit thanks". Tag 124 Order ID = {{URL - ref}}. Then delete trigger 23 and variable 305. | Card entry has left the offers page. |
| D | 2026-08-18 | New variable, trigger and tag | JS - Already counted; EX - Already counted; Util - Mark counted | Variable: true when the transaction or subscription ID equals the one stored in this browser (localStorage key ovff\_counted). Trigger: Custom Event matching ^(purchase\|autoship\_success)\$ where the variable is true. Tag: stores the ID two seconds after the event. | Stops a reload or bookmark counting an order twice in tags that have no order ID of their own. |
| D | 2026-08-18 | Exception | Tags 109, 110, 121, 122, 129, 130, 135, 137, 139, 155 | Add "EX - Already counted" | Publish right after R26.16 is live. Place one test order, one test autoship and the TrailLink test Sale. |
| D | 2026-08-18 | Delete | Tag 108; triggers 20, 61, 62, 63, 64 | Delete | Nothing uses them once the container is off payment pages. |
| E | 2026-09-01 | Pause | Tags 150 and 151 | Pause. On 14 Sept delete tag 140. On 30 Sept pause tag 148 when IO-26-0410 ends. | Season closed; contract ends. |

**Sheet: 4b GTM access**

| Container access for GTM-N7QX4VB, changed by Fri 24 July 2026 |   |   |   |
|---|---|---|---|
| Publish rights go from eight accounts to three. Layla Estrada makes the changes. Everyone who keeps access must have 2-Step Verification on. |   |   |   |
| Source: web\_vendor\_register\_and\_GTM\_access.xlsx, GTM users and Vendors sheets. |   |   |   |
| User | Today | From 24 July | Reason |
| Layla Estrada | Publish | Publish | Container owner. |
| Search Marketing Strategist | Publish | Publish | Maintains the container. |
| Graciela Gutierrez | Publish | Publish | For emergency removal under clause 4.10 only. |
| Jose Carroll | Publish | Edit | Requests and builds tags. Cannot publish his own. |
| Diana Spencer | Approve | Read | No build role. |
| Daniel Alvarez | Publish | Read | Last published March 2024. 2-Step Verification is off and must be on to keep access. |
| Northgate Media, users 1, 2 and 3 | Publish, Publish, Edit | Remove | Contract ended 31 December 2025. |
| Splitfoundry support | Publish | Remove | Vendor. Last used July 2023. 2-Step Verification unknown. |
| Listwell onboarding | Edit | Remove | Vendor. Never published. |
| PageWatch service account | Read | Read | Monitoring. |
| Matthew Gray | Read | Read | Approver. Does not publish. |

**Sheet: 5 CSP hosts**

| Hosts to allow on each payment page, by CSP directive |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For Graciela Gutierrez, WEB-3305. These are complete lists for the pages as they will be from 18 August 2026. No Google, Microsoft, Meta, Consently, Splitfoundry or Faultline host is allowed. |   |   |   |   |   |   |
| Send the header as Content-Security-Policy (enforced), not Report-Only, from 18 August: no www release is available to switch it on later. Run Report-Only in staging first. |   |   |   |   |   |   |
| Do not add wildcards, 'unsafe-inline' or 'unsafe-eval' to script-src. If a template has inline script of its own, give it a nonce or a hash. |   |   |   |   |   |   |
| Page | Template | Directive | Source to allow | Needed for | Evidence | How we know |
| P1 | Payment template created by WEB-3301 | default-src | 'none' | Anything not listed below is refused | Policy clause 4.1 | Rule |
| P1 | Payment template created by WEB-3301 | script-src | https://static.ovfarmfuel.com | runtime, vendor and app bundles | store\_checkout\_2026-07-07.har, 14:11:34.936 | Captured |
| P1 | Payment template created by WEB-3301 | script-src | https://js.paybrook.com | fields.js, draws the card fields | store\_checkout\_2026-07-07.har, 14:12:16.251 | Captured |
| P1 | Payment template created by WEB-3301 | script-src | https://cdn.kestrelrisk.com | k/ovff.js, fraud screening | store\_checkout\_2026-07-07.har, 14:12:16.291 | Captured |
| P1 | Payment template created by WEB-3301 | script-src | https://h.kestrel-dn.com | tags.js, loaded by Kestrel | store\_checkout\_2026-07-07.har, 14:12:16.345 | Captured |
| P1 | Payment template created by WEB-3301 | connect-src | 'self' | /api/checkout/v2/ calls, including place-order | store\_checkout\_2026-07-07.har, 14:12:28.973 | Captured |
| P1 | Payment template created by WEB-3301 | connect-src | https://api.paybrook.com | Turns the card into a token | store\_checkout\_2026-07-07.har, 14:12:28.881 | Captured |
| P1 | Payment template created by WEB-3301 | connect-src | https://collect.kestrelrisk.com | Sends the screening signal | store\_checkout\_2026-07-07.har, 14:12:16.557 | Captured |
| P1 | Payment template created by WEB-3301 | frame-src | https://fields.paybrook.com | Card number, expiry and CVC frames | store\_checkout\_2026-07-07.har, 14:12:16.361 | Captured |
| P1 | Payment template created by WEB-3301 | frame-src | https://3ds.paybrook.com | 3-D Secure check, and the challenge frame | store\_checkout\_2026-07-07.har, 14:12:28.935; paybrook\_account\_config\_2026-07-08.json, three\_ds | Captured |
| P1 | Payment template created by WEB-3301 | img-src | 'self' | Site icon | Standard for any page | Allowance |
| P1 | Payment template created by WEB-3301 | img-src | https://h.kestrel-dn.com | fp/clear.png, part of the screening signal | store\_checkout\_2026-07-07.har, 14:12:16.536 | Captured |
| P1 | Payment template created by WEB-3301 | style-src | https://static.ovfarmfuel.com | Our style sheets | store\_checkout\_2026-07-07.har, 14:11:34.712 | Captured |
| P1 | Payment template created by WEB-3301 | font-src | https://static.ovfarmfuel.com | Our web font | Font host seen on other pages of the same capture; none requested in checkout | Derived |
| P1 | Payment template created by WEB-3301 | form-action | 'self' | Our forms post only to www.ovfarmfuel.com | Policy clause 4.1 | Rule |
| P1 | Payment template created by WEB-3301 | base-uri, object-src, frame-ancestors | 'none' for each | Closes common injection routes; nobody else may frame the page | Policy clause 4.1 | Rule |
| P2 | Card-step template created by WEB-3304 | default-src | 'none' | Anything not listed below is refused | Policy clause 4.1 | Rule |
| P2 | Card-step template created by WEB-3304 | script-src | https://static.ovfarmfuel.com | jquery, site and autoship-enroll | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.766 | Captured |
| P2 | Card-step template created by WEB-3304 | script-src | https://js.paybrook.com | fields.js, draws the card fields | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.477 | Captured |
| P2 | Card-step template created by WEB-3304 | script-src | https://cdn.kestrelrisk.com | k/ovff.js, fraud screening | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.499 | Captured |
| P2 | Card-step template created by WEB-3304 | script-src | https://h.kestrel-dn.com | tags.js, loaded by Kestrel | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.504 | Captured |
| P2 | Card-step template created by WEB-3304 | connect-src | 'self' | /api/autoship/subscriptions | autoship\_and\_billpay\_2026-07-07.har, 15:03:26.833 | Captured |
| P2 | Card-step template created by WEB-3304 | connect-src | https://api.paybrook.com | Turns the card into a token | autoship\_and\_billpay\_2026-07-07.har, 15:03:26.772 | Captured |
| P2 | Card-step template created by WEB-3304 | connect-src | https://collect.kestrelrisk.com | Sends the screening signal | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.632 | Captured |
| P2 | Card-step template created by WEB-3304 | frame-src | https://fields.paybrook.com | Card number, expiry and CVC frames | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.525 | Captured |
| P2 | Card-step template created by WEB-3304 | frame-src | https://3ds.paybrook.com | 3-D Secure check, and the challenge frame | autoship\_and\_billpay\_2026-07-07.har, 15:03:26.823; paybrook\_account\_config\_2026-07-08.json, three\_ds | Captured |
| P2 | Card-step template created by WEB-3304 | img-src | 'self' | Site icon | Standard for any page | Allowance |
| P2 | Card-step template created by WEB-3304 | img-src | https://h.kestrel-dn.com | fp/clear.png, part of the screening signal | autoship\_and\_billpay\_2026-07-07.har, 15:03:11.608 | Captured |
| P2 | Card-step template created by WEB-3304 | img-src | https://img.ovfarmfuel.com | Product and page images | autoship\_and\_billpay\_2026-07-07.har, 15:02:50, /autoship images | Captured |
| P2 | Card-step template created by WEB-3304 | style-src | https://static.ovfarmfuel.com | Our style sheets | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.579 | Captured |
| P2 | Card-step template created by WEB-3304 | font-src | https://static.ovfarmfuel.com | Our web font | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.658 | Captured |
| P2 | Card-step template created by WEB-3304 | form-action | 'self' | Our forms post only to www.ovfarmfuel.com | Policy clause 4.1 | Rule |
| P2 | Card-step template created by WEB-3304 | base-uri, object-src, frame-ancestors | 'none' for each | Closes common injection routes; nobody else may frame the page | Policy clause 4.1 | Rule |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | default-src | 'none' | Anything not listed below is refused | Policy clause 4.1 | Rule |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | script-src | https://static.ovfarmfuel.com | jquery and site | web\_platform\_routes\_and\_backlog.xlsx, Templates sheet | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | script-src | https://js.paybrook.com | fields.js, draws the card fields | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | script-src | https://cdn.kestrelrisk.com | k/ovff.js, fraud screening | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | script-src | https://h.kestrel-dn.com | tags.js, loaded by Kestrel | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | connect-src | 'self' | Our own account calls | Not captured | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | connect-src | https://api.paybrook.com | Turns the card into a token | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | connect-src | https://collect.kestrelrisk.com | Sends the screening signal | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | frame-src | https://fields.paybrook.com | Card number, expiry and CVC frames | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | frame-src | https://3ds.paybrook.com | 3-D Secure check, and the challenge frame | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet); paybrook\_account\_config\_2026-07-08.json, three\_ds | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | img-src | 'self' | Site icon | Standard for any page | Allowance |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | img-src | https://h.kestrel-dn.com | fp/clear.png, part of the screening signal | Same Paybrook and Kestrel code as P1 and P2 (web\_platform\_routes\_and\_backlog.xlsx, Templates sheet) | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | img-src | https://img.ovfarmfuel.com | Product and page images | Same templates family as P2 | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | style-src | https://static.ovfarmfuel.com | Our style sheets | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.579 | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | font-src | https://static.ovfarmfuel.com | Our web font | autoship\_and\_billpay\_2026-07-07.har, 15:02:50.658 | Derived |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | form-action | 'self' | Our forms post only to www.ovfarmfuel.com | Policy clause 4.1 | Rule |
| P3 | account template (shared by all /account pages, /autoship/manage and /returns/start) | base-uri, object-src, frame-ancestors | 'none' for each | Closes common injection routes; nobody else may frame the page | Policy clause 4.1 | Rule |
| P4 | Paybrook hosted page | We set no header | https://secure.paybrook.com | The only host we expect once the container is cleared. Monitor against this. | autoship\_and\_billpay\_2026-07-07.har, 15:03:57.025 to .100 | Captured |
| P5 | PageForge page | No header possible | none | PageForge does not let us set response headers on this plan. This is why card entry leaves the page on 11 August. | web\_vendor\_register\_and\_GTM\_access.xlsx, PageForge row | Vendor register |
| P6 | Paybrook hosted page | We set no header | https://secure.paybrook.com | Expected to match P4. Confirm at go-live on 11 August. | paybrook\_account\_config\_2026-07-08.json, hosted\_pages ovff-deposit | Derived |
| Header to set |   |   |   |   |   |   |
| P1 | default-src 'none'; script-src https://static.ovfarmfuel.com https://js.paybrook.com https://cdn.kestrelrisk.com https://h.kestrel-dn.com; connect-src 'self' https://api.paybrook.com https://collect.kestrelrisk.com; frame-src https://fields.paybrook.com https://3ds.paybrook.com; img-src 'self' … |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: 6 Conversions**

| Conversion actions our campaigns bid on |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spend is Q2 2026 (1 April to 30 June), in US dollars. "Bidding on it" counts campaigns whose bid strategy uses conversions: Target CPA, Maximize conversions and Maximize conversion value. Campaigns on manual CPC, clicks, CPM or impression share report the action but do not bid on it, and are shown … |   |   |   |   |   |   |   |   |   |   |   |   |
| Formulas read sheet 11. Conversion totals are for the whole account action, so they include non-bidding campaigns. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sources: paid\_search\_Q2\_2026.xlsx (all sheets); GTM-N7QX4VB\_v318.json; store\_checkout\_2026-07-07.har; autoship\_and\_billpay\_2026-07-07.har. |   |   |   |   |   |   |   |   |   |   |   |   |
| Platform | Conversion action | Label or rule | GTM tag | Where it fires now | Where it will fire | What moves it | Date | Campaigns bidding on it | Q2 spend bidding on it | Q2 spend reporting it, not bidding | Q2 conversions | What to expect |
| Google Ads | Purchase - Store | AW-10482277613/dQw7CK3h9ZgaEO2\_4oYn | 121 | /checkout/confirmation, on the purchase event. Same browser document as payment. | /checkout/confirmation, on the purchase event. Page is its own document. | R26.16 (WEB-3302) | 2026-08-18 | PMax - Feed &amp; Pet; PMax - Farm &amp; Fence; Shopping - Poultry; NB - Livestock Feed; NB - Equine; NB - Lawn &amp; Garden; NB - Pet Food; NB - Workwear; NB - Stoves &amp; Pellets; DSA - Catalog | 842504 | 128454 | 33280 | No change in where or when it counts. Needs the order ID, the hashed-email change and the repeat guard in sheet 4. If tags fail on the day, exclude the affected hours with a data exclusion. |
| Google Ads | Add payment info (renamed Delivery step complete) | AW-10482277613/Yk0jCJ-Wg50aEO2\_4oYn | 123 | /checkout/payment, when the card fields are ready. | /checkout/delivery, on add\_shipping\_info. | GTM publish B | 2026-08-03 | NB - Barn &amp; Livestock Equipment; Shopping - Tanks &amp; Gates | 55007.6 | 0 | 875 | Fires one step earlier. Expect about 8.6% more conversions for the same shoppers. Target CPA on Barn &amp; Livestock moves to \$60.00. Two weeks of learning before R26.16. |
| Google Ads | Autoship enrollment | AW-10482277613/m1TzCPbr\_psaEO2\_4oYn | 122 | /autoship/enroll?step=2, on the card page when the subscription is created. | /autoship/welcome, after enrollment. | R26.16 (WEB-3304) | 2026-08-18 | NB - Autoship Feed; NB - Autoship Pet; PMax - Autoship | 160967 | 0 | 3284 | Same event, label, value and order ID. Must not fire for people who open /autoship/welcome from the welcome email. |
| Google Ads | Prebuy deposit | AW-10482277613/r8VbCNe0yJ8aEO2\_4oYn | 124 | offers.ovfarmfuel.com/prebuy-2026, when Paybrook's frame reports success. | offers.ovfarmfuel.com/prebuy-2026/thanks, after payment on P6. | GTM publish C | 2026-08-11 | Fuel - Propane Prebuy 2026; Fuel - Oil Prebuy 2026 | 54402.1 | 0 | 919 | Same label and \$250 value. Landing page addresses do not change. Counted since 1 June 2026. Season closes 31 August. |
| Google Ads | Fuel quote request | AW-10482277613/hB2fCIyD85saEO2\_4oYn | 125 | /fuel/quote/thanks | /fuel/quote/thanks | No change |   | Fuel - Propane Delivery; Fuel - Heating Oil Delivery; Fuel - HVAC Service | 144173 | 17226.9 | 2810 | Unaffected. |
| Microsoft Advertising | Purchase | UET 187045512, action = purchase | 129 | /checkout/confirmation, on the purchase event. | /checkout/confirmation. Page is its own document. | R26.16 (WEB-3302) | 2026-08-18 | Shopping - All; NB - Feed | 57592.5 | 8204.77 | 3036 | UET carries no order ID, so the repeat guard is what stops double counting. |
| Microsoft Advertising | Autoship | UET 187045512, action = autoship | 130 | /autoship/enroll?step=2 | /autoship/welcome | R26.16 (WEB-3304) | 2026-08-18 | NB - Autoship | 9866.31 | 0 | 188 | As for Google. |
| Microsoft Advertising | Fuel quote | UET 187045512, action = fuel\_quote | 131 | /fuel/quote/thanks | /fuel/quote/thanks | No change |   | Fuel - Delivery | 14205.6 | 0 | 221 | Unaffected. |
|   |   |   |   |   |   |   |   | Total, both platforms | 1,338,717.59 | 153886 |   |   |
|   |   |   |   |   |   |   |   | Of which the firing page changes (Add payment info, autoship, prebuy) | 280243 |   |   |   |
|   |   |   |   |   |   |   |   | Share of bidding spend whose firing page changes | 0.2093 |   |   |   |
| Not bid on, so not affected by a change in bidding signal: Calls from ads (Fuel - No Heat, call only, manual CPC, \$9,415.80; no tag involved). Website call click, purchase (GA4 import) and begin\_checkout (GA4 import) are secondary actions used for reporting. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Backlog R26.16**

| Backlog items for R26.16 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scope locks Tue 4 August 2026. Live Tue 18 August 2026. Last www release before the freeze of 1 September 2026 to 4 January 2027. |   |   |   |   |   |   |   |   |
| 30 points are held for SEC-4417. Source: web\_platform\_routes\_and\_backlog.xlsx, Backlog and Releases sheets. |   |   |   |   |   |   |   |   |
| Item | Summary | Decision | Points | Earliest release | Depends on | Asked for by | Reason | What it must do to be accepted |
| WEB-3301 | Load /checkout/payment as its own document | In | 5 | R26.16 |   | Web Eng | Separates payment from the page that loads the marketing tags. Everything else in checkout depends on it. | Opening payment is a full page load with its own template name. No script from /checkout/contact or /checkout/delivery is present. An address typed directly and an address reached through checkout load the same scripts. |
| WEB-3302 | Load /checkout/confirmation as its own document; page rebuilds the purchase push from the order service | In | 8 | R26.16 | WEB-3301 | Web Eng | Without it, purchase conversions stop: once payment has no container, a confirmation step inside the same document has none either. \$900,096.24 of Q2 spend bids on purchase. | Purchase push has the same keys as today, including user\_data.sha256\_email\_address. The tl\_click cookie is readable. Container loads. TrailLink test Sale on the day. |
| WEB-3303 | Per-template switch for the shared head (Consently, GTM, Splitfoundry) | In | 3 | R26.16 | WEB-3301 for checkout | Web Eng | Takes Consently, GTM and Splitfoundry off payment templates. The only fix for the wallet. The wallet shares its template with eight other routes, so we also lose analytics on those (275,047 views in June across all nine). | Switch off for the payment, autoship card-step and account templates. On for all others, including confirmation and /autoship/welcome. |
| WEB-3304 | Autoship: card step becomes its own document and template; success goes to /autoship/welcome and autoship\_success is pushed there | In | 5 | R26.16 |   | Web Eng | Gives the autoship card step its own document and moves \$170,832.90 of Q2 bidding to a page with no card fields. | Card step keeps the address /autoship/enroll?step=2 if possible; if not, tell Security Governance the new address by 14 August. autoship\_success is pushed once, only on arrival from a completed enrollment, never from the welcome email. |
| WEB-3305 | Content-Security-Policy response header per template, with violation reports to SIEM | In | 3 | R26.16 |   | InfoSec | Makes the browser refuse anything not on the list. Also the integrity control for Paybrook and Kestrel files, which cannot carry a hash. | Header from sheet 5, enforced, on the three templates. Violations reach the SIEM. Forced 3-D Secure challenge passes. |
| WEB-3306 | Drop email from the confirmation URL | In | 2 | R26.16 |   | Support | Customers' email addresses go to Google, Meta, Microsoft, Pinterest and Glassline in the confirmation address today. That breaks the privacy notice. | No email in any page address. GTM publish B is live first. |
| WEB-3310 | Remove stand-alone Faultline script from checkout-app | In | 1 | R26.16 |   | Web Eng | Removes one third-party script that duplicates code we already host. | browser.faultline-cdn.com no longer requested. Errors still arrive. |
| WEB-3311 | Build step writes integrity attributes for static.ovfarmfuel.com bundles | In | 2 | R26.16 |   | Web Eng | Gives our own bundles the integrity method the QSA will test under ER-19. | Every static.ovfarmfuel.com script on P1, P2 and P3 carries an integrity attribute. Hashes sent to Security Governance on release day. |

… (the rest is in the original file)
