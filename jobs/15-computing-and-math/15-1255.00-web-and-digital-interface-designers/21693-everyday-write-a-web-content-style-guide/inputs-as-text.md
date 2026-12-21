# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CMS\_fields\_and\_blocks.docx

[Open the file](inputs/CMS_fields_and_blocks.docx) · Word document, 322 KB

#### CMS page fields and blocks

marceauxmarkets.com, theme 2.0.3. Hassan Rahman, April 10, 2026. This is what an author sees after logging in. “Hard stop” means the field won’t take another character. About 7 in 10 visits are on a phone.

##### Settings every page has

| **Field**        | **Limit**        | **What it does**                                                                                                                                                                                                                                                                                                             |
|------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Page title       | 60, hard stop    | Becomes the H1. Every page gets exactly one H1 and this is it. On recipes the limit is 50.                                                                                                                                                                                                                                   |
| SEO title        | Counter, no stop | The blue line in Google and the browser tab. On publish the CMS adds “ \| Marceaux” to the end (11 characters). The counter only counts what you type. Google shows about 60 characters in total. Most old pages had the company name typed in by hand, so once they are re-saved it shows twice until someone takes it out. |
| Meta description | 155, hard stop   | The gray text in Google. The old site had no limit, so longer text came over as it was.                                                                                                                                                                                                                                      |
| Web address      | Automatic        | Built from the page title the first time you save: lowercase, hyphens, accents and punctuation dropped. Locked after publishing. Changing one means a redirect, and that’s the web team.                                                                                                                                     |
| Intro            | 160, hard stop   | Shows under the H1 and on listing cards.                                                                                                                                                                                                                                                                                     |
| Hero image       | See image sizes  | Needs alt text or the “decorative” box ticked before the page will publish.                                                                                                                                                                                                                                                  |
| Alt text         | 125, hard stop   | Ticking “decorative” sends an empty alt and the screen reader skips the picture.                                                                                                                                                                                                                                             |
| Main button      | 25, hard stop    | Label plus a destination from the list further down. One per page.                                                                                                                                                                                                                                                           |

##### Store page template

The headings Hours, Pharmacy hours, Find us, Services and About this store are H2 and come with the template. The address comes from the store list and can’t be edited on the page.

(picture: Store page template with numbered fields)

| **No.** | **Field**           | **Limit**  | **Notes**                                              |
|---------|---------------------|------------|--------------------------------------------------------|
| 1       | Hero image          | 1600 x 900 |                                                        |
| 2       | Page title          | 60         |                                                        |
| 3       | Intro               | 160        |                                                        |
| 4       | Hours rows          | 30 + 30    | Free text. Add as many rows as you need.               |
| 5       | Pharmacy hours rows | 30 + 30    | Section is hidden if empty.                            |
| 6       | Phone               | 14         | Turns into a tap-to-call link when typed with hyphens. |
| 7       | Main button         | 25         |                                                        |
| 8       | Services            | Tick boxes | Wording is set by the CMS. SNAP and WIC are in here.   |
| 9       | Callout             | 1 per page | See Callout.                                           |
| 10      | About this store    | 120 words  | Text with bold, links and lists.                       |

##### Recipe template

Ingredients, Directions and Cook’s note are H2 and come with the template.

(picture: Recipe template with numbered fields)

| **No.** | **Field**         | **Limit**    | **Notes**                                                                                                                                         |
|---------|-------------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Hero image        | 1600 x 900   | Also feeds the recipe card in Google.                                                                                                             |
| 2       | Recipe name       | 50           | Same field as Page title.                                                                                                                         |
| 3       | Intro             | 160          |                                                                                                                                                   |
| 4       | Prep, Cook, Total | 20 each      | Free text.                                                                                                                                        |
| 5       | Serves            | Whole number | One number only. The + and – buttons scale the amounts from it.                                                                                   |
| 6       | Main button       | 25           | Set to Print recipe on every recipe.                                                                                                              |
| 7       | Group heading     | 40           | H3, for recipes with parts such as filling and crust.                                                                                             |
| 8       | Ingredient rows   | 12 + 15 + 60 | Amount, Unit, Ingredient. The scaler reads 2, 1/2 and 1 1/2 in Amount. It can’t read ½, a range or a word. Leave Unit blank for things you count. |
| 9       | Steps             | 300 each     | One box per step. The CMS numbers them.                                                                                                           |
| 10      | Cook’s note       | 300          | Optional.                                                                                                                                         |

##### Catering template

How to order and Allergens are H2 and come with the template.

(picture: Catering template with numbered fields)

| **No.** | **Field**       | **Limit**  | **Notes**                                          |
|---------|-----------------|------------|----------------------------------------------------|
| 1       | Hero image      | 1600 x 900 |                                                    |
| 2       | Page title      | 60         |                                                    |
| 3       | Intro           | 160        |                                                    |
| 4       | Main button     | 25         | Set to Catering order form on every catering page. |
| 5       | Section heading | 60         | H2. Groups the trays.                              |
| 6       | Tray photo      | 800 x 600  | Optional. Alt text works the same as the hero.     |
| 7       | Tray name       | 40         | H3.                                                |
| 8       | What’s in it    | 120        |                                                    |
| 9       | Feeds           | 15         | Free text.                                         |
| 10      | Price           | 10         | Free text.                                         |
| 11      | How to order    | Text       | Bold, links and lists.                             |
| 12      | Allergen notice | Text       | Required.                                          |

##### Blocks you can add to any page

| **Block**        | **Options and limits**                                                                                                                                                                                  |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Section heading  | 60\. H2 or H3. There is no H1 or H4 in the menu.                                                                                                                                                        |
| Text             | Bold, italic, link, bulleted list, numbered list. No underline, font size or text color. Link text picks up its style on its own.                                                                       |
| Callout          | Heading 40, text 200. The heading is an H3 (22 px bold), so the callout belongs under an H2. Pick one background and one text color. The text color applies to the heading and the 17 px text together. |
| Button           | 25\. Primary (red with white text) or Secondary (white with green text and border). The main button is always Primary, so any extra one should be Secondary.                                            |
| Image            | 1200 x 800. Alt text 125, caption 120 (caption is optional).                                                                                                                                            |
| File link        | PDF, 5 MB or less. The CMS doesn’t show the file type or size, so it has to be in the link text.                                                                                                        |
| Video, map, form | Web team adds these.                                                                                                                                                                                    |

##### Callout colors in the menu

| **Background**        | **Text**              |
|-----------------------|-----------------------|
| White \#FFFFFF        | Charcoal \#2B2A29     |
| Cream \#FBF3E4        | White \#FFFFFF        |
| Cane Gold \#E3A72F    | Marceaux Red \#A8232B |
| Bayou Green \#2E664C  | Bayou Green \#2E664C  |
| Marceaux Red \#A8232B |                       |

Right now the menu lets you pick any background with any text color, 20 combinations in all. It doesn’t warn you about the bad ones. Once the guide says which pairs are OK I’ll take the rest out of the menu.

##### Image sizes

| **Used for**    | **Pixels** | **Largest file** |
|-----------------|------------|------------------|
| Hero, all pages | 1600 x 900 | 400 KB           |
| Image block     | 1200 x 800 | 300 KB           |
| Tray photo      | 800 x 600  | 200 KB           |

- JPG for photos. PNG only for logos and drawings.

- Listing cards cut a square out of the middle of the hero. Phones do about the same. Anything near the left or right edge is lost.

- The file name ends up in the web address of the picture. You can’t rename a file after it’s uploaded.

