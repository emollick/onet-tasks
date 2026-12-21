# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CI-26-118\_survey\_codebook.docx

[Open the file](inputs/CI-26-118_survey_codebook.docx) · Word document, 39 KB

#### Dressing Survey 2026: Method and Codebook

CI-26-118. Andre Yoshida, Consumer Insights. Covers the file dressing_survey_2026_responses.csv (2,418 completed responses, one row each).

##### Who was surveyed

The survey is about wearers: adults in the United States who have difficulty getting dressed now, or had it at some time in the last 24 months. Each response describes one wearer. It was answered by the wearer or by someone who knows how the wearer is dressed. Fieldwork ran from 8 June to 17 July 2026, online and by telephone.

| **Source**     | **Code** | **How recruited**                                                                    |
|----------------|----------|--------------------------------------------------------------------------------------|
| Our customers  | CUST     | Accounts that bought easy-dressing basics since 2023                                 |
| Consumer panel | PANEL    | National household panel, screened for a wearer in the family                        |
| Facilities     | FAC      | Families and nurse's aides reached through 22 nursing and assisted living facilities |

##### Weights

wearer_wt projects each response to a number of wearers nationally. The weights add to about 11.2 million wearers. They correct for the larger numbers drawn from our own customers and from facilities. There is no separate weight for respondents.

##### Concept questions

Each respondent saw the drawing and description of every concept cut for the wearer's sex, with no price and no label. The question was: "If this were sold where you usually shop, how likely is it that it would be bought for the wearer?" 5 definitely, 4 probably, 3 might or might not, 2 probably not, 1 definitely not. Concepts cut for the other sex are blank. A few other blanks are refusals.

Where the difficulty has ended, respondents were asked to answer as they would have while it lasted.

##### Fields

| **Field**                                                                                                                                   | **Meaning**                                                                                                                                                                                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| resp_id                                                                                                                                     | Response number                                                                                                                                                                                                                                        |
| completed                                                                                                                                   | Date completed                                                                                                                                                                                                                                         |
| source                                                                                                                                      | CUST, PANEL, FAC                                                                                                                                                                                                                                       |
| role                                                                                                                                        | Who answered. 1 the wearer. 2 a family member or friend. 3 a paid nurse's aide, answering for the resident he or she dresses most often                                                                                                                |
| relation                                                                                                                                    | Respondent to wearer. 0 self, 1 husband, wife or partner, 2 daughter or daughter-in-law, 3 son or son-in-law, 4 other relative or friend, 5 paid aide                                                                                                  |
| resp_age, resp_sex                                                                                                                          | Age and sex of the respondent                                                                                                                                                                                                                          |
| resp_hh_income                                                                                                                              | Yearly income of the respondent's household. 1 under \$25,000; 2 \$25,000-39,999; 3 \$40,000-59,999; 4 \$60,000-89,999; 5 \$90,000-139,999; 6 \$140,000 and over; 9 refused                                                                            |
| resp_hh_size                                                                                                                                | People in the respondent's household (5 = five or more)                                                                                                                                                                                                |
| wearer_age, wearer_sex                                                                                                                      | Age and sex of the wearer                                                                                                                                                                                                                              |
| living                                                                                                                                      | Where the wearer lives. 1 own home, 2 with family, 3 assisted living, 4 nursing facility                                                                                                                                                               |
| care_payer                                                                                                                                  | Main payer for care, living 3 and 4 only. 1 own or family money, 2 Medicaid, 3 long-term care insurance, 4 veterans' or other program. 0 not asked                                                                                                     |
| clothes_paid_by                                                                                                                             | Whose money buys the wearer's clothes. 1 the wearer's, 2 the respondent's or other family's, 3 shared, 9 does not know                                                                                                                                 |
| difficulty_now                                                                                                                              | 1 has difficulty dressing now. 2 had it in the last 24 months, not now                                                                                                                                                                                 |
| dressing                                                                                                                                    | How the wearer gets dressed now. 1 alone, no difficulty. 2 alone, with difficulty. 3 with some help from another person. 4 mostly or entirely by another person                                                                                        |
| lasting                                                                                                                                     | 1 long-term or permanent. 2 temporary: surgery, injury or a course of treatment                                                                                                                                                                        |
| wheelchair                                                                                                                                  | 1 uses a wheelchair most of the day                                                                                                                                                                                                                    |
| removes_clothes                                                                                                                             | 1 takes clothes off at unsuitable times, at least weekly                                                                                                                                                                                               |
| k_arthritis, k_stroke, k_parkinsons, k_dementia, k_spinal_neuro, k_surgery, k_infusion, k_diabetes, k_implant, k_incontinence, k_low_vision | Health conditions, 1 yes. Arthritis of hand or shoulder; stroke; Parkinson's; dementia; spinal cord or other neurological; surgery in last 24 months; port, line or infusion; diabetes; pacemaker or implanted defibrillator; incontinence; low vision |
| usual_size                                                                                                                                  | Size that fits the wearer best now, whether or not we stock it. Women S, M, L, XL, 1X, 2X, 3X. Men S, M, L, XL, 2XL, 3XL, 4XL                                                                                                                          |
| height_in                                                                                                                                   | Wearer's height, inches                                                                                                                                                                                                                                |
| usual_channel                                                                                                                               | Where the wearer's clothes usually come from. 1 department or clothing store, 2 discount store or supercenter, 3 web or catalog, 4 pharmacy or medical-supply store, 5 care-facility order program                                                     |
| tops_per_year, bottoms_per_year                                                                                                             | Easy-dressing tops and bottoms the wearer would need in a year. For temporary difficulty, the number for the whole episode                                                                                                                             |
| max_top, max_bottom                                                                                                                         | Most the person paying would accept for one top, one bottom, in dollars                                                                                                                                                                                |
| last_price_bottom                                                                                                                           | Price paid for the last bottom bought for the wearer                                                                                                                                                                                                   |
| c101 to c112                                                                                                                                | Concept ratings, 1 to 5; numbers follow DS-27-014                                                                                                                                                                                                      |
| wearer_wt                                                                                                                                   | Projection weight, number of wearers                                                                                                                                                                                                                   |

##### Responses by who answered

| **Who answered**        | **Responses** | **Projected wearers** |
|-------------------------|---------------|-----------------------|
| Wearer                  | 1,172         | 6.65 million          |
| Family member or friend | 1,066         | 4.10 million          |
| Paid aide               | 180           | 0.47 million          |

## CI-26-121\_interviews\_August\_2026.docx

[Open the file](inputs/CI-26-121_interviews_August_2026.docx) · Word document, 42 KB

#### Home and Facility Interviews, August 2026

CI-26-121. Conducted by Bobby Ford in Chicago and the suburbs. Ten interviews of 40 to 70 minutes. Participants handled sewn mock-ups of most of the concepts. Edited for length; Q is the interviewer.

##### Interview 1. Daughter, 57, and her mother, 84. Berwyn

*The mother has lived with her daughter since a stroke in 2023. The right arm has little movement. The daughter works full time as a school bookkeeper.*

**Q. Take me through this morning.**

Daughter: Up at ten to six. I do her before I do me. She sits on the edge of the bed, and I get the bad arm in first, then I have to get the neck over her head, and that is where she gets frightened. It is dark in there and she can't help. Then I stand her up for the pants, she holds the dresser, I have maybe forty seconds before her knee goes.

