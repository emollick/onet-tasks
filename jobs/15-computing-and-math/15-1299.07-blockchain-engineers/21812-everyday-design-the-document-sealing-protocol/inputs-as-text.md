# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RecordRegisterV2.sol

[Open the file](inputs/RecordRegisterV2.sol) · SOL file, 2 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.20;

/// Turnagain Shareholder Services - record register, v2
/// S. Griffin, 2026-12-09. Interface is frozen for outside review (Jan 8).
/// The contract does not interpret recordId, slotA or slotB. Their meaning
/// is set by the sealing protocol.
contract RecordRegisterV2 {
    struct Entry {
        uint32 version;     // 0 = never recorded
        uint64 recordedAt;  // block time
        bool closed;
        bytes32 slotA;
        bytes32 slotB;
    }

    address public immutable relayer;
    mapping(bytes32 => Entry) private latest;

    event Recorded(
        bytes32 indexed recordId,
        uint32 version,
        bytes32 slotA,
        bytes32 slotB,
        uint64 recordedAt
    );
    event Closed(bytes32 indexed recordId, uint32 lastVersion, uint64 closedAt);

    error NotRelayer();
    error WrongVersion(uint32 expected);
    error RecordClosed();
    error UnknownRecord();

    modifier onlyRelayer() {
        if (msg.sender != relayer) revert NotRelayer();
        _;
    }

    constructor(address relayer_) {
        relayer = relayer_;
    }

    /// First call for a recordId must use version 1. After that, last + 1.
    function record(
        bytes32 recordId,
        uint32 version,
        bytes32 slotA,
        bytes32 slotB
    ) external onlyRelayer {
        Entry storage e = latest[recordId];
        if (e.closed) revert RecordClosed();
        if (version != e.version + 1) revert WrongVersion(e.version + 1);
        e.version = version;
        e.recordedAt = uint64(block.timestamp);
        e.slotA = slotA;
        e.slotB = slotB;
        emit Recorded(recordId, version, slotA, slotB, e.recordedAt);
    }

    /// Final. A closed record takes no further versions.
    function close(bytes32 recordId) external onlyRelayer {
        Entry storage e = latest[recordId];
        if (e.version == 0) revert UnknownRecord();
        if (e.closed) revert RecordClosed();
        e.closed = true;
        emit Closed(recordId, e.version, uint64(block.timestamp));
    }

    /// Returns the latest entry. Older versions are in the event log.
    function current(bytes32 recordId) external view returns (Entry memory) {
        return latest[recordId];
    }
}
```

## pilot\_register.xlsx

[Open the file](inputs/pilot_register.xlsx) · Excel workbook, 11 KB

**Sheet: Cards**

| Pilot cards (test set) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Card | Holder | Organization | Role | Status | Issued | Encryption key, slot 9D (SHA-256 of SPKI) | Signing key, slot 9C (SHA-256 of SPKI) | Notes |
| TSS-0200 | Barbara Graham | Turnagain Shareholder Services | Card register sign-off | Active | 2026-11-12 | 7a73120424d55be66f51b508357c31ead98373ebd3cbfea2f58f8755812b5ddc | 487901b4315e98273d0e0f97d1470a1d1761fa41b07473e1591be39c81f27b1b | Signs off the card register. Not a recipient. |
| TSS-0201 | Recovery card | Turnagain Shareholder Services | Recovery | Active | 2026-11-12 | 900ea7022afccd370b0abb93484a17d648595cf8fefd5d1bb37d0840dcb1b362 | none | Safe deposit box. Two officers to take it out. Goes on every document. |
| TSS-0205 | Teresa Dixon | Turnagain Shareholder Services | Records desk - estates | Active | 2026-11-16 | 555e9e1ed781be1c012df7f04f50557189ec190a5d43c64e1b707e117bc35a3a | d9331215e500fbfbdf41998b4b98684527784de9e29cff71a280bb9d68268d46 |   |
| TSS-0206 | James Singh | Turnagain Shareholder Services | Records desk - custodian accounts | Active | 2026-11-16 | fff10b6b767e144ba6cb322b9d1908cfbda4f19f258efe1fcad86b34002aafbd | 5d9c153f7a5e8b665496b58bc5622852bbe054293ba740f87f893a1209ce1b58 |   |
| TSS-0207 | Sanjay Griffin | Turnagain Shareholder Services | IT / ledger | Active | 2026-11-16 | 9eb26d12762d899b4fdc3c3c6049fee8d2ff12dcb8077ac513633e2fe8af6aa2 | 210ce140a53649906684d48351ed61d0f6a586711babd1153871c8d8fa6fe1e8 | For his own logins. IT does not open shareholder documents. |
| TSS-0231 | Opal Aguilar | Ptarmigan Bay Village Corporation | Shareholder relations | Active | 2026-11-30 | 56a1e557f565e920fc11afbf655937da44094ba37c77eaf0559a74835940eadd | 24afe282851ee8d513a8105ec1b99444bd13b437fe4e5f5c5040c8b1c405f2ac | Reported lost in walkthrough step 5 |
| TSS-0232 | Russell Moreno | Sand Island Native Corporation | Shareholder relations | Active | 2026-12-01 | 823b7af040c21cdeca448c4ffbc2744b93761ec73e32c8580adfe100bd2a8fde | 644798d178cd69e02585421af898a84e60cb375441ed56aedea867b18ea733ef |   |
| TSS-0234 | Terrence Friedman | Friedman Law Office | Estate counsel | Active | 2026-12-03 | 001a9764e681a74b09e3c3640ce64c51fcf11d1616833905678a0f9a8c24acb4 | 380f865a6a9fcd8b09face6b49c42e77cd6475a3236fdc12cdf0f08e4c33bd70 |   |
| TSS-0235 | Hector Hansen | Hansen Probate &amp; Trust | Estate counsel | Active | 2026-12-03 | a73954a0b48ac62014e6f82ef666808e055e9da840dc18885030cbb59e9d2254 | 1a11ab4294a1e50f2e89316a0007c75e99f745be45f926aecc163f2925b0db76 | Off matter E-26-014 in walkthrough step 3 |
| TSS-0238 | Opal Aguilar | Ptarmigan Bay Village Corporation | Shareholder relations | Spare | 2026-12-07 | 5218f038d2a248590915a96eed6a5d8537c812b0189b450488083606a98b2c49 | 87bb78a51b19e942b030b7feb48557488fd0d3e2b1500ac6355f8921b1036ca2 | Replacement card. Goes live in walkthrough step 5 |

**Sheet: Documents**

| Pilot documents |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Doc no. | Matter | Corporation | Type | Title | Shareholder no. | Filed | Filed by | Sample file | Notes |
| TSS-26-0141 | E-26-014 | Ptarmigan Bay | TD | Testamentary disposition of stock | 10472 | 2026-10-06 | Teresa Dixon | TSS-26-0141\_stock\_will.pdf |   |
| TSS-26-0142 | E-26-014 | Ptarmigan Bay | DC | Certificate of death | 10472 | 2026-10-13 | Opal Aguilar | TSS-26-0142\_death\_certificate.pdf | Outside counsel do not get this one |
| TSS-26-0143 | E-26-014 | Ptarmigan Bay | AH | Affidavit of heirship | 10472 | 2026-10-20 | Teresa Dixon | TSS-26-0143\_affidavit\_of\_heirship.pdf |   |
| TSS-26-0150 | C-26-031 | Sand Island | BC | Certificate of birth | 20618 | 2026-11-02 | Russell Moreno | TSS-26-0150\_birth\_certificate.pdf |   |
| TSS-26-0151 | C-26-031 | Sand Island | CD | Custodian designation | 20618 | 2026-11-02 | James Singh | TSS-26-0151\_custodian\_designation.pdf | Corrected form came in 2026-12-01, see step 4 |
| TSS-26-0158 | E-26-022 | Sand Island | BC | Certificate of birth | 20533 | 2026-11-17 | Teresa Dixon | TSS-26-0158\_birth\_certificate.pdf | Same scan as TSS-26-0150, filed again for the parent's estate |
| TSS-19-0067 | C-19-006 | Sand Island | CR | Custodian account release | 20377 | 2019-12-09 | James Singh | TSS-19-0067\_custodian\_release.pdf | Keep-until date 2026-12-09 |

**Sheet: Access at start**

| Who may open what at step 1. Blank means no. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Doc no. | Teresa Dixon | James Singh | Opal Aguilar | Russell Moreno | Terrence Friedman | Hector Hansen | Recovery card |
| TSS-26-0141 | Yes |   | Yes |   |   | Yes | Yes |
| TSS-26-0142 | Yes |   | Yes |   |   |   | Yes |
| TSS-26-0143 | Yes |   | Yes |   |   | Yes | Yes |
| TSS-26-0150 |   | Yes |   | Yes |   |   | Yes |
| TSS-26-0151 |   | Yes |   | Yes |   |   | Yes |
| TSS-26-0158 | Yes |   |   | Yes | Yes |   | Yes |
| TSS-19-0067 |   | Yes |   | Yes |   |   | Yes |

**Sheet: Walkthrough**

| Pilot walkthrough. Run in order. |   |   |   |
|---|---|---|---|
| Step | What happens | Documents | Done by |
| 1 | Seal and share all seven documents as listed on the Documents and Access at start tabs. | All seven | Whoever is listed under Filed by |
| 2 | Terrence Friedman takes over as counsel on E-26-014 and is given the two documents counsel may see. | TSS-26-0141, TSS-26-0143 | Teresa Dixon |
| 3 | Hector Hansen comes off E-26-014. | TSS-26-0141, TSS-26-0143 | Teresa Dixon |
| 4 | Corrected custodian designation replaces the first one. Same people may open it. | TSS-26-0151 | James Singh |
| 5 | Opal Aguilar reports card TSS-0231 lost. TSS-0238 goes live in its place. She keeps access to everything she had. | Every document she can open | Teresa Dixon |
| 6 | Keep-until date has passed. Document is destroyed. | TSS-19-0067 | James Singh |

## sample\_documents.zip

[Open the file](inputs/sample_documents.zip) · ZIP archive, 14 KB

```
TSS-26-0141_stock_will.pdf  (2,981 bytes)
TSS-26-0142_death_certificate.pdf  (2,775 bytes)
TSS-26-0143_affidavit_of_heirship.pdf  (2,888 bytes)
TSS-26-0150_birth_certificate.pdf  (2,578 bytes)
TSS-26-0151_custodian_designation.pdf  (2,866 bytes)
TSS-26-0151_custodian_designation_corrected.pdf  (2,932 bytes)
TSS-26-0158_birth_certificate.pdf  (2,578 bytes)
TSS-19-0067_custodian_release.pdf  (2,738 bytes)
```

## sharing\_rules\_rev2.docx

[Open the file](inputs/sharing_rules_rev2.docx) · Word document, 39 KB

Estate and custodian pilot. Rev 2, December 4, 2026. Prepared by Teresa Dixon, shareholder records. Approved by Danielle Schmidt, president.

#### 1. What this covers

We keep the shareholder records for nine village corporations. Estate and custodian files hold the most private papers we have: stock wills, death and birth certificates, heirship affidavits and custodian forms. Today we send them by encrypted email or by courier, and the ledger holds a plain entry for each one.

Under the pilot, each document is sealed once, stored with our file host, and opened only by the people cleared for it. The ledger shows that a document was recorded and has not changed. The pilot runs with Ptarmigan Bay Village Corporation and Sand Island Native Corporation. The other seven follow after annual meeting season if it goes well.

#### 2. Who is involved

| Party                                                                          | What they do                                                                           | May open documents?              |
|--------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------|
| Records desk (Teresa Dixon, James Singh)                                       | Seal, share, replace and destroy documents                                             | Only the ones they are listed on |
| Corporation shareholder relations staff                                        | File documents and read their own corporation's files                                  | Only the ones they are listed on |
| Outside estate counsel                                                         | Read the documents on their matters                                                    | Only the ones they are listed on |
| Our IT                                                                         | Runs the ledger nodes, the stores and the desk software                                | No                               |
| File host                                                                      | Stores the sealed files                                                                | No                               |
| Ledger node operators: Turnagain, Ptarmigan Bay, Sand Island, Caribou Crossing | Each keeps a full copy of the ledger                                                   | Not by running a node            |
| Recovery card                                                                  | Last resort if cards are lost. Kept in the safe deposit box, two officers to remove it | Every document                   |

#### 3. The rules

**3.1 Only listed people.** A document opens only for the people listed on it and for the recovery card. This holds even if someone gets a full copy of the file host, our key store and the ledger.

**3.2 A quiet ledger.** A node operator who reads every ledger entry must not be able to work out whose record it is, which corporation, what kind of document, or who can open it. They must also not be able to tell that the same paper was filed twice. Assume they know our shareholder numbers (five digits) and the document types in section 4, and that they may hold a copy of some papers themselves.

**3.3 Right paper, right version.** Anyone opening a document must be able to tell that it is the one recorded, that it has not been altered or swapped with another, and that it is the current version. If any of those fails, it does not open.

**3.4 Who filed it.** Anyone opening a document can see who filed it and can prove it to someone else on the same document. If the desk later seals it again for a housekeeping reason, the original filer still shows.

**3.5 Adding a person.** The records desk can add someone to a document without sealing the file again and without asking the other holders to do anything.

**3.6 Taking a person off.** Once someone is taken off, they cannot open the document from our stores, even if they kept every key they were given. They also cannot open any later version. We accept that they may have saved a copy while they were cleared.

**3.7 Lost cards.** A lost card is treated like a person taken off. The holder gets a new card and keeps the same documents. Documents they filed before the card was reported lost still count as filed by them.

**3.8 Destroying.** When the keep-until date passes, the document must become unreadable for good. The ledger entry stays, since it cannot be erased, but it must not help anyone recover the document or confirm a guess at what it said. The file host's old backups cannot be purged, so this has to work even though a sealed copy survives there.

**3.9 Long life.** Files may be kept for 30 years or more. We need to be able to move to newer methods later without losing the old records.

#### 4. Document types

| Code | Document                          | Keep until                        |
|------|-----------------------------------|-----------------------------------|
| TD   | Testamentary disposition of stock | 30 years after the estate closes  |
| DC   | Certificate of death              | 30 years after the estate closes  |
| AH   | Affidavit of heirship             | 30 years after the estate closes  |
| LA   | Letters of administration         | 30 years after the estate closes  |
| CO   | Court order                       | 30 years after the order          |
| GT   | Gift of stock request             | 30 years after the transfer       |
| BC   | Certificate of birth              | With the matter it was filed for  |
| AD   | Adoption decree                   | 30 years after filing             |
| CD   | Custodian designation             | 7 years after the minor is of age |
| CR   | Custodian account release         | 7 years after filing              |
| NC   | Name change                       | 30 years after filing             |
| ID   | Identification copy               | 1 year after filing               |

#### 5. Everyday numbers

We expect about 35 documents a day in the busy months of February through May, and 5 to 10 a day otherwise. Most are scans under 10 MB. The largest estate packet we have is 180 MB. A typical document has three to six people on it. The most we have seen is 14.

Each person has a smart card and a PIN. Opening a document should take no more than one PIN entry and one or two touches of the card.

## system\_notes.md

[Open the file](inputs/system_notes.md) · text, 3 KB

# System notes for the sealing protocol

Sanjay Griffin, Dec 9, 2026

## Ledger

- Permissioned Besu, QBFT, 5 nodes: 2 ours, 1 each at Ptarmigan Bay, Sand Island and Caribou Crossing.
- Every node operator can read every transaction and event, forever.
- All writes go through one relayer account of ours, so the sender address says nothing about who filed.
- v1 was plain. One real-shaped v1 event (test data):

```
Registered(
  docHash:       sha256 of the PDF
  shareholderNo: "10472"
  docType:       "TD"
  fileName:      "TSS-26-0141_stock_will.pdf"
)
```

- v2 is in `RecordRegisterV2.sol`. It gives you `recordId`, `version`, `slotA` and `slotB`. Tell me exactly what bytes go in `recordId` and the two slots. The interface is frozen, so please fit the design to it.
- v1 entries stay on the old contract. Moving them is a separate job.

## Where things live

| Store | What it is | Limits | Deletes |
|---|---|---|---|
| File host | S3-type bucket, outside vendor | 5 GB per object. Their staff can see object names, sizes and times | We can delete the live copy. Their backups go back 400 days or more and we can't purge them |
| Key shelf | Postgres table in our office | 8 KB per row, as many rows per document as you like | Delete a row and it is gone from our nightly backups after 30 days |
| Case system | Our matter database, desk and IT only | Takes a 32-byte record ID next to the doc no. | Not affected |

- Clients at the corporations and law offices reach all three stores and a ledger node through our API. The API hands a signed-in user the record ID, sealed file and key rows for documents they are listed on.
- IT can see who is listed on a document. That is fine. IT must not be able to open one, or swap something without the reader noticing.

## Cards

- YubiKey 5, PIV. Two P-256 keys per card: slot 9D for ECDH, slot 9C for ECDSA. The recovery card has 9D only.
- The card does raw ECDH (you get the 32-byte x-coordinate back) and signs a digest we give it. Everything else happens in the client. Private keys never leave the card.
- No other curves and no RSA. All cards are already issued.
- Card register: public keys, holder, status, issue date and lost date, if any. Barbara checks each key fingerprint with the holder in person or by phone, then signs off the register. Her card is there if you want the register file signed. Clients load it at start-up.

## Desk client

- Python 3.11 or later with the `cryptography` package. Nothing else for crypto. Standard constructions only please, nothing home-made.
- For the reference code just fake the ledger, the stores and the cards in memory. Follow the version and close rules in the contract. I'll wire in the real ones.

## Test vectors

- One JSON file. My client tests will read it and have to land on the same bytes, so I need every input, including the values that would normally be random. Mark those clearly.
- Cover all six walkthrough steps in `pilot_register.xlsx`, using the keys in `test_cards.json` and the PDFs in `sample_documents.zip`. Don't paste the PDFs in, a SHA-256 and the file name will do. For sealed files a SHA-256 and the length are enough.
- If signatures come out different each run, store one and say so. I'll verify it instead of matching it.
- Include the ones that must be refused, not just the ones that work.

## test\_cards.json

[Open the file](inputs/test_cards.json) · JSON data, 12 KB

```
{
  "note": "TEST KEYS ONLY. Stand-ins for the cards listed on the Cards tab of pilot_register.xlsx. Live cards never export a private key.",
  "made": "2026-12-08",
  "cards": [
    {
      "card": "TSS-0200",
      "holder": "Barbara Graham",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "0497eeb3c8e939f835f5c2fbc8ebd23a674749835c14e6678d972bb5e6865cb0d744933c63e5d94ee09cdeacce68793c6a51cdbec985d1c173fdcc5200fe2b4783",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgk3OGlYrugnY+PHY0\nxogg/XtRwR/UYkBEEr7P/LcXQfqhRANCAASX7rPI6Tn4NfXC+8jr0jpnR0mDXBTm\nZ42XK7Xmhlyw10STPGPl2U7gnN6szmh5PGpRzb7JhdHBc/3MUgD+K0eD\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "7a73120424d55be66f51b508357c31ead98373ebd3cbfea2f58f8755812b5ddc"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "042f0ba50d8a3f1a32da2d6d8b52757af26a9a8d9b521741d2ef36b8c2379cbf08b182ffc0357c101832fe2ef5ae9c4395917b4f5d27edf9bbb9076f39181c6202",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgjRloLDgYsDEQ5OEq\n0rSEZxVGP704tpyfVPQ+BcYe3vKhRANCAAQvC6UNij8aMtotbYtSdXryapqNm1IX\nQdLvNrjCN5y/CLGC/8A1fBAYMv4u9a6cQ5WRe09dJ+35u7kHbzkYHGIC\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "487901b4315e98273d0e0f97d1470a1d1761fa41b07473e1591be39c81f27b1b"
      }
    },
    {
      "card": "TSS-0201",
      "holder": "Recovery card",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04a5990caabdb2fb73c3c37eb043a0db2a16b5c0ceb84748f8e50b9aaa6d203295c6752e9b0031368b385686ef7de93c840f4f688b465c57a92705d307b5e7c3f6",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgG5d/3dDPn/4qKxOw\n1PBkFjGnZhGi+t7Yo/vPebr2sQGhRANCAASlmQyqvbL7c8PDfrBDoNsqFrXAzrhH\nSPjlC5qqbSAylcZ1LpsAMTaLOFaG733pPIQPT2iLRlxXqScF0we158P2\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "900ea7022afccd370b0abb93484a17d648595cf8fefd5d1bb37d0840dcb1b362"
      }
    },
    {
      "card": "TSS-0205",
      "holder": "Teresa Dixon",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04cabc5a2908b7e1a1e3a3abbcfb6e67a279c1bbde1f2b960028007f7918456ba69da8d6b81aedb58253aeed8e7204d80ab0575ec75ddf2c193b14e2c1097811a5",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgF2F9tZAqSJp0kOKy\nszTIQ4u0MO9rPLZcMc20ETHD5HihRANCAATKvFopCLfhoeOjq7z7bmeiecG73h8r\nlgAoAH95GEVrpp2o1rga7bWCU67tjnIE2AqwV17HXd8sGTsU4sEJeBGl\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "555e9e1ed781be1c012df7f04f50557189ec190a5d43c64e1b707e117bc35a3a"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04cc57be20c94e8e0786dfc120193badcacc1b628f0a2d7ea8d06440bba70fac685be1bd7d46ef0d525e2ef15b1b6f31d59609d140b0f2c281533eac30a76723d9",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgrQZCbmShVzDSxqUT\nVtVYMdAIMlWn3pVx2Hv/hJp4PTWhRANCAATMV74gyU6OB4bfwSAZO63KzBtijwot\nfqjQZEC7pw+saFvhvX1G7w1SXi7xWxtvMdWWCdFAsPLCgVM+rDCnZyPZ\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "d9331215e500fbfbdf41998b4b98684527784de9e29cff71a280bb9d68268d46"
      }
    },
    {
      "card": "TSS-0206",
      "holder": "James Singh",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "047e1f03fa9489870b6b2412c49b0fb62cb2a818964a8d3188baf711c5a9e5368b8af7e4b229fdb616317e23309a668a7e4f7949645d5beff563557bcb4e6526a2",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg4ZNZ9m1zN++1r/wx\n9r4QNFrBk/s0NZ1f0TYcsENrSeShRANCAAR+HwP6lImHC2skEsSbD7YssqgYlkqN\nMYi69xHFqeU2i4r35LIp/bYWMX4jMJpmin5PeUlkXVvv9WNVe8tOZSai\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "fff10b6b767e144ba6cb322b9d1908cfbda4f19f258efe1fcad86b34002aafbd"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04a2490c0c9034a1ef573703c3b4f9f320e6a590845f18ccee0a9a8b591667698bce07e72885ca8405461bc49f2d97781c05e7d29a9bb18fee77338ffa849a8031",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg+UX4JxMzHneb782y\nzU3ye4t2RxwaXZQ4sTLlqV6AOCuhRANCAASiSQwMkDSh71c3A8O0+fMg5qWQhF8Y\nzO4KmotZFmdpi84H5yiFyoQFRhvEny2XeBwF59Kam7GP7nczj/qEmoAx\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "5d9c153f7a5e8b665496b58bc5622852bbe054293ba740f87f893a1209ce1b58"
      }
    },
    {
      "card": "TSS-0207",
      "holder": "Sanjay Griffin",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04a1f70368f1305f6d02d8cc5d1d941b7506cf9bc752bd3e0800d28739d25e21f75e05f5c96c9770ce88d37a3f98d60d7d88727098c0a1861ce24d8d574e9d569f",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgMjrUC3nCWkR6t1ug\nYh8ejffzoe//pFWLC1mmW5/Iu1qhRANCAASh9wNo8TBfbQLYzF0dlBt1Bs+bx1K9\nPggA0oc50l4h914F9clsl3DOiNN6P5jWDX2IcnCYwKGGHOJNjVdOnVaf\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "9eb26d12762d899b4fdc3c3c6049fee8d2ff12dcb8077ac513633e2fe8af6aa2"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04195a16b651d6958dcb8c86ecd1f46903e8c0fce893dd477e57a38b3fad2f46e298448f64d67a320a68233cb324b563d7b2a4a99958c9e0c096a5ed503789554a",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgGnlGaxWh8qj9rpmy\n+mb9Rsp4MN2ksAnNvbxmLeDGmFahRANCAAQZWha2UdaVjcuMhuzR9GkD6MD86JPd\nR35Xo4s/rS9G4phEj2TWejIKaCM8syS1Y9eypKmZWMngwJal7VA3iVVK\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "210ce140a53649906684d48351ed61d0f6a586711babd1153871c8d8fa6fe1e8"
      }
    },
    {
      "card": "TSS-0231",
      "holder": "Opal Aguilar",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04b5389ed559d3b71f79d863fad32abd8ee356de62d847370dd4e46487d61df03b738705c92bbed5338ba0de85457003794c2db54d54cd50179f35b2312daa4edc",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgy74+Q1i37dYehr4n\nP+BAHvKGhPVTT4T28jVk7GM6SOihRANCAAS1OJ7VWdO3H3nYY/rTKr2O41beYthH\nNw3U5GSH1h3wO3OHBckrvtUzi6DehUVwA3lMLbVNVM1QF581sjEtqk7c\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "56a1e557f565e920fc11afbf655937da44094ba37c77eaf0559a74835940eadd"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "047bc1a93ae8c4194ce3f37552e7e012dfe69e43683d36b4bd0949d2e9079c75cb1f570c619c74782f97a1a9b92cb080e1d47c891556bafb24dc729d149dff4f12",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgfZq705+2f/00qz6f\nJUkjCXXpYJb5Xyxtozxb2Q7cO7uhRANCAAR7wak66MQZTOPzdVLn4BLf5p5DaD02\ntL0JSdLpB5x1yx9XDGGcdHgvl6GpuSywgOHUfIkVVrr7JNxynRSd/08S\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "24afe282851ee8d513a8105ec1b99444bd13b437fe4e5f5c5040c8b1c405f2ac"
      }
    },
    {
      "card": "TSS-0232",
      "holder": "Russell Moreno",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "046dda59f7ffaf3b84341281d76333558d3033012a08a877e015a60beff70223bb4203b966b00004ad101a9c7049b27b59a1dde7bec37ac231d41a09161eb46fab",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgzr8uk6px8v1Hdbhu\n/oj7Q4pE4kjo99I4GFSZ3cZ6MNOhRANCAARt2ln3/687hDQSgddjM1WNMDMBKgio\nd+AVpgvv9wIju0IDuWawAAStEBqccEmye1mh3ee+w3rCMdQaCRYetG+r\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "823b7af040c21cdeca448c4ffbc2744b93761ec73e32c8580adfe100bd2a8fde"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04502d52bcfef3ec3b21d19a0c98e3b420b5b59e8a36ea31be78453d4bf15723718851d8ac2dca362ce282bc7423fcc952d60e3db5114196c724caebbb00a898e6",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgG/t40qZj4vHIZ0Dt\nnd7UOrIxz3OEnWyjCLtXtjbb7BuhRANCAARQLVK8/vPsOyHRmgyY47QgtbWeijbq\nMb54RT1L8VcjcYhR2KwtyjYs4oK8dCP8yVLWDj21EUGWxyTK67sAqJjm\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "644798d178cd69e02585421af898a84e60cb375441ed56aedea867b18ea733ef"
      }
    },
    {
      "card": "TSS-0234",
      "holder": "Terrence Friedman",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04ba77fb842ac95ca1a30bc9e820a1ac7f62fcd90385b2c561170007fda5e90fd5f998858325ef5077ffb172a00cb1f556b8f9cb3f1bb62ed79d2571562df39782",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgp+wDBWWtjAD4i7Kl\nJWj+VwtZUwdKY+fJkELHV7JU1zGhRANCAAS6d/uEKslcoaMLyeggoax/YvzZA4Wy\nxWEXAAf9pekP1fmYhYMl71B3/7FyoAyx9Va4+cs/G7Yu150lcVYt85eC\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "001a9764e681a74b09e3c3640ce64c51fcf11d1616833905678a0f9a8c24acb4"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04879b3fe2896eb49e536b2b79f1303f5418c7c732101b3b78da5baaf24c0b3fd9da49647490738d71e69a8aa242e2f6922a2aa39e335052c585c052cbb2ea8ca8",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg6MQLuvOn0m27UN8l\n3Dhwg5KOnjxTk/D4FxXY4778XDChRANCAASHmz/iiW60nlNrK3nxMD9UGMfHMhAb\nO3jaW6ryTAs/2dpJZHSQc41x5pqKokLi9pIqKqOeM1BSxYXAUsuy6oyo\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "380f865a6a9fcd8b09face6b49c42e77cd6475a3236fdc12cdf0f08e4c33bd70"
      }
    },
    {
      "card": "TSS-0235",
      "holder": "Hector Hansen",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04bae8ecb8f36490b2bc9c926dde80b1d7edee34acda1a9b65608b08cb06386a44fd45427a333e0106e5e9963ace22753f6415fa08780a075078339ccfdcdf6884",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgs+Wt8cnLrNS3Shwz\n8uFPX9HrAcK7Q2ooSy75NjTaQqahRANCAAS66Oy482SQsryckm3egLHX7e40rNoa\nm2VgiwjLBjhqRP1FQnozPgEG5emWOs4idT9kFfoIeAoHUHgznM/c32iE\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "a73954a0b48ac62014e6f82ef666808e055e9da840dc18885030cbb59e9d2254"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "041192372fce9852f33bf456a04859e9fb2d9187c6ee6786552bf30246833849e8a751f2ecc199424c00eefdb61d6d504c7a2a3bd1ab454983fac7ea8a99c16c11",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgjZBVlS/Z3ue7LOg7\nTwmosuYc2s4RjcoRZifBbknyMNmhRANCAAQRkjcvzphS8zv0VqBIWen7LZGHxu5n\nhlUr8wJGgzhJ6KdR8uzBmUJMAO79th1tUEx6KjvRq0VJg/rH6oqZwWwR\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "1a11ab4294a1e50f2e89316a0007c75e99f745be45f926aecc163f2925b0db76"
      }
    },
    {
      "card": "TSS-0238",
      "holder": "Opal Aguilar",
      "encryption": {
        "slot": "9d",
        "curve": "P-256",
        "public_key_hex": "04ab3ff977d2980d00c1eb9a16a0b097068cab2ffc23c1df2f8a3b0ee656c8209ce02e81c8c199a6f5f36e0a624d17cbdf6510582f97f99b6366371390cc316a77",
        "private_key_pem": "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgo6BblhXPB3ZOg5th\nhidUJtOfPdqxlCFU71DXqAfMfxehRANCAASrP/l30pgNAMHrmhagsJcGjKsv/CPB\n3y+KOw7mVsggnOAugcjBmab1824KYk0Xy99lEFgvl/mbY2Y3E5DMMWp3\n-----END PRIVATE KEY-----\n",
        "spki_sha256": "5218f038d2a248590915a96eed6a5d8537c812b0189b450488083606a98b2c49"
      },
      "signing": {
        "slot": "9c",
        "curve": "P-256",
        "public_key_hex": "04d73a72fcf6e271ffe2473a5245921472ea5c1e49ba79c0465eddee7e73086008253fb368b8ebb9a2c09880511c16ec4fdcbd6ad20c66c150f9a247c603b27f70",

… (the rest is in the original file)
```