##### Where a button can go

| **Destination**     | **Mostly used on**                              |
|---------------------|-------------------------------------------------|
| Directions          | Store pages. Opens the map app.                 |
| Call store          | Store pages, catering FAQ. Starts a phone call. |
| Weekly ad           | Home, store and department pages                |
| Catering order form | Catering pages                                  |
| Print recipe        | Recipes. Opens the print view.                  |
| Careers             | Careers pages. Opens the application site.      |
| Another page        | Anywhere                                        |

## Marceaux\_Brand\_Guidelines\_v3.1.pdf

[Open the file](inputs/Marceaux_Brand_Guidelines_v3.1.pdf) · PDF, 94 KB

```
--- page 1 of 7 ---
M Marceaux
M A R K E T S
Brand Guidelines
Version 3.1, September 2023
Amanda Phillips, Brand Manager
brand@marceauxmarkets.com

--- page 2 of 7 ---
Who we are
Marceaux Markets opened on Johnston Street in Lafayette in 1958 with one butcher case and a hand-lettered
sign. Today we run stores across Acadiana and beyond, and we still make our own boudin.
This book is for anyone who makes something with our name on it: signs, circulars, shelf tags, trucks, uniforms,
radio and TV.
What we promise
Good food, close to home.
Our name
The company is Marceaux Markets. Use the full name first. After that, Marceaux is fine.
The family is the Marceaux family. The store is not “Marceaux’s.” Use the apostrophe only for a true possessive:
Marceaux’s smokehouse recipe.
Never shorten it to MM or Marceaux Mkts.
Tagline
“Good food, close to home.” goes on circulars, bags and trucks. It is not a headline, and it always keeps its period.
Marceaux Markets Brand Guidelines, version 3.1
2

--- page 3 of 7 ---
How we sound
Neighborly
Talk the way a good cashier talks to a regular. Say “you”
and “we.” Help first, sell second.
Straight-talking
Short sentences and plain words. Say what it is, what it
costs and when it is ready.
Proud of the food
Name the dish, the cut, the smoke, the town. Details do
the bragging. “Smoked over pecan wood for six hours”
beats “the best ever.”
We don’t put on an accent
Our customers are from here. They don’t need “dat,”
“cher” or “bon temps” in every ad, and people who aren’t
from here can’t always follow it. Real dish names are
always welcome. Costume dialect isn’t.
Sounds like us
“Boudin comes out of the kettle at 6 every morning.”
“Need help to the car? Just ask.”
Doesn’t sound like us
“Laissez le savings roll, cher!”
“Your premier destination for all of your grocery needs.”
Print headlines
Headlines on circulars, signs and billboards are in Title Case, eight words or fewer. One exclamation mark per
circular, total.
Marceaux Markets Brand Guidelines, version 3.1
3

--- page 4 of 7 ---
Our logo
M Marceaux
M A R K E T S
Red on white or Cream. First choice.
M Marceaux
M A R K E T S
Reversed, on Bayou Green or Marceaux Red.
Rules
Clear space on every side equals the height of the “M” in the circle.
Smallest size is 1.25 in wide in print.
Don’t stretch it, outline it, tilt it, add a shadow or put it over a busy photo.
Don’t set the name in another typeface and call it a logo.
Don’t put a store name or store number inside the clear space.
Marceaux Markets Brand Guidelines, version 3.1
4

--- page 5 of 7 ---
Color
Color
Spot
CMYK
RGB
HEX
Used for
Marceaux Red
PMS 1807 C
0 / 93 / 74 / 28
168 / 35 / 43
#A8232B
Logo, headlines, storefront signs
Bayou Green
PMS 555 C
74 / 0 / 48 / 60
46 / 102 / 76
#2E664C
Produce, pharmacy, uniforms
Cane Gold
PMS 7409 C
0 / 29 / 85 / 6
227 / 167 / 47
#E3A72F
Price bursts, accents, rules
Cream
PMS 7506 C at 25%
0 / 3 / 10 / 2
251 / 243 / 228
#FBF3E4
Backgrounds, bags
Charcoal
PMS Black 7 C
0 / 2 / 5 / 88
43 / 42 / 41
#2B2A29
Text
Red leads. A layout is roughly half white or Cream, a quarter Red, and the rest shared by Green, Gold and
Charcoal.
Marceaux Markets Brand Guidelines, version 3.1
5

--- page 6 of 7 ---
Type
Alegreya Bold
Smoked Here,
Sold Here
Headlines, prices and aisle signs. Never below 14 pt.
Open Sans
Regular and Semibold for everything else:
body copy, ingredients, legal lines, shelf tags.
Legal lines no smaller than 6.5 pt.
Setting type
Flush left, ragged right. No justified text.
All caps only on aisle signs and the word MARKETS in the logo.
Dish names keep their accents: étouffée, rémoulade, gâteau.
Marceaux Markets Brand Guidelines, version 3.1
6

--- page 7 of 7 ---
Photography
Show the real thing: our food, our stores, the people who work in them.
Daylight or warm inside light. Food shot from the side or at a table angle, close enough to see the rice.
Dishes look served, not styled. A spoon in the bowl is good. Beads, masks and plastic crawfish are not.
Employees and customers need a signed photo release on file with Marketing before we use the picture. No release, no
photo.
Kids only with a parent’s signed release.
Avoid stock photography. If you must, it can’t show a dish made wrong. Gumbo has rice in it.
Don’t set type over food.
Illustration
The rice stalk, crawfish and kettle drawings in the print library are for circulars and bags. They are drawn in one
color.
Marceaux Markets Brand Guidelines, version 3.1
7
```

## marceaux\_logo\_red.png

[Open the file](inputs/marceaux_logo_red.png) · picture, 45 KB

Picture, 1100 x 360 pixels (45 KB).

## site\_content\_inventory\_2026-04-07.xlsx

[Open the file](inputs/site_content_inventory_2026-04-07.xlsx) · Excel workbook, 25 KB

**Sheet: Pages**