**Q. This is concept 101.**

Daughter: Oh. So both arms, then I go round behind her. (Tries it.) That took, what, a minute? Ma, how is that?

Mother: It's a top. It's nice. It's soft.

Daughter: You see, from the front it's a top. She had a lovely figure and lovely clothes. She was at Marshall Field's, in gloves. I won't put her in something that looks like the hospital.

**Q. How is the length?**

Daughter: Everything is long on her. Sleeves to here, over the fingers. She was five-four when I was a girl. She's five-one now, maybe. I hem the pants, and then the knee is in the wrong place and it bags. Small isn't the answer either. She's a large through here, she's just short.

**Q. Who pays for her clothes?**

Daughter: It's her Social Security. I write the check, it's her money. My husband and I do all right, but with her things I keep it separate, because of my brother. If it's over thirty dollars I stop and think about how many I'd need. And I need a lot. We go through two tops on a good day.

**Q. Concept 106, the loop pant?**

Daughter: That's for a person who can pull. She can't pull.

##### Interview 2. Retired teacher, 71. Evanston

*Lives with her husband in a house they own. Osteoarthritis in both thumbs and one shoulder. She dresses herself.*

**Q. What has changed about getting dressed?**

Buttons, zips, bra. And tights, I gave up tights. I take longer, that's all. I'm out of the house by nine. I tutor three mornings, I have a choir, I have grandchildren.

**Q. Here is 101.**

(Turns it over.) It's open all the way down the back. Who does this up? No. That is for somebody being looked after. I'm sorry, I can see it's kind. But I would go out in a bathrobe first.

**Q. And 107 and 106?**

Now this blouse I would pick up in a store. I didn't see it wasn't buttons. I'd want the tabs not to catch my sweater. The pant is all right. The loops are clever, I can get my wrist through. I'd want them to stay in. If somebody saw a loop at my waist I would be mortified.

**Q. Where would you expect to find them?**

Where I buy my clothes. Not next to the bedpans. If you put a word on it, "adaptive" or "easy living for seniors", I'd walk straight past. I'm not a senior, I'm a person with bad thumbs.

**Q. What size do you take?**

Two-X, and I've been a two-X since my second child. Most of these brands take a fourteen and blow it up. The shoulders are out to here, and the bust is where the waist should be. And they stop at XL, or they say "extra large" as if that were the same thing.

**Q. What would you pay?**

I paid fifty-eight for the last good pair of pants. We have the two pensions and no mortgage, so on paper it isn't much, but we aren't counting pennies. I'd rather buy two that are right than six that aren't.

##### Interview 3. Nurse's aide, 34. Nursing facility, Cicero

*Eleven years as an aide. Usually has nine or ten residents to get up before breakfast.*

**Q. What slows you down?**

Bras. Cardigans. Anything over the head if they're stiff or if they fight. And pants on somebody who can't stand, because it's two of us and the roll, and the roll again.

**Q. The mock-ups are on the table.**

That one. (112.) Give me that one for the whole hall. One zip, done, and they can't get it off and they can't get into their brief. You don't know how much of my day is redoing people. That is five stars. I'd give it six.

**Q. For every resident?**

Honestly? For me, yes. Most of them aren't taking their clothes off. But it'd be faster.

**Q. 101 and 103?**

Good. Very good. The back panel on the pants has to come right across or you get a draft and they're exposed in the hall. I'd use those on seven out of my ten.

**Q. Who chooses what they wear?**

Family brings it. I never bought a stitch. Some of them have family every week and a full closet, some of them have what the last person left. I'll tell the daughter "bring soft pants" and she brings what she brings.

**Q. What happens to the clothes?**

It goes down in the bags with everything else and comes back Thursday. It's all one load down there, big machines, hot. People's nice sweaters come back for a doll. I tell families, don't bring nice.

##### Interview 4. Husband, 68, and wife, 66. Joliet

*He is a retired pipefitter with Parkinson's, diagnosed in 2021. He dresses himself. She buys most of his clothes.*

**Q. How long does a shirt take?**

Him: With buttons? Ten, twelve minutes on a bad day. I do the top one last and it's the one that beats me. I wear pullovers now. I look like I'm going to cut the grass.

**Q. Try 104.**

Him: (Puts it on.) Well, look at that. They just go. Snap, snap, right down the chest. And it has a collar. Nobody would know.

Her: He wore a shirt and tie to church for forty years.

Him: I'd wear this Thursday. I've got the cardiologist, they check the battery twice a year. I always try to look decent for her, she's a nice doctor.

**Q. And the chino?**

Him: Good. I can get my thumb in that loop. The fly is a fake? You'd want to tell a man that.

**Q. Size?**

Her: He's a two-XL in the shirt. It isn't height, it's here. (Pats his stomach.) We get an XL and leave it open over a T-shirt.

**Q. Where would you look for this?**

Her: I'd be in the men's department or online. I buy his shirts when I buy mine. He's not going to wear it if it comes out of the drugstore.

Him: I don't go in the aisle with the canes.

**Q. The price?**

Her: A decent shirt is forty-five, fifty. If he can do it himself that's cheap. I'm not being funny. If I button him, that's the day started wrong for the two of us.

##### Interview 5. Software tester, 34. Pilsen

*Spinal cord injury at 22. Uses a manual chair and dresses himself. Lives alone.*

**Q. Where do you get jeans now?**

Two places on the web, and I have a guy who alters. Regular jeans, the back goes down and the front folds up into you. And rivets. I had a pressure sore from a back pocket that cost me five weeks in bed. People design "for wheelchairs" and it's my grandfather's sweatpants.

**Q. 108?**

This is right. The back's high. You've thought about the knee. I'd want it slimmer. I'd pay eighty for it without blinking, and I don't make a lot.

**Q. How many people do you know who'd buy this?**

Guys from my rugby team, twelve or so. Women would want their own cut, you can't just make it smaller. There are a lot of people in chairs, but most of them are my grandmother. She's not out there looking for denim.

##### Interview 6. Dental receptionist, 63. Oak Lawn

*Total knee replacement in March 2026.*

**Q. How did you manage?**

The first two weeks my daughter helped, then it was me. I couldn't bend it and it was the size of a melon. I wore my nephew's basketball pants, the tear-away ones. And dresses.

**Q. 110 would have helped?**

Oh, absolutely. I'd have bought two that day. If it had been at the pharmacy when I picked up the pills, or if the hospital had put it on the list.

**Q. And now?**

Now? No. (Laughs.) I'm back in my own pants. I gave the tear-aways back in May. If I do the other knee I'll call you.

##### Interview 7. Son, 61, whose father is 88. Nursing facility, Skokie

*The father has dementia and has lived in the facility for three years. Medicaid pays for his care.*

**Q. Who looks after his clothes?**

I do. I drive down Sundays from Kenosha. My wife puts his name in everything, and things still walk.

**Q. You're shown as a good prospect for us. You have a good job.**

I run a warehouse, sure. But I'm not buying out of my paycheck. It comes from his account down there. And that account has to do his haircuts too, and his razors, and he likes a Hershey bar. So I'm careful. I've got two in college.

**Q. The polo, 102?**

That's great. He was a golfer. He'd look like himself. But what's the other half? You've got the top for him and then he's in what, sweatpants, with two of them holding him up? You've got the trouser for the ladies.