| Page ID | URL path | Page type | H1 as shown | SEO title as typed | SEO title length | Meta description as typed | Meta description length | Main button label | Main button goes to | Hero image file | Hero alt text | Word count | Last edited | Edited by | Page views Jan-Mar 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | /stores/moss-street | Store | Welcome to Marceaux's Moss Street! | Lafayette Grocery Store, Supermarket, Deli, Bakery, Meat Market Lafayette LA \| Marceaux Markets | 95 | Visit your Lafayette Marceaux's today for all of your grocery needs!! | 69 | Get Directions | Directions | IMG\_3555.jpg | store | 136 | 2022-01-28 | store101 | 1736 |
| 1004 | /stores/store-102 | Store | Marceaux Markets - Lafayette (Pinhook Rd.) | Marceaux Markets Pinhook Road - Home | 36 | Grocery store in Lafayette. Hours, directions and phone number for Marceaux Markets. | 84 | Click Here | Weekly ad | pinhook-road-storefront.jpg | pinhook-road-storefront.jpg | 125 | 2024-08-24 | store102 | 989 |
| 1006 | /stores/store-103 | Store | Marceaux Markets Ambassador Caffery | Marceaux Markets \| Lafayette | 28 | Marceaux's Ambassador Caffery is your one stop shop for fresh produce, fresh meats, fresh seafood, a full service deli, a bakery, and all the items your family needs for the week, all at prices you can afford and with the friendly service you have come to expect from us. | 271 | Call Us | Call store | store103.jpg |   | 179 | 2021-09-06 | store103 | 2329 |
| 1009 | /stores/johnston-street | Store | Welcome to Marceaux's #104 Johnston St.! | Store #104 \| Marceaux Markets | 29 |   | 0 | click HERE for directions | Directions | front\_of\_store\_final2.jpg | front\_of\_store\_final2.jpg | 148 | 2023-02-19 | store104 | 3223 |
| 1011 | /stores/store-105 | Store | VEROT SCHOOL ROAD STORE | Marceaux's Verot School Road | 28 | Store 105 hours, address and phone number. | 42 | Call Us | Call store | Photo 11-8-23.JPG | Image of the front of our Lafayette store | 172 | 2025-09-14 | store105 | 384 |
| 1013 | /stores/store-106 | Store | Marceaux's #106 Broussard | Store #106 \| Marceaux Markets | 29 | Visit your Broussard Marceaux's today for all of your grocery needs!! | 69 | This Week's Ad | Weekly ad | IMG\_3166.jpg | store | 126 | 2023-11-17 | store106 | 2757 |
| 1014 | /stores/youngsville | Store | Marceaux's Youngsville | Youngsville Grocery Store, Supermarket, Deli, Bakery, Meat Market Youngsville LA \| Marceaux Markets | 99 | Grocery store in Youngsville. Hours, directions and phone number for Marceaux Markets. | 86 | View Weekly Ad | Weekly ad | youngsville-storefront.jpg | youngsville-storefront.jpg | 178 | 2021-06-03 | store107 | 1417 |
| 1015 | /stores/store-108 | Store | Welcome to Marceaux's Carencro! | Marceaux Markets Carencro - Home | 32 | Marceaux's Carencro is your one stop shop for fresh produce, fresh meats, fresh seafood, a full service deli, a bakery, and all the items your family needs for the week, all at prices you can afford and with the friendly service you have come to expect from us. | 261 | GET DIRECTIONS | Directions | store108.jpg |   | 132 | 2021-09-17 | store108 | 2454 |
| 1016 | /stores/store-109 | Store | Marceaux Markets - Scott | Marceaux Markets \| Scott | 24 |   | 0 | Get Directions | Directions | front\_of\_store\_final\_v3.jpg | Marceaux's Scott grocery store supermarket deli bakery Scott Louisiana best grocery | 128 | 2023-08-30 | store109 | 394 |
| 1019 | /stores/breaux-bridge | Store | Marceaux Markets Breaux Bridge | Marceaux Markets Breaux Bridge | 30 | Store 110 hours, address and phone number. | 42 | Get Directions | Directions | Photo 6-25-23.JPG | Image of the front of our Breaux Bridge store | 85 | 2022-04-13 | store110 | 659 |
| 1021 | /stores/store-111 | Store | Store 111 | Marceaux's Center Street | 24 | Visit your New Iberia Marceaux's today for all of your grocery needs!! | 70 | This Week's Ad | Weekly ad | IMG\_5879.jpg | store | 304 | 2022-06-05 | store111 | 1394 |
| 1023 | /stores/store-112 | Store | ADMIRAL DOYLE DRIVE STORE | Store #112 \| Marceaux Markets | 29 | Grocery store in New Iberia. Hours, directions and phone number for Marceaux Markets. | 85 | View Weekly Ad | Weekly ad | admiral-doyle-drive-storefront.jpg | admiral-doyle-drive-storefront.jpg | 75 | 2024-05-29 | store112 | 1557 |
| 1024 | /stores/abbeville | Store | Marceaux's #113 Abbeville | Abbeville Grocery Store, Supermarket, Deli, Bakery, Meat Market Abbeville LA \| Marceaux Markets | 95 | Marceaux's Abbeville is your one stop shop for fresh produce, fresh meats, fresh seafood, a full service deli, a bakery, and all the items your family needs for the week, all at prices you can afford and with the friendly service you have come to expect from us. | 262 | Directions | Directions | store113.jpg |   | 247 | 2026-03-08 | store113 | 1224 |
| 1025 | /stores/store-114 | Store | Marceaux's Kaplan | Marceaux Markets Kaplan - Home | 30 |   | 0 | Get Directions | Directions | front\_of\_store\_final2.jpg | Marceaux's Kaplan grocery store supermarket deli bakery Kaplan Louisiana best grocery | 73 | 2022-06-26 | store114 | 655 |
| 1026 | /stores/store-115 | Store | Welcome to Marceaux's Crowley! | Marceaux Markets \| Crowley | 26 | Store 115 hours, address and phone number. | 42 | GET DIRECTIONS | Directions | Photo 10-4-23.JPG | Image of the front of our Crowley store | 129 | 2022-02-09 | store115 | 625 |
| 1029 | /stores/rayne | Store | Marceaux Markets - Rayne | Marceaux Markets - Rayne | 24 | Visit your Rayne Marceaux's today for all of your grocery needs!! | 65 | View Weekly Ad | Weekly ad | IMG\_2676.jpg | store | 107 | 2025-02-16 | store116 | 1326 |
| 1031 | /stores/store-117 | Store | Marceaux Markets Eunice | Marceaux's Eunice | 17 | Grocery store in Eunice. Hours, directions and phone number for Marceaux Markets. | 81 | SEE AD | Weekly ad | eunice-storefront.jpg | eunice-storefront.jpg | 99 | 2025-03-27 | store117 | 947 |
| 1032 | /stores/store-118 | Store | Store 118 | Store #118 \| Marceaux Markets | 29 | Marceaux's Jennings is your one stop shop for fresh produce, fresh meats, fresh seafood, a full service deli, a bakery, and all the items your family needs for the week, all at prices you can afford and with the friendly service you have come to expect from us. | 261 | GET DIRECTIONS | Directions | store118.jpg |   | 82 | 2025-11-23 | store118 | 359 |
| 1034 | /stores/opelousas | Store | OPELOUSAS STORE | Opelousas Grocery Store, Supermarket, Deli, Bakery, Meat Market Opelousas LA \| Marceaux Markets | 95 |   | 0 | View Weekly Ad | Weekly ad | front\_of\_store\_final2.jpg | Marceaux's Opelousas grocery store supermarket deli bakery Opelousas Louisiana best grocery | 196 | 2022-12-20 | store119 | 823 |
| 1036 | /stores/store-120 | Store | Marceaux's #120 Ville Platte | Marceaux Markets Ville Platte - Home | 36 | Store 120 hours, address and phone number. | 42 | View Weekly Ad | Weekly ad | Photo 8-12-23.JPG | Image of the front of our Ville Platte store | 118 | 2025-03-23 | store120 | 1381 |
| 1037 | /stores/store-121 | Store | Marceaux's St. Martinville | Marceaux Markets \| St. Martinville | 34 | Visit your St. Martinville Marceaux's today for all of your grocery needs!! | 75 | Weekly Specials | Weekly ad | IMG\_6656.jpg | store | 179 | 2025-07-09 | store121 | 1631 |
| 1038 | /stores/franklin | Store | Welcome to Marceaux's Franklin! | Welcome to Marceaux's Franklin! | 31 | Grocery store in Franklin. Hours, directions and phone number for Marceaux Markets. | 83 | GET DIRECTIONS | Directions | franklin-storefront.jpg | franklin-storefront.jpg | 235 | 2024-08-20 | store122 | 674 |
| 1040 | /stores/store-123 | Store | Marceaux Markets - Morgan City | Marceaux's Morgan City | 22 | Marceaux's Morgan City is your one stop shop for fresh produce, fresh meats, fresh seafood, a full service deli, a bakery, and all the items your family needs for the week, all at prices you can afford and with the friendly service you have come to expect from us. | 264 | SEE AD | Weekly ad | store123.jpg |   | 80 | 2024-02-11 | store123 | 3170 |
| 1041 | /stores/store-124 | Store | Marceaux Markets Lake Charles | Store #124 \| Marceaux Markets | 29 |   | 0 | View Weekly Ad | Weekly ad | front\_of\_store\_final\_v3.jpg | Marceaux's Lake Charles grocery store supermarket deli bakery Lake Charles Louisiana best grocery | 60 | 2022-02-16 | store124 | 635 |
| 1043 | /stores/sulphur | Store | Store 125 | Sulphur Grocery Store, Supermarket, Deli, Bakery, Meat Market Sulphur LA \| Marceaux Markets | 91 | Store 125 hours, address and phone number. | 42 | Weekly Specials | Weekly ad | Photo 3-15-23.JPG | Image of the front of our Sulphur store | 284 | 2025-10-10 | store125 | 550 |
| 1044 | /stores/store-126 | Store | GONZALES STORE | Marceaux Markets Gonzales - Home | 32 | Visit your Gonzales Marceaux's today for all of your grocery needs!! | 68 | Directions &amp; Map | Directions | IMG\_2649.jpg | store | 224 | 2022-07-16 | store126 | 1081 |
| 1046 | /recipes/recipe-211 | Recipe | MAWMAW'S BEST EVER CRAWFISH ETOUFFEE!! | Best Crawfish Etouffee Recipe, Easy Crawfish Etouffee, Authentic Louisiana Crawfish Etouffee | 92 | Click here for the best crawfish etouffee recipe in Louisiana!!! | 64 | Print | Print recipe | IMG\_2231.jpg |   | 224 | 2020-01-08 | asandoval | 3453 |
| 1048 | /recipes/chicken-and-sausage-gumbo | Recipe | Chicken and Sausage Gumbo | Chicken and Sausage Gumbo \| Recipes \| Marceaux Markets \| Lafayette, LA | 70 | A dark roux gumbo with chicken thighs and smoked sausage. | 57 | Print this recipe | Print recipe | Chicken\_and\_sausage\_gumbo\_FINAL.jpg | A bowl of chicken and sausage gumbo on a wooden table | 235 | 2025-10-09 | culinary | 2315 |
| 1049 | /recipes/seafood-gumbo | Recipe | SEAFOOD GUMBO | Seafood Gumbo | 13 | Click here for the best seafood gumbo recipe in Louisiana!!! | 60 | Print Recipe | Print recipe | seafood-gumbo.jpg |   | 752 | 2018-09-15 | culinary | 12066 |
| 1050 | /recipes/gumbo-z-herbes | Recipe | Mawmaw's Gumbo Z'herbes | Recipe: Gumbo Z'herbes | 22 | Try our delicious gumbo z'herbes recipe today! | 46 | Print Recipe | Print recipe | IMG\_8059.jpg | IMG\_8059.jpg | 777 | 2020-01-26 | culinary | 746 |
| 1052 | /recipes/shrimp-and-okra-gumbo | Recipe | Shrimp and Okra Gumbo Recipe | Shrimp and Okra Gumbo Recipe \| Marceaux Markets | 47 | Summer gumbo with fresh okra cooked down with tomatoes and Gulf shrimp. This is a recipe that everybody in the family is going to love and it is easy enough to make on a weeknight with ingredients you can find at any of our stores. | 231 | Printable Version | Print recipe | shrimp-and-okra-gumbo-hero.jpg | picture of shrimp and okra gumbo | 486 | 2020-10-07 | culinary | 3063 |
| 1053 | /recipes/turkey-and-andouille-gumbo | Recipe | Turkey and andouille gumbo | Best Turkey and Andouille Gumbo Recipe, Easy Turkey and Andouille Gumbo, Authentic Louisiana Turkey and Andouille Gumbo | 119 |   | 0 | Print | Print recipe | recipe8.png | turkey and andouille gumbo | 624 | 2023-02-18 | asandoval | 4824 |
| 1054 | /recipes/recipe-217 | Recipe | Easy Jambalaya!! | Jambalaya Recipe | 16 | Brown jambalaya with pork, sausage and chicken in one black iron pot. | 69 | PRINT THIS RECIPE! | Print recipe | shutterstock\_757928375.jpg | Jambalaya recipe cajun food louisiana recipes easy dinner | 236 | 2022-05-28 | culinary | 445 |
| 1055 | /recipes/pastalaya | Recipe | Pastalaya | Pastalaya - Marceaux's | 22 | Jambalaya made with pasta in place of rice, big enough for a crowd. | 67 | Print | Print recipe | Pastalaya\_FINAL.jpg | A bowl of pastalaya on a wooden table | 660 | 2024-09-01 | culinary | 454 |
| 1058 | /recipes/red-beans-and-rice | Recipe | Cajun Red Beans and Rice | Red Beans and Rice \| Recipes \| Marceaux Markets \| Lafayette, LA | 63 | Click here for the best red beans and rice recipe in Louisiana!!! | 65 | Print | Print recipe | red-beans-and-rice.jpg |   | 723 | 2019-12-21 | culinary | 402 |
| 1059 | /recipes/white-beans-and-tasso | Recipe | White beans and tasso | White Beans and Tasso | 21 | Try our delicious white beans and tasso recipe today! | 53 | Print | Print recipe | IMG\_2019.jpg | IMG\_2019.jpg | 415 | 2024-11-06 | culinary | 204 |
| 1061 | /recipes/maque-choux | Recipe | Corn Maque Choux (Mock Shoe) | Recipe: Maque Choux | 19 | Fresh corn smothered with onion, bell pepper and tomato. This is a recipe that everybody in the family is going to love and it is easy enough to make on a weeknight with ingredients you can find at any of our stores. | 216 | Print | Print recipe | maque-choux-hero.jpg | picture of maque choux | 474 | 2018-02-16 | asandoval | 452 |
| 1064 | /recipes/smothered-okra | Recipe | Mawmaw's Smothered Okra | Smothered Okra Recipe \| Marceaux Markets | 40 |   | 0 | Printable Version | Print recipe | recipe14.png | smothered okra | 290 | 2023-10-20 | culinary | 1480 |
| 1065 | /recipes/recipe-223 | Recipe | Best Ever Smothered Potatoes! | Best Smothered Potatoes Recipe, Easy Smothered Potatoes, Authentic Louisiana Smothered Potatoes | 95 | Potatoes and onions smothered in a black iron skillet with smoked sausage. | 74 | Print Recipe | Print recipe | shutterstock\_577945267.jpg | Smothered Potatoes recipe cajun food louisiana recipes easy dinner | 684 | 2025-06-01 | culinary | 375 |
| 1066 | /recipes/smothered-cabbage | Recipe | Smothered Cabbage Recipe | Smothered Cabbage Recipe | 24 | Cabbage cooked down with pickled pork and onion. | 48 | Print | Print recipe | Smothered\_cabbage\_FINAL.jpg | A bowl of smothered cabbage on a wooden table | 242 | 2018-08-09 | culinary | 1151 |
| 1068 | /recipes/smothered-pork-steaks | Recipe | Smothered pork steaks | Smothered Pork Steaks - Marceaux's | 34 | Click here for the best smothered pork steaks recipe in Louisiana!!! | 68 | Print this recipe | Print recipe | smothered-pork-steaks.jpg |   | 324 | 2023-12-18 | culinary | 1501 |
| 1070 | /recipes/rice-and-gravy | Recipe | Easy Rice and Gravy!! | Rice and Gravy \| Recipes \| Marceaux Markets \| Lafayette, LA | 59 | Try our delicious rice and gravy recipe today! | 46 | Print this recipe | Print recipe | IMG\_6686.jpg | IMG\_6686.jpg | 530 | 2021-08-01 | web.team | 293 |
| 1071 | /recipes/rice-dressing | Recipe | Rice Dressing | Rice Dressing | 13 | Ground pork, beef and chicken livers stirred into rice with green onion. This is a recipe that everybody in the family is going to love and it is easy enough to make on a weeknight with ingredients you can find at any of our stores. | 232 | Print | Print recipe | rice-dressing-hero.jpg | picture of rice dressing | 492 | 2025-04-30 | culinary | 414 |
| 1072 | /recipes/cornbread-dressing | Recipe | Mawmaw's Cornbread Dressing | Recipe: Cornbread Dressing | 26 |   | 0 | Print this recipe | Print recipe | recipe20.png | cornbread dressing | 656 | 2020-11-21 | culinary | 334 |
| 1075 | /recipes/recipe-229 | Recipe | Oyster dressing | Oyster Dressing Recipe \| Marceaux Markets | 41 | French bread dressing with oysters and their liquor. | 52 | Click here to print | Print recipe | shutterstock\_449872766.jpg | Oyster Dressing recipe cajun food louisiana recipes easy dinner | 367 | 2025-09-08 | culinary | 1881 |
| 1076 | /recipes/eggplant-and-shrimp-casserole | Recipe | Eggplant and Shrimp Casserole | Best Eggplant and Shrimp Casserole Recipe, Easy Eggplant and Shrimp Casserole, Authentic Louisiana Eggplant and Shrimp Casserole | 128 | Eggplant smothered with shrimp and baked under buttered breadcrumbs. | 68 | PRINT THIS RECIPE! | Print recipe | Eggplant\_and\_shrimp\_casserole\_FINAL.jpg | A bowl of eggplant and shrimp casserole on a wooden table | 748 | 2020-03-08 | culinary | 1746 |
| 1077 | /recipes/stuffed-mirlitons | Recipe | STUFFED MIRLITONS | Stuffed Mirlitons Recipe | 24 | Click here for the best stuffed mirlitons recipe in Louisiana!!! | 64 | Print | Print recipe | stuffed-mirlitons.jpg |   | 495 | 2021-01-30 | asandoval | 750 |
| 1079 | /recipes/stuffed-bell-peppers | Recipe | Best Ever Stuffed Bell Peppers! | Stuffed Bell Peppers - Marceaux's | 33 | Try our delicious stuffed bell peppers recipe today! | 52 | Click here to print | Print recipe | IMG\_7689.jpg | IMG\_7689.jpg | 219 | 2019-03-31 | culinary | 508 |
| 1080 | /recipes/crawfish-boil | Recipe | Crawfish Boil Recipe | Crawfish Boil \| Recipes \| Marceaux Markets \| Lafayette, LA | 58 | A 30 pound sack, corn, potatoes and how long to soak. This is a recipe that everybody in the family is going to love and it is easy enough to make on a weeknight with ingredients you can find at any of our stores. | 213 | Click here to print | Print recipe | crawfish-boil-hero.jpg | picture of crawfish boil | 266 | 2025-10-07 | culinary | 3891 |
| 1082 | /recipes/crawfish-fettuccine | Recipe | Crawfish fettuccine | Crawfish Fettuccine | 19 |   | 0 | Print this recipe | Print recipe | recipe26.png | crawfish fettuccine | 408 | 2022-11-24 | culinary | 4461 |
| 1085 | /recipes/recipe-235 | Recipe | Crayfish Pie | Recipe: Crawfish Pie | 20 | Deep dish pie with crawfish tails in a light roux filling. | 58 | Print | Print recipe | shutterstock\_715616914.jpg | Crawfish Pie recipe cajun food louisiana recipes easy dinner | 469 | 2025-12-02 | culinary | 1646 |
| 1087 | /recipes/crawfish-cornbread | Recipe | Mawmaw's Crawfish Cornbread | Crawfish Cornbread Recipe \| Marceaux Markets | 44 | Cornbread baked with crawfish tails, corn and jalapeño. | 55 | Click here to print | Print recipe | Crawfish\_cornbread\_FINAL.jpg | A bowl of crawfish cornbread on a wooden table | 568 | 2019-06-29 | web.team | 5394 |
| 1089 | /recipes/crawfish-bisque | Recipe | Crawfish Bisque (from scratch) | Best Crawfish Bisque Recipe, Easy Crawfish Bisque, Authentic Louisiana Crawfish Bisque | 86 | Click here for the best crawfish bisque recipe in Louisiana!!! | 62 | Print Recipe | Print recipe | crawfish-bisque.jpg |   | 484 | 2019-07-12 | culinary | 2857 |
| 1090 | /recipes/crawfish-bread | Recipe | Crawfish bread | Crawfish Bread Recipe | 21 | Try our delicious crawfish bread recipe today! | 46 | Click here to print | Print recipe | IMG\_6109.jpg | IMG\_6109.jpg | 614 | 2022-09-29 | culinary | 6711 |
| 1091 | /recipes/fried-catfish | Recipe | Fried Catfish | Fried Catfish - Marceaux's | 26 | Thin catfish in seasoned cornmeal with how to keep the oil hot. This is a recipe that everybody in the family is going to love and it is easy enough to make on a weeknight with ingredients you can find at any of our stores. | 223 | Printable Version | Print recipe | fried-catfish-hero.jpg | picture of fried catfish | 601 | 2018-05-26 | culinary | 187 |
| 1093 | /recipes/catfish-courtbouillon | Recipe | CATFISH COURTBOUILLON | Catfish Courtbouillon \| Recipes \| Marceaux Markets \| Lafayette, LA | 66 |   | 0 | PRINT THIS RECIPE! | Print recipe | recipe32.png | catfish courtbouillon | 248 | 2023-11-24 | culinary | 955 |
| 1096 | /recipes/recipe-241 | Recipe | Best Ever Redfish on the Half Shell! | Redfish on the Half Shell | 25 | Redfish grilled skin side down with garlic butter. | 50 | Click here to print | Print recipe | shutterstock\_659021292.jpg | Redfish on the Half Shell recipe cajun food louisiana recipes easy dinner | 443 | 2022-09-02 | web.team | 666 |
| 1097 | /recipes/barbecue-shrimp | Recipe | Barbecue Shrimp Recipe | Recipe: Barbecue Shrimp | 23 | Head on shrimp in a peppery butter sauce with bread for dipping. | 64 | PRINT THIS RECIPE! | Print recipe | Barbecue\_shrimp\_FINAL.jpg | A bowl of barbecue shrimp on a wooden table | 750 | 2022-02-12 | culinary | 2027 |
| 1098 | /recipes/shrimp-creole | Recipe | Shrimp Creole | Shrimp Creole Recipe \| Marceaux Markets | 39 | Click here for the best shrimp creole recipe in Louisiana!!! | 60 | Printable Version | Print recipe | shrimp-creole.jpg |   | 238 | 2022-09-12 | culinary | 1792 |