**Q. He's a candidate for 112, some would say.**

Does he take his clothes off? No. He tugs at himself when he's wet. What he needs is somebody to come when he's wet. My mother would turn over in her grave. He's a man, he ran a business. Maybe for somebody who's stripping in the dining room, I don't know. Not for him.

##### Interview 8. Life enrichment director, 49. Memory care residence, Naperville

*The residence has 44 residents. Most families pay privately.*

**Q. How do families shop?**

Online, late at night, feeling guilty. They buy the size he was five years ago. They buy what Dad would have picked. And then they ask us what works, and we say soft, loose, easy, and please label it.

**Q. The one-piece?**

We have two residents now where we've talked about something like it. Two out of forty-four. The staff would like it for more than that. I understand why. It isn't the staff who have to wear it.

**Q. And 101?**

I'd put that in our family welcome letter tomorrow. The neckline is pretty. If it opened and you could see the shoulder blades, I would not.

**Q. What colors do people go for?**

Clear ones. A navy snap on a navy shirt, nobody can find it, aides included. And soft blues and greys all look the same to our residents.

##### Interview 9. Wife, 74, and husband, 79. Park Ridge

*He had a stroke in 2022 and needs help with most dressing. They live in their own apartment.*

**Q. What is the hardest part?**

Wife: The pants. He's a hundred and ninety pounds and I'm not. He can stand at the sink for a bit. The shirt we've worked out.

**Q. Have a look at 102.**

Wife: Yes. That's nice, with the collar. He'd wear that. And for the bottom half?

**Q. There is the side-zip pant, 110.**

Wife: (Unzips it.) It comes into two pieces. It's a lot of zip, isn't it? With him lying on it. I'd catch his skin. And it's a gym pant. The ladies' trouser, the one with the seat, why don't you do that for a man?

**Q. Where do you shop for him?**

Wife: The discount store, or I send away. I look for twenty-five dollars or less, because I'm going to ruin it.

##### Interview 10. Bus dispatcher, 52. Chatham

*Six months of chemotherapy through a chest port, finished in February 2026.*

**Q. What did you wear to treatment?**

A button shirt, or a tank with a zip jacket. They need the port here. It's freezing in there, so you want sleeves.

**Q. 111?**

I'd have worn this every other Wednesday. One, maybe two, I'd just wash it. My sister would have bought it for me. It's what you give somebody when you don't know what to say.

**Q. Would you wear it now?**

It's the cancer shirt. No. I'd give it to the next one.

## FW27\_concept\_line\_sheet.pdf

[Open the file](inputs/FW27_concept_line_sheet.pdf) · PDF, 52 KB

```
--- page 1 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
1 of 6
101
Overlap-Back Knit Top
Women's   |   Top
Front
Back
Design
Looks like a crew-neck tee from the front. Two full back panels overlap and
close with three shoulder snaps. Arms go in first from the front; nothing passes
over the head.
Cloth
Viscose-modal / 6% elastane jersey, 190 g
Care
Machine wash cold, gentle. Lay flat to dry.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
102
Overlap-Back Polo
Men's   |   Top
Front
Back
Design
Mock-placket polo. Back panels overlap and snap at the shoulder, as 101.
Nothing passes over the head.
Cloth
Cotton / polyester piqué, 220 g
Care
Machine wash warm. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned

--- page 2 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
2 of 6
103
Overlap-Seat Trouser
Women's   |   Bottom
Front
Back
Design
Flat-front knit trouser. The seat is two overlapping panels that fasten at one
side waist, so the trouser goes on with the wearer seated or lying down.
Cloth
Viscose / nylon / 5% elastane ponte, 310 g
Care
Machine wash cold. Line dry. Cool iron.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
104
Magnet-Placket Oxford Shirt
Men's   |   Top
Front
Back
Design
Traditional button-down look. Sewn-on mock buttons; six pairs of encased
neodymium magnets under the placket and one pair at each cuff close the
shirt without buttoning.
Cloth
Cotton / polyester oxford, 135 g
Care
Machine wash warm, shirt closed. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned

--- page 3 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
3 of 6
105
Easy-Waist Chino
Men's   |   Bottom
Front
Back
Design
Chino with inset elastic at sides and back. Mock button and fly; hook-and-loop
fastening behind. Wide belt loops to pull on by.
Cloth
Cotton / polyester / 2% elastane twill, 240 g
Care
Machine wash warm. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
106
Loop-Waist Pull-On Pant
Women's   |   Bottom
Front
Back
Design
Straight-leg pull-on with a smooth covered elastic waist. Two loops inside the
waistband take a whole hand or wrist; they tuck away once the pant is on.
Cloth
Polyester / viscose / 4% elastane bengaline, 260 g
Care
Machine wash warm. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned

--- page 4 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
4 of 6
107
Easy-Front Blouse
Women's   |   Top
Front
Back
Design
Collarless woven blouse, roomy armhole and sleeve. Mock buttons on a
covered placket; four soft hook-and-loop tabs behind. Opens fully down the
front.
Cloth
Polyester / viscose crêpe, 120 g
Care
Machine wash warm, tabs closed. Hang to dry.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
108
Seated-Cut Jean
Men's and women's   |   Bottom
Side, front fastening open
Side, as worn
Design
Patterned for a sitting body: high back rise, low front, extra knee length. No
back pockets or rivets; flat seams. Front fastens with a long zip pull and
hook-and-loop.
Cloth
Cotton / 2% elastane denim, 11 oz
Care
Machine wash cold. Tumble dry low.
Draft sizes
S, M, L, XL (women's S-XL and men's S-XL)
Colors
To follow. Two per style.
Label
Not yet assigned

--- page 5 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
5 of 6
109
Seated-Cut Short Jacket
Men's and women's   |   Top
Front
Back
Design
Jacket that ends at the lap. Action back for pushing, close cuffs, ring zip pull.
Welt pockets set forward.
Cloth
Nylon softshell, brushed back, 280 g
Care
Machine wash cold. Tumble dry low.
Draft sizes
S, M, L, XL (women's S-XL and men's S-XL)
Colors
To follow. Two per style.
Label
Not yet assigned
110
Full Side-Zip Pant
Unisex   |   Bottom
Front
Back
Design
Track-style pant with a two-way zip from waist to hem on both sides. Goes on
over a brace, dressing or boot. Drawcord waist.
Cloth
Polyester double knit, 250 g
Care
Machine wash warm. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned

--- page 6 of 6 ---
FW27 Everyday Dressing: Concept Line Sheet
DS-27-014 rev. B   |   Concept review 2, 18 September 2026
Brandt Halsted Medical Products, Inc.  Apparel & Textiles Design.  Internal.
6 of 6
111
Access-Zip Henley
Unisex   |   Top
Front
Back
Design
Long-sleeve knit with a covered zip at each side of the chest and along each
sleeve, for lines, drains and dressings.
Cloth
Cotton / polyester interlock, 200 g
Care
Machine wash warm. Tumble dry low.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
112
Back-Zip One-Piece
Unisex   |   One-piece
Front
Back
Design
Short-sleeve top and pull-on pant joined at the waist. One zip at the centre
back with a snap tab over the pull at the neck. No openings within reach of the
wearer.
Cloth
Cotton / polyester interlock, 220 g
Care
Machine wash hot. Tumble dry.
Draft sizes
S, M, L, XL
Colors
To follow. Two per style.
Label
Not yet assigned
```