… (75 more rows in the original file)

**Sheet: Store details as shown**

| Page ID | Store | Store hours as shown | Pharmacy hours as shown | Phone as shown | SNAP / WIC line as shown |
|---|---|---|---|---|---|
| 1001 | Moss Street | Mon-Sun 6AM-10PM | M-F 9-7, Sat 9-5, closed Sun | (337) 555-0101 | We take EBT/Food Stamps |
| 1004 | Pinhook Road | Everyday: 6:00 am - 10:00 pm |   | 337-555-0102 | SNAP and WIC accepted |
| 1006 | Ambassador Caffery | 6a-10p Mon-Sun | 9:00 am - 7:00 pm weekdays, 9:00 am - 5:00 pm Saturday | 337 555 0103 | EBT accepted |
| 1009 | Johnston Street | Mon-Sun 6AM-10PM | M-F 9-7, Sat 9-5, closed Sun | (337)555-0104 | We take EBT/Food Stamps |
| 1011 | Verot School Road | 6 A.M. – 10 P.M. Daily |   | 1-337-555-0105 | Food Stamps &amp; WIC welcome! |
| 1013 | Broussard | every day 6 til 10 | M-F 9-7, Sat 9-5, closed Sun | 337.555.0106 | We take EBT/Food Stamps |
| 1014 | Youngsville | 6:00AM to 10:00PM Mon-Sun | Mon-Fri 9AM-7PM Sat 9AM-5PM | (337) 555-0107 | SNAP and WIC accepted |
| 1015 | Carencro | Open Daily 6AM-9PM |   | 337-555-0108 | EBT accepted |
| 1016 | Scott | Daily: 6:00 am - 9:00 pm |   | 337 555 0109 | We accept EBT, WIC |
| 1019 | Breaux Bridge | 6a-9p Open Daily | Monday - Friday 9 to 7, Saturday 9 to 5. CLOSED SUNDAYS | (337)555-0110 | Food Stamps &amp; WIC welcome! |
| 1021 | Center Street | 6 a.m. to 9 p.m. 7 days a week |   | 1-337-555-0111 | We take EBT/Food Stamps |
| 1023 | Admiral Doyle Drive | 6 A.M. – 10 P.M. Everyday | Mon-Fri 9AM-7PM Sat 9AM-5PM | 337.555.0112 | SNAP and WIC accepted |
| 1024 | Abbeville | 7 days a week 6 til 9 | 9:00 am - 7:00 pm weekdays, 9:00 am - 5:00 pm Saturday | (337) 555-0113 | EBT accepted |
| 1025 | Kaplan | 6:00AM to 9:00PM M-Sat, 7:00AM to 8:00PM Sun |   | 337-555-0114 | We accept EBT, WIC |
| 1026 | Crowley | Mon-Sun 6AM-9PM | Monday - Friday 9 to 7, Saturday 9 to 5. CLOSED SUNDAYS | 337 555 0115 | Food Stamps &amp; WIC welcome! |
| 1029 | Rayne | Mon - Sat: 6:00 am - 9:00 pm, Sunday: 7:00 am - 8:00 pm |   | (337)555-0116 | We take EBT/Food Stamps |
| 1031 | Eunice | 6a-9p M-Sat, 7a-8p Sun | Mon-Fri 9AM-7PM Sat 9AM-5PM | 1-337-555-0117 | SNAP and WIC accepted |
| 1032 | Jennings | 6 a.m. to 9 p.m. Monday thru Saturday, 7 a.m. to 8 p.m. Sundays |   | 337.555.0118 | EBT accepted |
| 1034 | Opelousas | 6 A.M. – 10 P.M. Daily | M-F 9a-7p / S 9a-5p | (337) 555-0119 | We accept EBT, WIC |
| 1036 | Ville Platte | Monday thru Saturday 6 til 9, Sundays 7 til 8 |   | 337-555-0120 | Food Stamps &amp; WIC welcome! |
| 1037 | St. Martinville | 6:00AM to 9:00PM M-Sat, 7:00AM to 8:00PM Sun |   | 337 555 0121 | We take EBT/Food Stamps |
| 1038 | Franklin | M-Sat 6AM-9PM, Sun 7AM-8PM |   | (337)555-0122 | SNAP and WIC accepted |
| 1040 | Morgan City | Mon - Sat: 6:00 am - 9:00 pm, Sunday: 7:00 am - 9:00 pm |   | 1-985-555-0123 | EBT accepted |
| 1041 | Lake Charles | 6a-10p Open Daily | M-F 9a-7p / S 9a-5p | 337.555.0124 | We accept EBT, WIC |
| 1043 | Sulphur | 6 a.m. to 10 p.m. 7 days a week |   | (337) 555-0125 | Food Stamps &amp; WIC welcome! |
| 1044 | Gonzales | 6 A.M. – 10 P.M. Everyday |   | 225-555-0126 | EBT accepted |

## store\_list\_2026-04.xlsx

[Open the file](inputs/store_list_2026-04.xlsx) · Excel workbook, 9 KB

**Sheet: Stores**

| Store no. | Web name | Street address | City | State | ZIP | Phone | Mon-Sat open | Mon-Sat close | Sun open | Sun close | Pharmacy | Pharmacy Mon-Fri | Pharmacy Sat | Catering pickup | Hot bar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | Moss Street | 2904 Moss Street | Lafayette | LA | 70501 | 337-555-0101 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 102 | Pinhook Road | 1812 West Pinhook Road | Lafayette | LA | 70508 | 337-555-0102 | 06:00 | 22:00 | 06:00 | 22:00 | N |   |   | Y | Y |
| 103 | Ambassador Caffery | 4416 Ambassador Caffery Parkway | Lafayette | LA | 70508 | 337-555-0103 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 104 | Johnston Street | 3320 Johnston Street | Lafayette | LA | 70503 | 337-555-0104 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 105 | Verot School Road | 1975 Verot School Road | Lafayette | LA | 70508 | 337-555-0105 | 06:00 | 22:00 | 06:00 | 22:00 | N |   |   | Y | Y |
| 106 | Broussard | 610 Albertson Parkway | Broussard | LA | 70518 | 337-555-0106 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 107 | Youngsville | 2218 Lafayette Street | Youngsville | LA | 70592 | 337-555-0107 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 108 | Carencro | 3745 North University Avenue | Carencro | LA | 70520 | 337-555-0108 | 06:00 | 21:00 | 06:00 | 21:00 | N |   |   | Y | Y |
| 109 | Scott | 918 Apollo Road | Scott | LA | 70583 | 337-555-0109 | 06:00 | 21:00 | 06:00 | 21:00 | N |   |   | Y | Y |
| 110 | Breaux Bridge | 1404 Rees Street | Breaux Bridge | LA | 70517 | 337-555-0110 | 06:00 | 21:00 | 06:00 | 21:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 111 | Center Street | 1126 Center Street | New Iberia | LA | 70560 | 337-555-0111 | 06:00 | 21:00 | 06:00 | 21:00 | N |   |   | Y | Y |
| 112 | Admiral Doyle Drive | 2735 East Admiral Doyle Drive | New Iberia | LA | 70560 | 337-555-0112 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 113 | Abbeville | 2501 Veterans Memorial Drive | Abbeville | LA | 70510 | 337-555-0113 | 06:00 | 21:00 | 06:00 | 21:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 114 | Kaplan | 407 North Cushing Avenue | Kaplan | LA | 70548 | 337-555-0114 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | Y |
| 115 | Crowley | 1630 North Parkerson Avenue | Crowley | LA | 70526 | 337-555-0115 | 06:00 | 21:00 | 06:00 | 21:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 116 | Rayne | 813 The Boulevard | Rayne | LA | 70578 | 337-555-0116 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | Y |
| 117 | Eunice | 1250 West Laurel Avenue | Eunice | LA | 70535 | 337-555-0117 | 06:00 | 21:00 | 07:00 | 20:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 118 | Jennings | 1909 Elton Road | Jennings | LA | 70546 | 337-555-0118 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | Y |
| 119 | Opelousas | 1541 Creswell Lane | Opelousas | LA | 70570 | 337-555-0119 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 120 | Ville Platte | 725 Tate Cove Road | Ville Platte | LA | 70586 | 337-555-0120 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | Y |
| 121 | St. Martinville | 1012 North Main Street | St. Martinville | LA | 70582 | 337-555-0121 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | Y |
| 122 | Franklin | 1817 Northwest Boulevard | Franklin | LA | 70538 | 337-555-0122 | 06:00 | 21:00 | 07:00 | 20:00 | N |   |   | N | N |
| 123 | Morgan City | 1203 Brashear Avenue | Morgan City | LA | 70380 | 985-555-0123 | 06:00 | 21:00 | 07:00 | 21:00 | N |   |   | Y | Y |
| 124 | Lake Charles | 4825 Nelson Road | Lake Charles | LA | 70605 | 337-555-0124 | 06:00 | 22:00 | 06:00 | 22:00 | Y | 9:00-19:00 | 9:00-17:00 | Y | Y |
| 125 | Sulphur | 2340 Ruth Street | Sulphur | LA | 70663 | 337-555-0125 | 06:00 | 22:00 | 06:00 | 22:00 | N |   |   | Y | Y |
| 126 | Gonzales | 1422 South Burnside Avenue | Gonzales | LA | 70737 | 225-555-0126 | 06:00 | 22:00 | 06:00 | 22:00 | N |   |   | Y | Y |