## FW\_FW27\_who\_is\_it\_for.eml

[Open the file](inputs/FW_FW27_who_is_it_for.eml) · email, 3 KB

```
From: Yolanda Simmons <yolanda.simmons@brandthalsted.com>
To: Tamika Pena <tamika.pena@brandthalsted.com>
Date: Fri, 09 Oct 2026 16:41:08 -0500
Subject: FW: FW27 Everyday Dressing: who is it for?

Ms. Pena,

For your file. These are the views I have had from the other departments so far.

Yolanda Simmons

________________________________
From: Steven Garrett
Sent: Thursday, October 8, 2026 11:20 AM
To: Gregory Mills; Jennifer Hamilton; Yolanda Simmons
Cc: Linda Anderson
Subject: RE: FW27 Everyday Dressing: who is it for?

Two things from Technical Design.

Five blocks is five blocks. I have two pattern makers until March. If you want a petite and a plus and a misses, that is three gone before anyone has said the word "men".

Please also do not ask me to grade a large up to a 3X, or chop four inches off the hem and call it petite. We did that on the basics.

Steven Garrett
Technical Design Manager

________________________________
From: Gregory Mills
Sent: Wednesday, October 7, 2026 4:52 PM
To: Jennifer Hamilton; Yolanda Simmons
Cc: Linda Anderson; Steven Garrett
Subject: RE: FW27 Everyday Dressing: who is it for?

I will speak for the facilities. 112 is the one. I have shown it at eleven buildings since Labor Day and the floor staff at every one of them asked when they could have it. Nothing else on the sheet gets that reaction. Two regional chains have asked for a sample run and one wants it across all its memory care units.

If we are choosing a market, choose the one that is asking us.

I would add 110. Everybody knows somebody with a new knee or hip. It is over a million operations a year in this country and we already sell them the walker.

Gregory Mills
Vice President, Institutional Sales

________________________________
From: Jennifer Hamilton
Sent: Wednesday, October 7, 2026 9:14 AM
To: Yolanda Simmons
Cc: Gregory Mills; Linda Anderson; Steven Garrett
Subject: FW27 Everyday Dressing: who is it for?

Yolanda,

I do not think we need to reopen the customer. She is the daughter. She is in her fifties, she has the income, and she is three-quarters of our accounts. The 2023 description has held up well: this year's orders say the same thing.

My suggestion is to put 101 and 103 under Ardmore, at Ardmore prices, and give her something she is proud to send her mother. Then 106 and 107 for herself, since her own hands will be going soon enough.

I would leave the men for FW28. They are under a third of what we sell.

Jennifer Hamilton
Director, Merchandising, Consumer Apparel
```

## RP-27-003\_FW27\_range\_plan.docx

[Open the file](inputs/RP-27-003_FW27_range_plan.docx) · Word document, 39 KB

#### FW27 Everyday Dressing: Range Plan

RP-27-003. Issued 24 September 2026 by Linda Anderson, Director, Range Planning. Agreed with Design, Merchandising, Technical Design and Consumer Insights. The limits below are fixed for this season.

##### 1. Limits

1.  Up to six styles, chosen from the twelve concepts in DS-27-014.

2.  Up to three target markets. Women and men are separate markets, because they are cut from separate blocks. A market for unisex styles may take in both.

3.  Every target market must be able to dress from the range: at least one top and one bottom designed for it. A one-piece counts as both.

4.  Up to five new fit blocks (section 4).

5.  Up to 72 SKUs. A SKU is one style in one size in one color. Every style is made in two colors.

6.  All the styles for one market carry the same sizes. Sizes may be picked singly from any block we develop.

7.  Every style must reach 16,000 units in its first year, after size coverage (section 3).

If more than one range meets all seven limits, the Committee will prefer the one with the most first-year units.

##### 2. Labels

Each target market is given one of our two labels. The label settles the retail price and where the range is sold. Prices were set in August and are not open.

|              | **Halsted Essentials**                                                                                   | **Ardmore**                                     |
|--------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Top          | \$24                                                                                                     | \$46                                            |
| Bottom       | \$28                                                                                                     | \$54                                            |
| One-piece    | \$39                                                                                                     | \$78                                            |
| Sold through | Pharmacies and medical-supply stores, discount stores, our web and catalog, care-facility order programs | Department and clothing stores, web and catalog |

First-year reach: the share of wearers, by the place their clothes usually come from, whose buyer will see the range in the first year.

| **Usual channel (survey code)**      | **Halsted Essentials** | **Ardmore** |
|--------------------------------------|------------------------|-------------|
| Department or clothing store (1)     | 0%                     | 5%          |
| Discount store or supercenter (2)    | 3%                     | 0%          |
| Web or catalog (3)                   | 3%                     | 5%          |
| Pharmacy or medical-supply store (4) | 6%                     | 0%          |
| Care-facility order program (5)      | 12%                    | 0%          |

##### 3. First-year units

Consumer Insights' convention, used for every apparel range since FW24. Units for a style are counted inside the target market it is designed for:

> **wearers x buy rate x reach x garments a year, for those who will pay the label price, x size coverage**

- Wearers: people in the market, from the survey's projection weights.

- Buy rate: 40% of those rated 5 ("definitely"), 10% of those rated 4 ("probably"), none of the rest.

- Reach: from the table in section 2, by usual channel and label.

- Garments a year: tops for a top or a one-piece, bottoms for a bottom.

- Will pay: the highest acceptable price is at or above the label price. For a one-piece, add the highest prices for a top and a bottom.

- Size coverage: the share of all wearers in the market, weighted, whose size and height are in the sizes offered. Take it from the whole market and apply it at the end. The groups of likely buyers are too small to split by size.

##### 4. Fit blocks

None of the existing blocks can be used. The current easy-dressing basics were graded from the scrubs blocks. A new block, once made, can be used for any style and any market of that sex.

| **Block**      | **Sizes**             | **Fits**                                                                      |
|----------------|-----------------------|-------------------------------------------------------------------------------|
| Women's petite | S, M, L, XL           | Under 5'4"                                                                    |
| Women's misses | S, M, L, XL           | 5'4" and over                                                                 |
| Women's plus   | 1X, 2X, 3X            | All heights; hem finished to order                                            |
| Men's regular  | S, M, L, XL           | All heights                                                                   |
| Men's big      | 2XL, 3XL, 4XL         | All heights                                                                   |
| Unisex relaxed | S, M, L, XL, 2XL, 3XL | Styles 110, 111 and 112 only. Women's 1X takes 2XL; 2X takes 3XL. All heights |
| Women's seated | S, M, L, XL           | Styles 108 and 109 only                                                       |
| Men's seated   | S, M, L, XL           | Styles 108 and 109 only                                                       |

##### 5. Dates

| **Step**                                       | **Date**                  |
|------------------------------------------------|---------------------------|
| Target markets and designs to Design Committee | Thursday, 29 October 2026 |
| Block development starts                       | Monday, 9 November 2026   |
| First fit samples                              | Week of 18 January 2027   |
| Line closed                                    | Friday, 12 March 2027     |
| In stores and on the web                       | August 2027               |

## customer\_description\_2023.pdf

[Open the file](inputs/customer_description_2023.pdf) · PDF, 50 KB