… (more columns in the original file)

**Sheet: Notes**

- Store Operations master list. Owner: Austin Wright. Last checked April 2, 2026.
- Web name is the only name to use for the store on the website. Towns with one store go by the town. Lafayette and New Iberia have more than one store, so those go by the street.
- Pharmacies are closed Sunday. Blank = no pharmacy.
- Hot bar serves plate lunches Monday to Friday, 10:30 a.m. to 2 p.m., at every store marked Y.
- All stores take SNAP. WIC: Gonzales (126) is still waiting on its WIC approval.
- Store numbers are for internal use (trucks, payroll, help desk).

## theme-tokens.css

[Open the file](inputs/theme-tokens.css) · style sheet, 3 KB

```
/* marceaux-theme 2.0.3 | theme-tokens.css | 2026-03-24 | H. Rahman
   Live values. Edit here, not in the blocks. */

:root {
  /* color */
  --mm-red: #A8232B;        /* Marceaux Red */
  --mm-green: #2E664C;      /* Bayou Green */
  --mm-gold: #E3A72F;       /* Cane Gold */
  --mm-cream: #FBF3E4;      /* Cream */
  --mm-charcoal: #2B2A29;   /* Charcoal, default text */
  --mm-white: #FFFFFF;
  --mm-rule: #D9D4CA;       /* hairlines only */

  /* type */
  --mm-font-heading: "Alegreya", Georgia, serif;
  --mm-font-body: "Open Sans", Arial, sans-serif;
  --mm-h1: 700 2.5rem/1.15 var(--mm-font-heading);     /* 40px */
  --mm-h2: 700 1.75rem/1.2 var(--mm-font-heading);     /* 28px */
  --mm-h3: 700 1.375rem/1.25 var(--mm-font-heading);   /* 22px */
  --mm-body: 400 1.0625rem/1.6 var(--mm-font-body);    /* 17px */
  --mm-small: 400 0.9375rem/1.5 var(--mm-font-body);   /* 15px, captions */
  --mm-button: 600 1.0625rem/1 var(--mm-font-body);    /* 17px */

  /* layout */
  --mm-measure: 42rem;      /* longest text line */
  --mm-gap: 1.5rem;
  --mm-radius: 4px;
}

body { font: var(--mm-body); color: var(--mm-charcoal); background: var(--mm-white); }
h1 { font: var(--mm-h1); color: var(--mm-red); }
h2 { font: var(--mm-h2); color: var(--mm-green); }
h3 { font: var(--mm-h3); color: var(--mm-charcoal); }

/* links in running text: always underlined */
.mm-text a { color: var(--mm-green); text-decoration: underline; text-underline-offset: 0.15em; }
.mm-text a:hover { color: var(--mm-red); }
.mm-callout a { color: inherit; text-decoration: underline; }

/* buttons */
.mm-btn { font: var(--mm-button); padding: 0.875rem 1.25rem; border-radius: var(--mm-radius); min-height: 48px; }
.mm-btn--primary { background: var(--mm-red); color: var(--mm-white); border: 2px solid var(--mm-red); }
.mm-btn--secondary { background: var(--mm-white); color: var(--mm-green); border: 2px solid var(--mm-green); }

/* callout: authors pick one background and one text color */
.mm-callout { padding: 1.25rem 1.5rem; border-radius: var(--mm-radius); }
.mm-callout h3 { color: inherit; }
.mm-callout--bg-white { background: var(--mm-white); border: 1px solid var(--mm-rule); }
.mm-callout--bg-cream { background: var(--mm-cream); }
.mm-callout--bg-gold { background: var(--mm-gold); }
.mm-callout--bg-green { background: var(--mm-green); }
.mm-callout--bg-red { background: var(--mm-red); }
.mm-callout--text-charcoal { color: var(--mm-charcoal); }
.mm-callout--text-white { color: var(--mm-white); }
.mm-callout--text-red { color: var(--mm-red); }
.mm-callout--text-green { color: var(--mm-green); }

@media (max-width: 600px) {
  :root {
    --mm-h1: 700 2rem/1.15 var(--mm-font-heading);
    --mm-h2: 700 1.5rem/1.2 var(--mm-font-heading);
    --mm-gap: 1rem;
  }
  .mm-btn { display: block; width: 100%; text-align: center; }
}
```