```
Our Customer
Easy-Dressing Basics. Adopted by the Design Committee, 14 March 2023.
She is a woman of 50 to 64. She works, or has just stopped. The household earns $75,000 to $150,000 a year, in a
suburb of a large city. She buys on the web in the evening and wants to have the thing settled in one order.
She chooses soft fabric, a good color and a shape that is easy to wear. She will pay for quality.
Sex
78% women
Age
Half are 53 to 66; the median is 59
Household income
Median about $95,000 (bought-in match on postal address)
Sizes
L, then M and XL. S is 12%
Orders
1.9 a year, $71 each
Where
Cook, DuPage and Lake counties lead; then Florida, Ohio, Pennsylvania
What this means for the range
• Cut for a woman of 5'6", misses sizes S to XL.
• Colors and prints that she would choose for herself this season.
• Room to move up in fabric and price.
• Men's styles follow the women's by one season.
Source: account records for web and catalog orders, October 2021 to January 2023 (3,112 accounts). Prepared by Merchandising, J.
Hamilton.
```

## dressing\_survey\_2026\_responses.csv

[Open the file](inputs/dressing_survey_2026_responses.csv) · CSV table, 309 KB

| resp\_id | completed | source | role | relation | resp\_age | resp\_sex | resp\_hh\_income | resp\_hh\_size | wearer\_age | wearer\_sex | living | care\_payer | clothes\_paid\_by | difficulty\_now | dressing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R10002 | 2026-06-08 | PANEL | 1 | 0 | 52 | F | 2 | 4 | 52 | F | 1 | 0 | 1 | 1 | 2 |
| R10005 | 2026-06-08 | PANEL | 1 | 0 | 33 | M | 3 | 4 | 33 | M | 1 | 0 | 1 | 1 | 2 |
| R10006 | 2026-06-08 | FAC | 3 | 5 | 33 | F | 2 | 2 | 93 | M | 4 | 1 | 1 | 1 | 4 |
| R10009 | 2026-06-08 | CUST | 2 | 2 | 68 | F | 4 | 1 | 93 | M | 4 | 1 | 1 | 1 | 4 |
| R10012 | 2026-06-08 | CUST | 2 | 3 | 69 | M | 5 | 3 | 93 | F | 2 | 0 | 3 | 1 | 4 |
| R10016 | 2026-06-08 | CUST | 2 | 1 | 37 | M | 4 | 3 | 36 | F | 1 | 0 | 2 | 2 | 1 |
| R10019 | 2026-06-08 | PANEL | 2 | 1 | 72 | F | 5 | 5 | 80 | M | 1 | 0 | 3 | 1 | 2 |
| R10023 | 2026-06-08 | PANEL | 1 | 0 | 66 | M | 4 | 1 | 66 | M | 1 | 0 | 1 | 1 | 2 |
| R10026 | 2026-06-08 | PANEL | 1 | 0 | 73 | F | 3 | 2 | 73 | F | 1 | 0 | 1 | 1 | 2 |
| R10027 | 2026-06-08 | PANEL | 1 | 0 | 40 | M | 1 | 2 | 40 | M | 1 | 0 | 1 | 1 | 2 |
| R10032 | 2026-06-08 | PANEL | 2 | 4 | 66 | M | 5 | 3 | 68 | F | 1 | 0 | 3 | 1 | 2 |
| R10033 | 2026-06-08 | CUST | 2 | 2 | 49 | F | 5 | 4 | 74 | M | 4 | 2 | 1 | 1 | 4 |
| R10038 | 2026-06-08 | PANEL | 1 | 0 | 71 | F | 6 | 1 | 71 | F | 1 | 0 | 1 | 1 | 2 |
| R10040 | 2026-06-08 | CUST | 2 | 1 | 69 | F | 4 | 3 | 72 | M | 1 | 0 | 3 | 1 | 3 |
| R10044 | 2026-06-08 | PANEL | 1 | 0 | 70 | M | 6 | 2 | 70 | M | 1 | 0 | 1 | 2 | 1 |
| R10045 | 2026-06-08 | CUST | 2 | 2 | 47 | F | 2 | 1 | 75 | F | 1 | 0 | 1 | 1 | 4 |
| R10050 | 2026-06-08 | PANEL | 1 | 0 | 59 | F | 4 | 2 | 59 | F | 2 | 0 | 1 | 1 | 4 |
| R10051 | 2026-06-08 | CUST | 1 | 0 | 86 | M | 5 | 5 | 86 | M | 1 | 0 | 1 | 1 | 2 |
| R10054 | 2026-06-08 | CUST | 2 | 2 | 52 | F | 4 | 2 | 77 | F | 1 | 0 | 3 | 1 | 4 |
| R10059 | 2026-06-08 | CUST | 1 | 0 | 70 | F | 3 | 4 | 70 | F | 1 | 0 | 1 | 1 | 2 |
| R10060 | 2026-06-08 | CUST | 1 | 0 | 72 | M | 3 | 5 | 72 | M | 4 | 2 | 1 | 1 | 4 |
| R10065 | 2026-06-08 | CUST | 2 | 2 | 63 | F | 4 | 1 | 91 | F | 1 | 0 | 3 | 1 | 4 |
| R10067 | 2026-06-08 | PANEL | 1 | 0 | 72 | F | 4 | 2 | 72 | F | 1 | 0 | 1 | 1 | 2 |
| R10069 | 2026-06-08 | CUST | 2 | 1 | 92 | M | 3 | 5 | 97 | F | 1 | 0 | 1 | 1 | 4 |
| R10074 | 2026-06-08 | CUST | 2 | 1 | 71 | F | 4 | 3 | 79 | M | 4 | 2 | 1 | 1 | 4 |
| R10075 | 2026-06-08 | PANEL | 2 | 1 | 62 | F | 4 | 2 | 65 | M | 1 | 0 | 2 | 1 | 2 |
| R10079 | 2026-06-08 | PANEL | 1 | 0 | 59 | F | 4 | 5 | 59 | F | 2 | 0 | 1 | 1 | 2 |
| R10082 | 2026-06-08 | PANEL | 1 | 0 | 59 | F | 5 | 1 | 59 | F | 1 | 0 | 1 | 1 | 2 |
| R10084 | 2026-06-08 | CUST | 2 | 2 | 49 | F | 2 | 2 | 77 | F | 4 | 2 | 1 | 1 | 3 |
| R10089 | 2026-06-08 | PANEL | 1 | 0 | 65 | F | 3 | 1 | 65 | F | 1 | 0 | 1 | 1 | 2 |
| R10091 | 2026-06-08 | PANEL | 1 | 0 | 63 | F | 2 | 2 | 63 | F | 1 | 0 | 1 | 1 | 2 |
| R10094 | 2026-06-08 | CUST | 2 | 1 | 84 | F | 9 | 5 | 87 | M | 1 | 0 | 3 | 1 | 4 |
| R10096 | 2026-06-08 | PANEL | 1 | 0 | 27 | M | 2 | 1 | 27 | M | 1 | 0 | 1 | 1 | 2 |
| R10099 | 2026-06-08 | PANEL | 1 | 0 | 74 | F | 3 | 1 | 74 | F | 1 | 0 | 1 | 1 | 2 |
| R10103 | 2026-06-08 | PANEL | 2 | 4 | 65 | F | 3 | 4 | 53 | M | 1 | 0 | 1 | 1 | 2 |
| R10106 | 2026-06-08 | CUST | 1 | 0 | 69 | M | 1 | 3 | 69 | M | 3 | 1 | 1 | 1 | 3 |
| R10108 | 2026-06-08 | PANEL | 1 | 0 | 63 | F | 5 | 5 | 63 | F | 1 | 0 | 1 | 2 | 1 |
| R10113 | 2026-06-08 | CUST | 2 | 4 | 52 | F | 2 | 2 | 75 | F | 1 | 0 | 1 | 2 | 1 |
| R10115 | 2026-06-08 | CUST | 2 | 2 | 51 | F | 1 | 4 | 79 | F | 3 | 1 | 2 | 1 | 4 |
| R10119 | 2026-06-08 | PANEL | 1 | 0 | 69 | F | 6 | 2 | 69 | F | 1 | 0 | 1 | 1 | 2 |
| R10121 | 2026-06-08 | CUST | 2 | 2 | 48 | F | 4 | 3 | 74 | F | 1 | 0 | 1 | 1 | 4 |
| R10125 | 2026-06-08 | PANEL | 1 | 0 | 57 | F | 1 | 2 | 57 | F | 1 | 0 | 1 | 1 | 2 |
| R10127 | 2026-06-08 | CUST | 2 | 1 | 81 | M | 3 | 1 | 74 | F | 2 | 0 | 1 | 1 | 4 |
| R10129 | 2026-06-08 | CUST | 2 | 1 | 74 | F | 3 | 2 | 76 | M | 4 | 2 | 1 | 1 | 4 |
| R10134 | 2026-06-08 | PANEL | 1 | 0 | 66 | M | 1 | 1 | 66 | M | 1 | 0 | 1 | 1 | 2 |
| R10136 | 2026-06-08 | FAC | 2 | 2 | 44 | F | 3 | 4 | 72 | M | 2 | 0 | 1 | 1 | 4 |
| R10140 | 2026-06-08 | CUST | 2 | 3 | 57 | M | 3 | 2 | 82 | M | 1 | 0 | 1 | 1 | 4 |
| R10143 | 2026-06-08 | PANEL | 2 | 2 | 65 | F | 4 | 4 | 83 | F | 4 | 2 | 2 | 1 | 3 |
| R10144 | 2026-06-08 | PANEL | 1 | 0 | 67 | M | 2 | 2 | 67 | M | 2 | 0 | 1 | 2 | 1 |
| R10149 | 2026-06-08 | PANEL | 1 | 0 | 65 | F | 2 | 1 | 65 | F | 1 | 0 | 1 | 1 | 2 |
| R10152 | 2026-06-08 | PANEL | 1 | 0 | 59 | F | 1 | 1 | 59 | F | 1 | 0 | 1 | 1 | 2 |
| R10154 | 2026-06-08 | PANEL | 2 | 2 | 60 | F | 4 | 2 | 86 | M | 1 | 0 | 1 | 1 | 4 |
| R10158 | 2026-06-09 | PANEL | 1 | 0 | 67 | F | 5 | 5 | 67 | F | 1 | 0 | 1 | 1 | 3 |
| R10160 | 2026-06-09 | FAC | 3 | 5 | 29 | M | 3 | 2 | 87 | F | 4 | 2 | 9 | 1 | 4 |
| R10164 | 2026-06-09 | PANEL | 2 | 2 | 61 | F | 6 | 1 | 84 | F | 4 | 2 | 1 | 1 | 4 |
| R10165 | 2026-06-09 | CUST | 2 | 4 | 71 | F | 4 | 1 | 85 | F | 4 | 2 | 3 | 1 | 3 |
| R10168 | 2026-06-09 | PANEL | 1 | 0 | 66 | F | 4 | 2 | 66 | F | 2 | 0 | 1 | 1 | 2 |
| R10173 | 2026-06-09 | PANEL | 1 | 0 | 54 | F | 6 | 2 | 54 | F | 1 | 0 | 3 | 2 | 1 |
| R10176 | 2026-06-09 | CUST | 2 | 2 | 46 | F | 5 | 1 | 70 | M | 4 | 1 | 3 | 1 | 4 |