## three\_live\_pages.docx

[Open the file](inputs/three_live_pages.docx) · Word document, 39 KB

#### Three live pages, copied April 9

One of each kind, for the before and after examples. Text is exactly what’s on the site. The facts are right, it’s only the writing that needs help. The line about the photo says what’s in the picture.

##### 1. Store page: Johnston Street

marceauxmarkets.com/stores/johnston-street

| **Field**        | **On the site now**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Page title       | Welcome to Marceaux’s \#104 Johnston St.!                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| SEO title        | Store \#104 \| Marceaux Markets                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Meta description | (blank)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Intro            | (blank)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Hero image       | front_of_store_final2.jpg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Alt text         | front_of_store_final2.jpg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Photo shows      | The front of the store in morning light, red Marceaux sign over the doors, a row of carts and potted ferns by the entrance. No people.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Hours            | Mon-Sun 6AM-10PM                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Pharmacy hours   | M-F 9-7, Sat 9-5, closed Sun                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Phone            | (337)555-0104                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Address          | 3320 Johnston Street, Lafayette, LA 70503                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Main button      | click HERE for directions                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Services         | We take EBT/Food Stamps                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Callout          | (none)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| About this store | Marceaux’s Johnston St. is THE place dat locals have trusted since 1958! We are proud to be the original location and the store where it all began, and we strive to provide our valued customers with the very best in fresh meats, fresh produce and fresh seafood at prices that can’t be beat. Our smokehouse is located on site and smoked sausage and tasso is made there fresh 6 days a week (closed sundays). Don’t forget to check out the hot bar, which offers plate lunches M-F from 10:30-2:00, and our pharmacy now has a drive thru for your convenience!! Catering orders can be picked up at the deli. Also accepting WIC. For more information on our Weekly specials click here. |