… (2,359 more rows and more columns in the original file)

## easy\_dressing\_orders\_FY2026.xlsx

[Open the file](inputs/easy_dressing_orders_FY2026.xlsx) · Excel workbook, 254 KB

**Sheet: Order lines**

| Order no. | Order date | Channel | Account | Account holder birth year | Account holder sex | Ship to | Style | Size | Color | Qty | Unit price | Qty returned | Return reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 618232 | 2025-10-01 | Web | W433349 | 1980 | F | Assisted living | BH-3105 | M | Charcoal | 1 | 26 | 0 |   |
| 618232 | 2025-10-01 | Web | W433349 | 1980 | F | Assisted living | BH-2110 | M | Rose | 1 | 24 | 0 |   |
| 618243 | 2025-10-01 | Web | W594381 |   | F | Nursing facility | BH-3105 | L | Navy | 1 | 26 | 1 | Quality / shrinkage |
| 618246 | 2025-10-01 | Catalog | C442967 |   | M | Nursing facility | BH-2140 | XL | Grey Heather | 4 | 24 | 0 |   |
| 618246 | 2025-10-01 | Catalog | C442967 |   | M | Nursing facility | BH-3120 | XL | Navy | 6 | 26 | 0 |   |
| 618278 | 2025-10-01 | Web | W597744 | 1940 | F | Same as account | BH-2110 | S | Grey Heather | 1 | 24 | 0 |   |
| 618282 | 2025-10-01 | Web | W283202 | 1960 | M | Nursing facility | BH-3105 | M | Navy | 6 | 26 | 0 |   |
| 618282 | 2025-10-01 | Web | W283202 | 1960 | M | Nursing facility | BH-2110 | S | Rose | 4 | 24 | 1 | Sleeves too long |
| 618282 | 2025-10-01 | Web | W283202 | 1960 | M | Nursing facility | BH-4400 | S | Blue Floral | 2 | 32 | 0 |   |
| 618294 | 2025-10-02 | Web | W574271 | 1956 | M | Same as account | BH-2110 | XL | Rose | 1 | 24 | 1 | Not what I expected |
| 618294 | 2025-10-02 | Web | W574271 | 1956 | M | Same as account | BH-4400 | XL | Rose | 3 | 32 | 0 |   |
| 618294 | 2025-10-02 | Web | W574271 | 1956 | M | Same as account | BH-3105 | XL | Navy | 1 | 26 | 0 |   |
| 618351 | 2025-10-02 | Catalog | C451588 | 1956 | F | Same as account | BH-3105 | L | Navy | 2 | 26 | 0 |   |
| 618389 | 2025-10-02 | Web | W465014 | 1965 | F | Other residence | BH-4400 | L | Rose | 4 | 32 | 0 |   |
| 618389 | 2025-10-02 | Web | W465014 | 1965 | F | Other residence | BH-3105 | M | Charcoal | 1 | 26 | 0 |   |
| 618426 | 2025-10-02 | Web | W293928 | 1964 | F | Other residence | BH-2110 | L | Rose | 1 | 24 | 1 | Not what I expected |
| 618432 | 2025-10-02 | Web | W764657 | 1950 | F | Same as account | BH-3105 | XL | Navy | 3 | 26 | 3 | Too small |
| 618489 | 2025-10-02 | Catalog | C670964 | 1969 | F | Same as account | BH-3105 | M | Navy | 1 | 26 | 0 |   |
| 618489 | 2025-10-02 | Catalog | C670964 | 1969 | F | Same as account | BH-2110 | L | Grey Heather | 6 | 24 | 6 | Sleeves too long |
| 618520 | 2025-10-02 | Catalog | C457693 | 1964 | M | Same as account | BH-2140 | S | Navy | 2 | 24 | 0 |   |
| 618520 | 2025-10-02 | Catalog | C457693 | 1964 | M | Same as account | BH-3120 | S | Charcoal | 1 | 26 | 0 |   |
| 618531 | 2025-10-02 | Web | W808486 | 1973 | F | Nursing facility | BH-2140 | L | Navy | 1 | 24 | 1 | Quality / shrinkage |
| 618561 | 2025-10-02 | Web | W753823 | 1969 | F | Assisted living | BH-3105 | M | Charcoal | 2 | 26 | 0 |   |
| 618595 | 2025-10-02 | Web | W237156 | 1968 | F | Nursing facility | BH-3120 | M | Navy | 2 | 26 | 0 |   |
| 618595 | 2025-10-02 | Web | W237156 | 1968 | F | Nursing facility | BH-2140 | M | Grey Heather | 1 | 24 | 0 |   |
| 618610 | 2025-10-03 | Web | W471591 | 1978 | M | Same as account | BH-3120 | L | Navy | 1 | 26 | 1 | No longer needed |
| 618655 | 2025-10-03 | Catalog | C357964 | 1946 | F | Nursing facility | BH-4400 | S | Blue Floral | 1 | 32 | 1 | Too long |
| 618655 | 2025-10-03 | Catalog | C357964 | 1946 | F | Nursing facility | BH-3105 | S | Charcoal | 3 | 26 | 0 |   |
| 618655 | 2025-10-03 | Catalog | C357964 | 1946 | F | Nursing facility | BH-2110 | S | Navy | 6 | 24 | 0 |   |
| 618700 | 2025-10-03 | Catalog | C450502 | 1966 | F | Same as account | BH-3105 | XL | Navy | 2 | 26 | 0 |   |
| 618700 | 2025-10-03 | Catalog | C450502 | 1966 | F | Same as account | BH-2110 | XL | Grey Heather | 1 | 24 | 0 |   |
| 618753 | 2025-10-03 | Catalog | C288505 | 1979 | F | Same as account | BH-4400 | M | Blue Floral | 2 | 32 | 0 |   |
| 618760 | 2025-10-03 | Web | W498625 | 1967 | M | Other residence | BH-3120 | L | Charcoal | 3 | 26 | 0 |   |
| 618760 | 2025-10-03 | Web | W498625 | 1967 | M | Other residence | BH-2140 | L | Grey Heather | 3 | 24 | 0 |   |
| 618774 | 2025-10-03 | Catalog | C256929 |   | F | Nursing facility | BH-3105 | XL | Charcoal | 2 | 26 | 2 | Too long |
| 618774 | 2025-10-03 | Catalog | C256929 |   | F | Nursing facility | BH-2110 | XL | Navy | 1 | 24 | 0 |   |
| 618774 | 2025-10-03 | Catalog | C256929 |   | F | Nursing facility | BH-4400 | XL | Rose | 1 | 32 | 0 |   |
| 618801 | 2025-10-03 | Web | W758934 | 1969 | F | Other residence | BH-3105 | XL | Navy | 1 | 26 | 0 |   |
| 618801 | 2025-10-03 | Web | W758934 | 1969 | F | Other residence | BH-4400 | XL | Rose | 3 | 32 | 3 | Too long |
| 618806 | 2025-10-04 | Web | W591914 |   | F | Nursing facility | BH-2140 | S | Navy | 1 | 24 | 0 |   |
| 618806 | 2025-10-04 | Web | W591914 |   | F | Nursing facility | BH-3120 | S | Navy | 1 | 26 | 0 |   |
| 618862 | 2025-10-04 | Web | W753223 | 1955 | F | Same as account | BH-3105 | XL | Charcoal | 1 | 26 | 0 |   |
| 618885 | 2025-10-04 | Web | W256332 | 1972 | F | Nursing facility | BH-4400 | M | Rose | 3 | 32 | 0 |   |
| 618888 | 2025-10-04 | Web | W656244 | 1967 | F | Same as account | BH-4400 | M | Blue Floral | 3 | 32 | 1 | No longer needed |
| 618888 | 2025-10-04 | Web | W656244 | 1967 | F | Same as account | BH-2110 | M | Navy | 1 | 24 | 0 |   |
| 618904 | 2025-10-05 | Web | W846624 | 1970 | F | Nursing facility | BH-4400 | XL | Blue Floral | 2 | 32 | 0 |   |
| 618932 | 2025-10-05 | Catalog | C494888 | 1957 | F | Nursing facility | BH-4400 | XL | Rose | 4 | 32 | 4 | Too small |
| 618954 | 2025-10-05 | Web | W787258 | 1962 | F | Other residence | BH-3105 | XL | Navy | 2 | 26 | 2 | Too small |
| 618964 | 2025-10-05 | Web | W693643 | 1967 | F | Nursing facility | BH-2110 | L | Grey Heather | 1 | 24 | 0 |   |
| 619013 | 2025-10-05 | Web | W231014 |   | F | Same as account | BH-3120 | S | Navy | 1 | 26 | 0 |   |
| 619019 | 2025-10-05 | Web | W795991 | 1971 | M | Nursing facility | BH-4400 | S | Blue Floral | 2 | 32 | 2 | Too long |
| 619066 | 2025-10-06 | Web | W266892 | 1954 | M | Same as account | BH-3120 | S | Navy | 2 | 26 | 0 |   |
| 619066 | 2025-10-06 | Web | W266892 | 1954 | M | Same as account | BH-2140 | S | Navy | 1 | 24 | 0 |   |
| 619070 | 2025-10-06 | Catalog | C848249 | 1980 | F | Nursing facility | BH-4400 | S | Rose | 6 | 32 | 0 |   |
| 619070 | 2025-10-06 | Catalog | C848249 | 1980 | F | Nursing facility | BH-3105 | S | Charcoal | 2 | 26 | 1 | Quality / shrinkage |
| 619078 | 2025-10-06 | Web | W498734 | 1964 | M | Assisted living | BH-2110 | S | Grey Heather | 2 | 24 | 0 |   |
| 619078 | 2025-10-06 | Web | W498734 | 1964 | M | Assisted living | BH-4400 | S | Blue Floral | 2 | 32 | 0 |   |
| 619110 | 2025-10-07 | Web | W694213 | 1965 | M | Same as account | BH-4400 | M | Blue Floral | 1 | 32 | 1 | Too long |
| 619126 | 2025-10-07 | Web | W686728 | 1977 | F | Nursing facility | BH-3105 | S | Navy | 2 | 26 | 0 |   |