##### 2. Recipe: crawfish étouffée

marceauxmarkets.com/recipes/recipe-211

[TABLE]

##### 3. Catering page: party trays

marceauxmarkets.com/catering/party-trays

[TABLE]

## working\_session\_notes\_2026-04-08.docx

[Open the file](inputs/working_session_notes_2026-04-08.docx) · Word document, 40 KB

#### Web content working session: what we decided

Wednesday, April 8, 2026, 1:30 to 3 p.m., Support Office, room 2B. Notes by Tiffany Nakamura (Training).

**Here:** Linda Castro (Digital Marketing), Amanda Phillips (Brand), Hassan Rahman (web developer), Austin Wright (Store Operations), Soo-ah Weaver (Catering), Adaeze Sandoval (Culinary, recipes), Ruben Carter (Legal and Compliance), Susan Flores (dietitian), Tiffany

All of this is settled and goes in the web content style guide. Anything not covered here is up to whoever writes the guide. Where the web needs something different from the 2023 brand book, these notes win for the web and the brand book stays as it is for print (Amanda is fine with that).

##### Who it’s for

- 26 store page owners (one per store, mostly assistant managers), 8 people in Culinary, 11 in Catering. 45 people total. Editing opens May 5.

- They edit store pages, recipes and catering pages. Department, news, events, careers and company pages stay with the web team, so the guide doesn’t need a section on those.

- Most of them will update a page from the back office between other things. Linda: “If they have to read it twice, we lost them.” Aim for a 6th to 8th grade reading level, in the guide and on the pages.

##### General writing

- AP style is the fallback, Merriam-Webster for spelling. Differences from AP are listed here.

- No serial comma (that’s AP anyway).

- **Sentence case** for every heading, page title, SEO title and button. Title Case is for print.

- All caps never. Exclamation marks: none in headings or buttons, one per page at most anywhere else.

- **Times:** 6 a.m., 10:30 a.m., noon, midnight. Ranges use “to,” not a dash: 6 a.m. to 10 p.m. No :00.

- **Days:** spell them out. Monday to Friday. Use “Daily” when all seven days are the same.

- **Dates:** Tuesday, May 5. Spell out the month (AP shortens some, we don’t). No “5th,” no 5/5. Add the year only if it isn’t this year.

- **Phone:** 337-555-0100. No parentheses, dots or 1 in front.

- **Number ranges** use “to” as well: feeds 20 to 25.

- “Louisiana” in a sentence, “LA” in an address.

##### Names

- Marceaux Markets the first time on a page, Marceaux after that. Same as the brand book. “Marceaux’s” is all over the site and needs to go.

- Austin: no store numbers on public pages. Customers don’t know them and they get mixed up with the address.

- A store page’s title is **Marceaux Markets + the web name** from the store list: Marceaux Markets Eunice, Marceaux Markets Johnston Street.

- People search “grocery store” plus the town. The SEO title and meta description on a store page both need the town and the words “grocery store.”

##### Food words

Adaeze’s list. Add to it from what’s on the site.

- Keep the accents: étouffée, fricassée, rémoulade, gâteau, filé, jalapeño. Type them in titles, text and alt text. File names go without.

- boudin, cracklins, tasso, andouille, roux, maque choux, sauce piquante, courtbouillon, king cake: all lowercase in a sentence.

- Cajun and Creole are capitalized. So shrimp Creole, oysters Bienville.

- crawfish, never crayfish or crawdads

- po’boy, po’boys

- plate lunch (two words), hot bar (two words)

- coleslaw (one word)

- the trinity: fine in an intro, but the ingredient list says onion, bell pepper and celery

##### Recipes (Adaeze, Susan)

- The title is the name of the dish and that’s all. No “best ever,” “easy,” “recipe” or exclamation marks. “Mawmaw’s” only when there’s a real person we can name and Marketing has her OK in writing. None of the ones up now have that. This is about the page title. “Recipe” is fine in the SEO title, since that’s what people search for.

- Ingredients go in the order they’re used.

- Spell out units: cup, tablespoon, teaspoon, pound, ounce. Type fractions as 1/2, not ½ (the scaler, see Hassan’s sheet). If the old recipe has a range, use the higher number for an ingredient and the lower number for Serves.

- Butter in cups or tablespoons, not sticks.

- Prep notes come after the ingredient: 1 large onion, chopped.

- One action per step, or two that happen together. Start with the verb. Say what it should look like, not just how long.

- Temperatures: 350°F. Poultry always gets a step that says cook to 165°F. Ground meat and raw sausage, 160°F.

- Times: 20 minutes, 1 hour 10 minutes.

- Don’t say Louisiana or Gulf in a recipe’s title or ingredients. We can’t know which pack people will pick up.

- “Healthy,” “heart-healthy,” “low sodium,” “gluten-free” and the like only after Susan has checked the recipe.

##### Catering (Soo-ah, Ruben)

- Whole-dollar prices with no cents: \$62. Never a price in a sentence or a picture, only in the Price field, so there’s one place to change it.

- Orders need 48 hours’ notice. Say it that way on every catering page.

- SNAP can’t be used for catering or hot food. Say “SNAP benefits can’t be used for catering orders.”

- This notice goes on every catering page, word for word: **“Our kitchens handle milk, eggs, fish, shellfish, tree nuts, peanuts, wheat, soy and sesame. Ask the deli team about ingredients before you order.”**

- Never write “allergen-free,” “nut-free” or “safe for.”

##### Store pages (Austin)

- Regular hours go in the Hours rows. Holiday hours go in the callout, up to two weeks ahead, and come down the next day. The regular rows stay the same.

- Say SNAP and WIC. Not “food stamps,” not “EBT” by itself.

- No prices on store pages. Link to the weekly ad.

- “Louisiana crawfish” or “Gulf shrimp” on a store page only if the seafood buyer has confirmed it. Otherwise just crawfish, shrimp.

##### Buttons, pictures, access

- Button labels are all over the place. Linda wants **one label for each button destination** and everybody uses it. Whoever writes the guide picks them.

- No “click here,” on buttons or in links.

- Nothing important goes inside a picture. No flyers as images. If there’s a flyer, type the words on the page.

- Ruben: our accessibility statement promises WCAG 2.1 Level AA, so the guide has to get people there. That includes the callout colors.

- Same photo release rule as the brand book.

##### Who to ask, who signs off

| **Topic**                                       | **Person**      | **When**                                             |
|-------------------------------------------------|-----------------|------------------------------------------------------|
| Anything on the site, web addresses, redirects  | Hassan Rahman   | Before you change a live address                     |
| Store hours, phone, services                    | Austin Wright   | When the store list is wrong                         |
| Recipes                                         | Adaeze Sandoval | Reviews every new recipe before it goes live         |
| Health and diet claims                          | Susan Flores    | Before it goes live                                  |
| Catering items and prices                       | Soo-ah Weaver   | Before it goes live                                  |
| Allergens, SNAP and WIC wording, photo releases | Ruben Carter    | If you want to say anything different from the guide |
| Logo and brand                                  | Amanda Phillips | Questions. She also keeps the guide up to date.      |

Team mailbox: web@marceauxmarkets.com

##### Keeping pages current

- Store pages: check the first Monday of January, April, July and October, and the same day if hours change.

- Recipes: once a year.

- Catering: every price change, and a full read before Mardi Gras, Easter, graduation season and Thanksgiving.