… (3,907 more rows in the original file)

**Sheet: Styles**

| Style | Description | Cut | Unit price | Sizes stocked | First season |
|---|---|---|---|---|---|
| BH-2110 | Snap-Back Knit Top | Women's | 24 | S, M, L, XL | Fall 2022 |
| BH-2140 | Snap-Back Knit Top | Men's | 24 | S, M, L, XL | Fall 2022 |
| BH-3105 | Elastic-Waist Knit Pant | Women's | 26 | S, M, L, XL | Fall 2022 |
| BH-3120 | Elastic-Waist Knit Pant | Men's | 26 | S, M, L, XL | Spring 2023 |
| BH-4400 | Snap-Back House Dress | Women's | 32 | S, M, L, XL | Fall 2022 |
| One length per style. Women's styles are drafted for a height of 5'6", men's for 5'10". |   |   |   |   |   |
| Web and catalog orders only. Orders placed on a facility account are billed through Institutional and are not in this file. |   |   |   |   |   |

**Sheet: Size requests**

| Date | Agent | Style asked about | Size asked for | Height given | Who for | Agent note |
|---|---|---|---|---|---|---|
| 2025-10-02 | KP | BH-3105 | Petite (size not given) | 5'1" | Mother | Hem drags, has been pinning it |
| 2025-10-02 | RG | BH-2110 | Petite M |   | Self |   |
| 2025-10-02 | DV | BH-2110 | Petite M |   | Resident | Wants a shorter sleeve too |
| 2025-10-03 | MT | BH-2110 | Petite L |   | Not said | Sent two back already |
| 2025-10-04 | DV | BH-4400 | Petite (size not given) | 5'1" | Mother | Sent two back already |
| 2025-10-09 | RG | BH-2110 | 2X |   | Mother | Says XL is cut like a straight size |
| 2025-10-10 | MT | BH-3105 | 2X |   | Self | XL too tight in the arm |
| 2025-10-11 | DV | BH-3105 | Petite L | 5'1" | Mother | Asked if we hem. We do not. |
| 2025-10-13 | DV | BH-2110 | Petite M |   | Mother | Mother has lost height, old sizes too long |
| 2025-10-14 | DV | BH-3120 | 2XL (men's) |   | Father |   |
| 2025-10-14 | MT | BH-2110 | 3X | 5'6" | Not said | Going to a department store instead |
| 2025-10-14 | KP | BH-3105 | Petite M | 5'1" | Self | Sent two back already |
| 2025-10-17 | RG | BH-3105 | Petite L | 5'2" | Mother | Will check back in spring |
| 2025-10-17 | MT | BH-3120 | 2XL (men's) | 5'10" | Self |   |
| 2025-10-18 | MT | BH-3120 | 2XL (men's) |   | Father | Bought elsewhere |
| 2025-10-19 | KP | BH-3105 | Petite L |   | Mother | Asked if we hem. We do not. |
| 2025-10-19 | MT | BH-2110 | Petite M | 5'1" | Mother | Sent two back already |
| 2025-10-19 | KP | BH-4400 | Petite L |   | Mother | Hem drags, has been pinning it |
| 2025-10-21 | MT | BH-3105 | Petite M | 4'11" | Aunt | Wants a shorter sleeve too |
| 2025-10-23 | MT | BH-4400 | Petite S |   | Mother | Hem drags, has been pinning it |
| 2025-10-24 | MT | BH-2110 | 3X | 5'3" | Mother | XL too tight in the arm |
| 2025-10-26 | MT | BH-2110 | 1X | 5'4" | Mother | Will not order without it |
| 2025-10-27 | DV | BH-4400 | 1X | 5'8" | Mother |   |
| 2025-10-27 | RG | BH-2140 | 2XL (men's) | 6'1" | Father | Asked for bigger waist, same leg |
| 2025-10-28 | KP | BH-4400 | Petite S | 5'2" | Not said | Sent two back already |
| 2025-10-30 | MT | BH-3120 | 2XL (men's) | 5'11" | Husband | Asked for bigger waist, same leg |
| 2025-10-30 | KP | BH-3105 | XS | 4'11" | Mother | Going to a department store instead |
| 2025-10-30 | KP | BH-2110 | 2X | 5'4" | Not said | XL too tight in the arm |
| 2025-10-31 | RG | BH-4400 | 2X | 5'4" | Mother | Will not order without it |
| 2025-11-01 | MT | BH-3105 | 1X | 5'4" | Resident | Says XL is cut like a straight size |
| 2025-11-02 | RG | BH-2110 | 2X |   | Mother | Asked twice this year |
| 2025-11-02 | MT | BH-4400 | 3X | 5'1" | Not said | Will not order without it |
| 2025-11-04 | KP | BH-2110 | 1X | 5'2" | Not said | Only size she wears |
| 2025-11-04 | RG | BH-2140 | 3XL (men's) |   | Husband | XL will not close over stomach |
| 2025-11-04 | KP | BH-3105 | Petite M | 5'0" | Resident |   |
| 2025-11-05 | RG | BH-2110 | 2X | 4'11" | Mother | Going to a department store instead |
| 2025-11-05 | DV | BH-3105 | Petite S |   | Mother | Sent two back already |
| 2025-11-05 | RG | BH-4400 | 2X | 5'3" | Mother | Asked twice this year |
| 2025-11-06 | MT | BH-3105 | Petite M | 5'2" | Self | Sent two back already |
| 2025-11-07 | DV | BH-2140 | 3XL (men's) |   | Husband | XL will not close over stomach |
| 2025-11-07 | RG | BH-3105 | 2X |   | Self | Only size she wears |
| 2025-11-07 | RG | BH-3105 | 3X | 5'6" | Not said |   |
| 2025-11-08 | KP | BH-4400 | Petite M |   | Aunt |   |
| 2025-11-13 | KP | BH-3105 | 3X | 5'7" | Self | Going to a department store instead |
| 2025-11-14 | KP | BH-3105 | Petite M | 5'3" | Mother | Will check back in spring |
| 2025-11-14 | MT | BH-4400 | 3X |   | Self | Going to a department store instead |
| 2025-11-15 | KP | BH-3105 | Petite L | 4'10" | Not said | Wants a shorter sleeve too |
| 2025-11-15 | RG | BH-2110 | Petite M | 5'3" | Self | Wants a shorter sleeve too |
| 2025-11-16 | DV | BH-3105 | Petite M | 5'3" | Not said | Asked if we hem. We do not. |
| 2025-11-17 | DV | BH-4400 | Petite M | 5'0" | Self | Hem drags, has been pinning it |
| 2025-11-18 | DV | BH-4400 | 1X |   | Self | Says XL is cut like a straight size |
| 2025-11-18 | DV | BH-2110 | 3X | 5'0" | Wife | Says XL is cut like a straight size |
| 2025-11-20 | MT | BH-3120 | 2XL (men's) | 5'9" | Husband |   |
| 2025-11-22 | RG | BH-3105 | Petite M |   | Not said | Asked if we hem. We do not. |
| 2025-11-22 | RG | BH-4400 | 2X |   | Not said |   |
| 2025-11-23 | RG | BH-2110 | 2X |   | Not said | Only size she wears |
| 2025-11-23 | RG | BH-3105 | Petite L | 5'1" | Aunt | Mother has lost height, old sizes too long |
| 2025-11-23 | RG | BH-2110 | Petite L |   | Resident | Will check back in spring |
| 2025-11-23 | KP | BH-3105 | 2X | 5'3" | Self | XL too tight in the arm |

… (377 more rows in the original file)
