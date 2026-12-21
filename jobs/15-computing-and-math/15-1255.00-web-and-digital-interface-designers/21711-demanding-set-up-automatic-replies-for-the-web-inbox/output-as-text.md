# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## autoreply.json

[Open the file](output/autoreply.json) · JSON data, 174 KB

```
{
  "version": "3",
  "settings": {
    "reply_to_source": "reply_to",
    "include_original": false,
    "envelope_sender": "empty",
    "max_replies_per_sender_24h": 5,
    "headers": {
      "Auto-Submitted": "auto-replied",
      "X-Auto-Response-Suppress": "All"
    },
    "notices": [
      {
        "from": "2026-01-15",
        "until": "2026-01-19",
        "en": "Monday, January 19 is Martin Luther King Jr. Day. Our office, phones, email and repair shop are closed. The Dallas and Plano stores are open 12:00 to 4:00. Garland, Arlington and Mesquite are closed. Monday’s school pick-ups move to Wednesday, January 21.",
        "es": "El lunes 19 de enero es el Día de Martin Luther King Jr. La oficina, los teléfonos, el correo y el taller están cerrados. Las tiendas de Dallas y Plano abren de 12:00 a 4:00. Garland, Arlington y Mesquite están cerradas. Lo que se recoge los lunes en las escuelas se recoge el miércoles 21 de enero."
      },
      {
        "from": "2026-01-15",
        "until": "2026-01-24",
        "en": "The Garland store is closed on Saturday, January 24, for inventory.",
        "es": "La tienda de Garland está cerrada el sábado 24 de enero por inventario."
      },
      {
        "from": "2026-02-09",
        "until": "2026-02-16",
        "en": "Monday, February 16 is Presidents’ Day. Our stores keep normal hours. Several school districts are out, so check with your school before you leave an instrument for pick-up.",
        "es": "El lunes 16 de febrero es el Día de los Presidentes. Nuestras tiendas tienen su horario normal. Varios distritos escolares no tienen clases, así que pregunte en su escuela antes de dejar un instrumento para que lo recojamos."
      },
      {
        "from": "2026-03-02",
        "until": "2026-03-20",
        "en": "There are no school pick-ups from Monday, March 16 to Friday, March 20, because of spring break.",
        "es": "No recogemos en las escuelas del lunes 16 al viernes 20 de marzo por las vacaciones de primavera."
      }
    ]
  },
  "templates": {
    "login": {
      "subject": "How to sign in to your Harwood account",
      "html_file": "templates/login.html",
      "text_file": "templates/login.txt"
    },
    "login_es": {
      "subject": "Cómo entrar a su cuenta de Harwood",
      "html_file": "templates/login_es.html",
      "text_file": "templates/login_es.txt"
    },
    "activation": {
      "subject": "How to get a new activation email",
      "html_file": "templates/activation.html",
      "text_file": "templates/activation.txt"
    },
    "activation_es": {
      "subject": "Cómo recibir otro correo de activación",
      "html_file": "templates/activation_es.html",
      "text_file": "templates/activation_es.txt"
    },
    "activate_button": {
      "subject": "When the Activate button does nothing",
      "html_file": "templates/activate_button.html",
      "text_file": "templates/activate_button.txt"
    },
    "activate_button_es": {
      "subject": "Si el botón Activate no hace nada",
      "html_file": "templates/activate_button_es.html",
      "text_file": "templates/activate_button_es.txt"
    },
    "email_change": {
      "subject": "Changing the email address on your account",
      "html_file": "templates/email_change.html",
      "text_file": "templates/email_change.txt"
    },
    "email_change_es": {
      "subject": "Cómo cambiar el correo de su cuenta",
      "html_file": "templates/email_change_es.html",
      "text_file": "templates/email_change_es.txt"
    },
    "return": {
      "subject": "How to return your instrument",
      "html_file": "templates/return.html",
      "text_file": "templates/return.txt"
    },
    "return_es": {
      "subject": "Cómo devolver su instrumento",
      "html_file": "templates/return_es.html",
      "text_file": "templates/return_es.txt"
    },
    "buy": {
      "subject": "How to buy your instrument",
      "html_file": "templates/buy.html",
      "text_file": "templates/buy.txt"
    },
    "buy_es": {
      "subject": "Cómo comprar su instrumento",
      "html_file": "templates/buy_es.html",
      "text_file": "templates/buy_es.txt"
    },
    "card": {
      "subject": "How to change the card on your account",
      "html_file": "templates/card.html",
      "text_file": "templates/card.txt"
    },
    "card_es": {
      "subject": "Cómo cambiar la tarjeta de su cuenta",
      "html_file": "templates/card_es.html",
      "text_file": "templates/card_es.txt"
    },
    "statements": {
      "subject": "Where to find your statements and receipts",
      "html_file": "templates/statements.html",
      "text_file": "templates/statements.txt"
    },
    "statements_es": {
      "subject": "Dónde ver sus estados de cuenta y recibos",
      "html_file": "templates/statements_es.html",
      "text_file": "templates/statements_es.txt"
    },
    "repair": {
      "subject": "How to get your instrument repaired",
      "html_file": "templates/repair.html",
      "text_file": "templates/repair.txt"
    },
    "repair_es": {
      "subject": "Cómo reparar su instrumento",
      "html_file": "templates/repair_es.html",
      "text_file": "templates/repair_es.txt"
    },
    "size": {
      "subject": "How to change to another size",
      "html_file": "templates/size.html",
      "text_file": "templates/size.txt"
    },
    "size_es": {
      "subject": "Cómo cambiar a otro tamaño",
      "html_file": "templates/size_es.html",
      "text_file": "templates/size_es.txt"
    },
    "stores": {
      "subject": "Our stores and hours",
      "html_file": "templates/stores.html",
      "text_file": "templates/stores.txt"
    },
    "stores_es": {
      "subject": "Nuestras tiendas y horarios",
      "html_file": "templates/stores_es.html",
      "text_file": "templates/stores_es.txt"
    },
    "school_login": {
      "subject": "Where schools sign in to order",
      "html_file": "templates/school_login.html",
      "text_file": "templates/school_login.txt"
    },
    "ack_care": {
      "subject": "We have your message",
      "html_file": "templates/ack_care.html",
      "text_file": "templates/ack_care.txt"
    },
    "ack_care_plain": {
      "subject": "We have your message",
      "html_file": "templates/ack_care_plain.html",
      "text_file": "templates/ack_care_plain.txt"
    },
    "ack_billing": {
      "subject": "Billing has your message",
      "html_file": "templates/ack_billing.html",
      "text_file": "templates/ack_billing.txt"
    },
    "ack_billing_plain": {
      "subject": "Billing has your message",
      "html_file": "templates/ack_billing_plain.html",
      "text_file": "templates/ack_billing_plain.txt"
    },
    "ack_repair": {
      "subject": "The repair shop has your message",
      "html_file": "templates/ack_repair.html",
      "text_file": "templates/ack_repair.txt"
    },
    "ack_one_day": {
      "subject": "We have your message",
      "html_file": "templates/ack_one_day.html",
      "text_file": "templates/ack_one_day.txt"
    },
    "ack_gentle": {
      "subject": "We have your message",
      "html_file": "templates/ack_gentle.html",
      "text_file": "templates/ack_gentle.txt"
    },
    "ack_theft": {
      "subject": "We have your message about the theft",
      "html_file": "templates/ack_theft.html",
      "text_file": "templates/ack_theft.txt"
    },
    "ack_access": {
      "subject": "Signing in without the code page",
      "html_file": "templates/ack_access.html",
      "text_file": "templates/ack_access.txt"
    },
    "ack_step_up": {
      "subject": "We have your message about a step-up horn",
      "html_file": "templates/ack_step_up.html",
      "text_file": "templates/ack_step_up.txt"
    },
    "card_number": {
      "subject": "Please don’t email card numbers",
      "html_file": "templates/card_number.html",
      "text_file": "templates/card_number.txt"
    },
    "ack_care_es": {
      "subject": "Recibimos su mensaje",

… (the rest is in the original file)
```

## note.docx

[Open the file](output/note.docx) · Word document, 40 KB

To Nathan Vandenberg. Thursday, January 15, 2026

The file is ready to import. **Your slide number is 45%, not 60%.** Two queues can’t keep the one-business-day promise, so their replies say three days (Care) and ten days (Billing). And a few people need one of us **before** Friday at 5:00. They are listed first.

#### Needs a person before the switch

| **Who (ticket)**                               | **What**                                                                                                                                                                   | **Who acts, by when**                       |
|------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Andre Simmons (48398)                          | Signed in and sees another family’s name, address and instrument.                                                                                                          | **Walter, now**                             |
| Chad Wernicke (48225)                          | Coming to Dallas Thursday at 4:00. Asks if he should bring the broken sax too.                                                                                             | **Arthur, today before 4:00**               |
| Crystal Bauman (48321)                         | Cracked clarinet, audition Saturday 8:30 a.m. Phone 469-555-0117.                                                                                                          | **Omar, by noon Friday** for the rush bench |
| Derek Haugen (48348)                           | Moves to Tulsa Friday, wants to mail his trombone. Bill day is the 20th. Needs a prepaid label.                                                                            | Care, Friday morning                        |
| Tasha Greenlee (48272)                         | House fire, saxophone gone. Asks us not to take the payment on the 20th. We’re closed Monday.                                                                              | Care and Lisa, Friday                       |
| Janet Colvin (48263), Eileen Marchetti (48292) | A son and a husband have died. Janet would rather not come to a store.                                                                                                     | Care, a personal call or letter, Friday     |
| Renee Talbot (48331)                           | Laid off, can’t make the payment on the 15th. She wrote before her bill day, as our terms ask.                                                                             | Lisa, Friday                                |
| Harold Quist (48388)                           | Bank dispute and Attorney General. Wants a manager’s written answer, “not a form letter”. He gets no automatic reply.                                                      | **You**                                     |
| Corinne Baptiste (48352)                       | Mold in the trombone, son with asthma, urgent care visit.                                                                                                                  | **You**, with Omar                          |
| Curtis Wynn (48333), Kim Barrow (48330)        | Curtis’s email asks us to move his account to a new address and confirm card digits. It may not be him. Kim’s ex-husband has her login. Give neither any details by email. | Care, call the number on file               |
| Dorothy Haines (48289)                         | Emailed her full card number. Our reply doesn’t repeat it, but it is still in the mailbox and in the export in the folder.                                                 | You: have both deleted                      |

#### What happens to the Monday to Wednesday mail

| **Messages** | **What they get**                                                                                                                                                                                                                         | **Afterwards**                                                                                   |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **45**       | Their full answer: signing in 16, returns 9, buying 5, stores and hours 5, cards and statements 4, repairs 3, changing size 3.                                                                                                            | Solved. Reopens if they reply, and a person reads it.                                            |
| **53**       | A note that we have their message and when we’ll write: Care 25, Billing 17, Repair 5, Portal 4, School 2.                                                                                                                                | Open in that queue.                                                                              |
| **5**        | Nothing, on purpose. Harold Quist (above). Tina Marbury, whose reply would go to her whole booster list. Peggy Aldridge, who asked for none. Melissa Trent’s first two emails, because her third says she got in. That one gets the note. | Harold, Tina and Peggy stay open. Melissa’s first two close.                                     |
| **18**       | Nothing. Newsletters, out-of-office replies, sales pitches, bounces, portal reports.                                                                                                                                                      | 13 close. 3 autopay-failure lists go to Lisa, a fake password email to Walter, a bounce to Care. |

It also answers anything older than January 12, and anything from Thursday and Friday, that is still open. I haven’t seen that mail. Before you press the button, export it and run it through replay.py. Until then, have everyone skip the 45 marked “solved” in results.csv.

#### The number for your slide

Use this: **“In a test on three days of mail, 45 of 101 people (45%) would get their full answer automatically.”** It counts people, not messages, and leaves out spam and machine mail. It is a test, not a result: nobody has yet told us the answer worked. For a real figure by the 27th, export the mail from January 20 to 26 and count what was solved and not reopened.

60% would take 16 more people. Nearly all the rest are double charges, refunds, losses and one-off questions, where an automatic answer would be a guess. Walter’s fix to the Buy page on February 2 should add about three.

#### When people are told they’ll hear from us

| **Queue**                         | **The reply says**      | **Why**                                                                                                                                       |
|-----------------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Repair, School, Portal            | **One business day**    | True. All three should be caught up by Friday. With Monday closed, that means Tuesday the 20th.                                               |
| Care, and Spanish outside Billing | **Three business days** | About 31 waiting at 5:00 Friday, and Dakota is out the 20th and 21st. Cleared by Thursday the 22nd.                                           |

… (the rest is in the original file)

## results.csv

[Open the file](output/results.csv) · CSV table, 18 KB

| ticket | received | from | subject | rule | template\_sent | sent\_to | queue | status | priority | account\_match | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 48208 | 2026-01-12 02:41 | noreply@harwoodbandandorchestra.com | Website contact form: Something else | sales\_pitch |   |   | none | solved | low | none |   |
| 48210 | 2026-01-12 04:00 | noreply@harwoodbandandorchestra.com | Autopay exceptions for Jan 12 | autopay\_report |   |   | billing | open | high | none |   |
| 48211 | 2026-01-12 04:22 | it-support@harwoodbandandorchestra-mail.net | Password expires today | lookalike\_domain |   |   | portal | open | high | none |   |
| 48212 | 2026-01-12 05:12 | noreply-dmarc@reports.mailbrook.net | Report Domain: harwoodbandandorchestra.com Submitter: mailbrook.net | machine\_mail |   |   | none | solved | low | none |   |
| 48213 | 2026-01-12 06:30 | news@borweekly.net | This week: spring rental returns, what to expect | machine\_mail |   |   | none | solved | low | none |   |
| 48215 | 2026-01-12 06:49 | preinhardt@caddoridgeisd.org | Can't log in to order | school\_login | school\_login | preinhardt@caddoridgeisd.org | school | solved | normal | from |   |
| 48217 | 2026-01-12 07:03 | mteague@duckcreekisd.org | Automatic reply: January statement available | machine\_mail |   |   | none | solved | low | from |   |
| 48218 | 2026-01-12 07:05 | mailer-daemon@mx2.dfwinbox.net | Undelivered Mail Returned to Sender | bounce |   |   | care | open | low | none |   |
| 48219 | 2026-01-12 07:42 | noreply@harwoodbandandorchestra.com | Website contact form: Portal login | login | login | kboyle@pecanmail.net | care | solved | normal | reply\_to |   |
| 48220 | 2026-01-12 08:15 | devon.ashcraft@dfwinbox.net | can't log in | login | login | devon.ashcraft@dfwinbox.net | care | solved | normal | from |   |
| 48221 | 2026-01-12 08:52 | wendy.strand@dfwinbox.net | oboe in the shop | repair\_by\_hand | ack\_repair | wendy.strand@dfwinbox.net | repair | open | high | from |   |
| 48222 | 2026-01-12 09:12 | melissa.trent@trinitypost.net | Password | one\_off\_48222\_48284 |   |   | none | solved | normal | from |   |
| 48224 | 2026-01-12 09:37 | noreply@harwoodbandandorchestra.com | Website contact form: Billing | charges | ack\_billing | evan.moss@mailbrook.net | billing | open | normal | reply\_to |   |
| 48225 | 2026-01-12 09:55 | chad.wernicke@dfwinbox.net | Re: \[HB #47866\] Loaner saxophone | reply\_in\_thread | ack\_care | chad.wernicke@dfwinbox.net | care | open | high | from |   |
| 48228 | 2026-01-12 10:25 | noreply@harwoodbandandorchestra.com | Website contact form: Store info | stores | stores | joanntibbs@dfwinbox.net | care | solved | normal | none |   |
| 48229 | 2026-01-12 10:50 | becca@lindholmfamily.net | Website | login | login | becca@lindholmfamily.net | care | solved | normal | from |   |
| 48230 | 2026-01-12 11:20 | noreply@harwoodbandandorchestra.com | Website contact form: Billing | charges | ack\_billing | scott.mahaffey@trinitypost.net | billing | open | normal | reply\_to |   |
| 48231 | 2026-01-12 11:56 | cfitch@mailbrook.net | Return viola + refund | charges | ack\_billing | cfitch@mailbrook.net | billing | open | normal | from |   |
| 48234 | 2026-01-12 12:12 | jorge.nunez@northtexmail.net | cobro doble | es\_billing | ack\_billing\_es | jorge.nunez@northtexmail.net | billing | open | normal | from |   |
| 48236 | 2026-01-12 12:44 | noreply@harwoodbandandorchestra.com | Website contact form: Buy my instrument | buy | buy | rachel.stroud@mailbrook.net | billing | solved | normal | reply\_to |   |
| 48237 | 2026-01-12 13:08 | noreply@harwoodbandandorchestra.com | Website contact form: Portal login | care\_by\_hand | ack\_care | vince.pardo@dfwinbox.net | care | open | high | reply\_to |   |
| 48240 | 2026-01-12 13:33 | lvoss@northtexmail.net | New portal sign in | access | ack\_access | lvoss@northtexmail.net | portal | open | high | from |   |
| 48241 | 2026-01-12 14:17 | noreply@harwoodbandandorchestra.com | Website contact form: Portal login | email\_change | email\_change | stacy.dunham@pecanmail.net | care | solved | normal | none |   |
| 48242 | 2026-01-12 14:48 | grace.whitlow@trinitypost.net | bigger cello | size | size | grace.whitlow@trinitypost.net | care | solved | normal | from |   |
| 48243 | 2026-01-12 15:19 | naomi.feld@northtexmail.net | Repair tech opening | everything\_else | ack\_care | naomi.feld@northtexmail.net | care | open | normal | none |   |
| 48244 | 2026-01-12 15:38 | noreply@harwoodbandandorchestra.com | Website contact form: Return my instrument | return | return | dwhitfield@pecanmail.net | care | solved | normal | reply\_to |   |
| 48245 | 2026-01-12 16:02 | noreply@harwoodbandandorchestra.com | Website contact form: Repair | repair | repair | holly.vance@mailbrook.net | repair | solved | normal | reply\_to |   |
| 48247 | 2026-01-12 16:29 | ydecker@bluebonnetmail.net | payoff | buy | buy | ydecker@bluebonnetmail.net | billing | solved | normal | from |   |
| 48250 | 2026-01-12 17:22 | luis.ferrer@northtexmail.net | returning violin | return | return | luis.ferrer@northtexmail.net | care | solved | normal | from |   |
| 48251 | 2026-01-12 17:55 | tmarbury@trinitypost.net | \[Bent Oak Boosters\] Instrument return day? | group\_mail |   |   | school | open | normal | none |   |
| 48252 | 2026-01-12 18:21 | noreply@harwoodbandandorchestra.com | Website contact form: Buy my instrument | account\_number\_billing | ack\_billing\_plain | gloomis@loomiselectric.net | billing | open | normal | account\_number |   |
| 48254 | 2026-01-12 18:58 | peggy.aldridge@pecanmail.net | Thank you Arthur | no\_reply\_wanted |   |   | care | open | low | none |   |
| 48256 | 2026-01-12 19:05 | noreply@harwoodbandandorchestra.com | Website contact form: Billing | login | login | angela.ruiz.dfw@pecanmail.net | care | solved | normal | reply\_to |   |
| 48258 | 2026-01-12 19:34 | joel.amundsen@trinitypost.net | sax repair | repair | repair | joel.amundsen@trinitypost.net | repair | solved | normal | from |   |
| 48259 | 2026-01-12 20:10 | monica.tate@mailbrook.net | Turn in clarinet | return | return | monica.tate@mailbrook.net | care | solved | normal | from |   |
| 48260 | 2026-01-12 20:33 | noreply@harwoodbandandorchestra.com | Website contact form: Portal login | es\_login | login\_es | rosa.elizondo@pecanmail.net | care | solved | normal | reply\_to |   |
| 48262 | 2026-01-12 21:30 | stuart.renfro@bluebonnetmail.net | Automatic payment question | card | card | stuart.renfro@bluebonnetmail.net | billing | solved | normal | from |   |
| 48263 | 2026-01-12 22:46 | noreply@harwoodbandandorchestra.com | Website contact form: Return my instrument | gentle | ack\_gentle | janet.colvin@bluebonnetmail.net | care | open | urgent | reply\_to |   |
| 48264 | 2026-01-12 23:21 | ingrid.sato@pecanmail.net | delete my information | wrong\_account\_or\_privacy | ack\_one\_day | ingrid.sato@pecanmail.net | portal | open | urgent | none |   |
| 48267 | 2026-01-13 03:26 | noreply@harwoodbandandorchestra.com | Website contact form: Billing | sales\_pitch |   |   | none | solved | low | none |   |
| 48270 | 2026-01-13 04:00 | noreply@harwoodbandandorchestra.com | Autopay exceptions for Jan 13 | autopay\_report |   |   | billing | open | high | none |   |
| 48271 | 2026-01-13 05:58 | doug.yancey@dfwinbox.net | STOP | care\_by\_hand | ack\_care | doug.yancey@dfwinbox.net | care | open | high | from |   |
| 48272 | 2026-01-13 06:41 | tasha.greenlee@northtexmail.net | alto sax rental | gentle | ack\_gentle | tasha.greenlee@northtexmail.net | care | open | urgent | from |   |
| 48273 | 2026-01-13 07:01 | bostrow@elmprairieisd.org | Re: January statement available | machine\_mail |   |   | none | solved | low | from |   |
| 48274 | 2026-01-13 07:07 | postmaster@caddoridgeisd.org | Delivery delayed: Your Harwood portal has moved | machine\_mail |   |   | none | solved | low | none |   |

… (the rest is in the original file)

## templates/ack\_access.html

[Open the file](output/templates/ack_access.html) · web page, 4 KB

```
Signing in without the code page 

 Call 214-555-0140, extension 118. Walter can activate your account for you.

 We can sign you in by phone

 Hello,

 Call  214-555-0140 , extension 118, and ask for Walter Matthews. He can activate your account for you over the phone. He is here Monday to Friday, 9:00 to 4:00.

  Why:  the page with the six code boxes doesn’t work with a screen reader or with a keyboard alone. That is a fault on our side, not yours. The company that makes the page is working on it. We don’t have a date yet.

 Walter has your message too, and will write back within  one business day .

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_access.txt

[Open the file](output/templates/ack_access.txt) · text, 1 KB

```
Hello,

Call 214-555-0140, extension 118, and ask for Walter Matthews. He can activate your account for you over the phone. He is here Monday to Friday, 9:00 to 4:00.

Why: the page with the six code boxes doesn’t work with a screen reader or with a keyboard alone. That is a fault on our side, not yours. The company that makes the page is working on it. We don’t have a date yet.

Walter has your message too, and will write back within one business day.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_billing.html

[Open the file](output/templates/ack_billing.html) · web page, 4 KB

```
Billing has your message 

 Billing will write back within ten business days.

 Billing has your message

 Hi {{customer.first_name|there}},

 We have your message. Billing will check it and write back to you within  ten business days .

 We know that’s a long wait when it’s about money. The new site has brought Billing a lot of mail, and each account is checked by hand. You don’t need to write again.

 Writing from an address that isn’t on your account? Reply with the account holder’s name so we can find you.

 If your bill day comes first and that’s a problem, call  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_billing.txt

[Open the file](output/templates/ack_billing.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

We have your message. Billing will check it and write back to you within ten business days.

We know that’s a long wait when it’s about money. The new site has brought Billing a lot of mail, and each account is checked by hand. You don’t need to write again.

Writing from an address that isn’t on your account? Reply with the account holder’s name so we can find you.

If your bill day comes first and that’s a problem, call 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_billing\_es.html

[Open the file](output/templates/ack_billing_es.html) · web page, 4 KB

```
Billing recibió su mensaje 

 Le contestaremos en español dentro de diez días hábiles.

 Recibimos su mensaje

 Hola:

 Recibimos su mensaje. El departamento de cobros (Billing) lo va a revisar y le contestaremos en español dentro de  diez días hábiles .

 Sabemos que es mucho esperar cuando se trata de dinero. Billing ha recibido mucho correo por el sitio nuevo y cada cuenta se revisa a mano. No tiene que volver a escribir.

 ¿Nos escribe desde un correo que no está en su cuenta? Conteste con el nombre del titular para que podamos encontrarla.

 Si su día de cobro llega antes y eso es un problema, llame al  214-555-0140 , de lunes a viernes de 9:00 a 5:30.

 {{notice.es}}

 Este es un aviso automático para que sepa que recibimos su mensaje.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_billing\_es.txt

[Open the file](output/templates/ack_billing_es.txt) · text, 1 KB

```
Hola:

Recibimos su mensaje. El departamento de cobros (Billing) lo va a revisar y le contestaremos en español dentro de diez días hábiles.

Sabemos que es mucho esperar cuando se trata de dinero. Billing ha recibido mucho correo por el sitio nuevo y cada cuenta se revisa a mano. No tiene que volver a escribir.

¿Nos escribe desde un correo que no está en su cuenta? Conteste con el nombre del titular para que podamos encontrarla.

Si su día de cobro llega antes y eso es un problema, llame al 214-555-0140, de lunes a viernes de 9:00 a 5:30.

{{notice.es}}

Este es un aviso automático para que sepa que recibimos su mensaje.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_billing\_plain.html

[Open the file](output/templates/ack_billing_plain.html) · web page, 4 KB

```
Billing has your message 

 Billing will write back within ten business days.

 Billing has your message

 Hi there,

 We have your message. Billing will check it and write back to you within  ten business days .

 We know that’s a long wait when it’s about money. The new site has brought Billing a lot of mail, and each account is checked by hand. You don’t need to write again.

 Writing from an address that isn’t on your account? Reply with the account holder’s name so we can find you.

 If your bill day comes first and that’s a problem, call  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_billing\_plain.txt

[Open the file](output/templates/ack_billing_plain.txt) · text, 1 KB

```
Hi there,

We have your message. Billing will check it and write back to you within ten business days.

We know that’s a long wait when it’s about money. The new site has brought Billing a lot of mail, and each account is checked by hand. You don’t need to write again.

Writing from an address that isn’t on your account? Reply with the account holder’s name so we can find you.

If your bill day comes first and that’s a problem, call 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_care.html

[Open the file](output/templates/ack_care.html) · web page, 3 KB

```
We have your message 

 Someone will write back within three business days.

 We have your message

 Hi {{customer.first_name|there}},

 We have your message. Someone at Customer Care will read it and write back to you within  three business days .

 That’s longer than usual. We have a lot of mail since we moved to the new site, and we want to read each one properly. You don’t need to write again.

 Can’t wait? Call Customer Care at  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_care.txt

[Open the file](output/templates/ack_care.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

We have your message. Someone at Customer Care will read it and write back to you within three business days.

That’s longer than usual. We have a lot of mail since we moved to the new site, and we want to read each one properly. You don’t need to write again.

Can’t wait? Call Customer Care at 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_care\_es.html

[Open the file](output/templates/ack_care_es.html) · web page, 3 KB

```
Recibimos su mensaje 

 Le contestaremos en español dentro de tres días hábiles.

 Recibimos su mensaje

 Hola:

 Recibimos su mensaje. Una persona de Customer Care lo va a leer y le contestará en español dentro de  tres días hábiles .

 Es más de lo normal. Nos ha llegado mucho correo desde que cambiamos al sitio nuevo y queremos leer cada mensaje con calma. No tiene que volver a escribir.

 ¿No puede esperar? Llame a Customer Care al  214-555-0140 , de lunes a viernes de 9:00 a 5:30.

 {{notice.es}}

 Este es un aviso automático para que sepa que recibimos su mensaje.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_care\_es.txt

[Open the file](output/templates/ack_care_es.txt) · text, 1 KB

```
Hola:

Recibimos su mensaje. Una persona de Customer Care lo va a leer y le contestará en español dentro de tres días hábiles.

Es más de lo normal. Nos ha llegado mucho correo desde que cambiamos al sitio nuevo y queremos leer cada mensaje con calma. No tiene que volver a escribir.

¿No puede esperar? Llame a Customer Care al 214-555-0140, de lunes a viernes de 9:00 a 5:30.

{{notice.es}}

Este es un aviso automático para que sepa que recibimos su mensaje.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_care\_plain.html

[Open the file](output/templates/ack_care_plain.html) · web page, 3 KB

```
We have your message 

 Someone will write back within three business days.

 We have your message

 Hi there,

 We have your message. Someone at Customer Care will read it and write back to you within  three business days .

 That’s longer than usual. We have a lot of mail since we moved to the new site, and we want to read each one properly. You don’t need to write again.

 Can’t wait? Call Customer Care at  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_care\_plain.txt

[Open the file](output/templates/ack_care_plain.txt) · text, 1 KB

```
Hi there,

We have your message. Someone at Customer Care will read it and write back to you within three business days.

That’s longer than usual. We have a lot of mail since we moved to the new site, and we want to read each one properly. You don’t need to write again.

Can’t wait? Call Customer Care at 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_gentle.html

[Open the file](output/templates/ack_gentle.html) · web page, 3 KB

```
We have your message 

 One of us will write back to you personally.

 We have your message

 Hello,

 Thank you for telling us. We are so sorry.

 One of us will read your message and write back to you personally within  three business days . You don’t need to come to a store or send us anything before then.

 If you would rather talk, call Customer Care at  214-555-0140 , Monday to Friday, 9:00 to 5:30, except holidays.

 This first note is automatic. The next one will come from a person.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_gentle.txt

[Open the file](output/templates/ack_gentle.txt) · text, 1 KB

```
Hello,

Thank you for telling us. We are so sorry.

One of us will read your message and write back to you personally within three business days. You don’t need to come to a store or send us anything before then.

If you would rather talk, call Customer Care at 214-555-0140, Monday to Friday, 9:00 to 5:30, except holidays.

This first note is automatic. The next one will come from a person.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_gentle\_es.html

[Open the file](output/templates/ack_gentle_es.html) · web page, 3 KB

```
Recibimos su mensaje 

 Uno de nosotros le contestará personalmente.

 Recibimos su mensaje

 Hola:

 Gracias por avisarnos. Lo sentimos mucho.

 Uno de nosotros va a leer su mensaje y le contestará personalmente, en español, dentro de  tres días hábiles . No tiene que ir a una tienda ni mandarnos nada antes.

 Si prefiere hablar con alguien, llame a Customer Care al  214-555-0140 , de lunes a viernes de 9:00 a 5:30, excepto días festivos.

 Este primer aviso es automático. El próximo se lo escribirá una persona.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_gentle\_es.txt

[Open the file](output/templates/ack_gentle_es.txt) · text, 1 KB

```
Hola:

Gracias por avisarnos. Lo sentimos mucho.

Uno de nosotros va a leer su mensaje y le contestará personalmente, en español, dentro de tres días hábiles. No tiene que ir a una tienda ni mandarnos nada antes.

Si prefiere hablar con alguien, llame a Customer Care al 214-555-0140, de lunes a viernes de 9:00 a 5:30, excepto días festivos.

Este primer aviso es automático. El próximo se lo escribirá una persona.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_one\_day.html

[Open the file](output/templates/ack_one_day.html) · web page, 3 KB

```
We have your message 

 Someone will write back within one business day.

 We have your message

 Hi there,

 We have your message. The person who handles this will read it and write back to you within  one business day . You don’t need to write again.

 Can’t wait? Call Customer Care at  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_one\_day.txt

[Open the file](output/templates/ack_one_day.txt) · text, 1 KB

```
Hi there,

We have your message. The person who handles this will read it and write back to you within one business day. You don’t need to write again.

Can’t wait? Call Customer Care at 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_repair.html

[Open the file](output/templates/ack_repair.html) · web page, 3 KB

```
The repair shop has your message 

 Someone from the shop will write back within one business day.

 The repair shop has your message

 Hi {{customer.first_name|there}},

 We have your message. Someone from the repair shop will write back to you within  one business day . You don’t need to write again.

 Need the instrument by a certain day? Please call now instead of waiting for our email:  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_repair.txt

[Open the file](output/templates/ack_repair.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

We have your message. Someone from the repair shop will write back to you within one business day. You don’t need to write again.

Need the instrument by a certain day? Please call now instead of waiting for our email: 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_step\_up.html

[Open the file](output/templates/ack_step_up.html) · web page, 4 KB

```
We have your message about a step-up horn 

 Someone will write back within three business days.

 We have your message

 Hi {{customer.first_name|there}},

 We have your message. Someone at Customer Care will write back within  three business days  about what we have and how to try a few.

 In the meantime,  step-up horns  are 15% off through February 14.

    See step-up horns  
 
 Can’t wait? Call Customer Care at  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_step\_up.txt

[Open the file](output/templates/ack_step_up.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

We have your message. Someone at Customer Care will write back within three business days about what we have and how to try a few.

In the meantime, step-up horns (https://www.harwoodbandandorchestra.com/stepup) are 15% off through February 14.

See step-up horns: https://www.harwoodbandandorchestra.com/stepup

Can’t wait? Call Customer Care at 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_theft.html

[Open the file](output/templates/ack_theft.html) · web page, 4 KB

```
We have your message about the theft 

 Send us the police report within 10 days. Customer Care will write back.

 We have your message

 Hi there,

 We’re sorry this happened. Customer Care has your message and will write back within  three business days .

  Do this now:  send us the police report within 10 days of finding out. You can reply to this email with it. If all you have so far is a report number, send that now and the report when you get it.

  Why:  with a police report, your cost is limited to the remaining balance less 20 percent.

 Monthly charges continue until Customer Care has recorded the loss, so calling is the quickest way:  214-555-0140 , Monday to Friday, 9:00 to 5:30.

 {{notice.en}}

 This is an automatic note so you know your message got here.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_theft.txt

[Open the file](output/templates/ack_theft.txt) · text, 1 KB

```
Hi there,

We’re sorry this happened. Customer Care has your message and will write back within three business days.

Do this now: send us the police report within 10 days of finding out. You can reply to this email with it. If all you have so far is a report number, send that now and the report when you get it.

Why: with a police report, your cost is limited to the remaining balance less 20 percent.

Monthly charges continue until Customer Care has recorded the loss, so calling is the quickest way: 214-555-0140, Monday to Friday, 9:00 to 5:30.

{{notice.en}}

This is an automatic note so you know your message got here.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/ack\_theft\_es.html

[Open the file](output/templates/ack_theft_es.html) · web page, 4 KB

```
Recibimos su mensaje sobre el robo 

 Mándenos el reporte de la policía dentro de los 10 días.

 Recibimos su mensaje

 Hola:

 Sentimos mucho lo que pasó. Customer Care tiene su mensaje y le contestará en español dentro de  tres días hábiles .

  Haga esto ahora:  mándenos el reporte de la policía dentro de los 10 días después de darse cuenta del robo. Puede contestar este correo y adjuntarlo. Si por ahora solo tiene el número de reporte, mándenos ese número y el reporte cuando lo reciba.

  Por qué:  con el reporte de la policía, lo que usted paga se limita al saldo restante menos el 20 por ciento.

 Los cobros mensuales siguen hasta que Customer Care registre la pérdida, así que lo más rápido es llamar:  214-555-0140 , de lunes a viernes de 9:00 a 5:30.

 {{notice.es}}

 Este es un aviso automático para que sepa que recibimos su mensaje.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/ack\_theft\_es.txt

[Open the file](output/templates/ack_theft_es.txt) · text, 1 KB

```
Hola:

Sentimos mucho lo que pasó. Customer Care tiene su mensaje y le contestará en español dentro de tres días hábiles.

Haga esto ahora: mándenos el reporte de la policía dentro de los 10 días después de darse cuenta del robo. Puede contestar este correo y adjuntarlo. Si por ahora solo tiene el número de reporte, mándenos ese número y el reporte cuando lo reciba.

Por qué: con el reporte de la policía, lo que usted paga se limita al saldo restante menos el 20 por ciento.

Los cobros mensuales siguen hasta que Customer Care registre la pérdida, así que lo más rápido es llamar: 214-555-0140, de lunes a viernes de 9:00 a 5:30.

{{notice.es}}

Este es un aviso automático para que sepa que recibimos su mensaje.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/activate\_button.html

[Open the file](output/templates/activate_button.html) · web page, 4 KB

```
When the Activate button does nothing 

 Open the same email on a computer or a newer phone.

 The Activate button

 Hi {{customer.first_name|there}},

 Open the same email on a computer, or on a newer phone, and press Activate there. You’re not doing anything wrong.

 Then type the six-digit code from that email and choose a password. After that you can sign in at  my.harwoodbandandorchestra.com .

  Why:  the button doesn’t work on iPhones and iPads running iOS 16 or older.

  If it has been more than 48 hours,  the link has expired. On the computer or newer phone, go to the same site, choose First time here, and a new one is sent.

    Get a new activation email  
 
 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/activate\_button.txt

[Open the file](output/templates/activate_button.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Open the same email on a computer, or on a newer phone, and press Activate there. You’re not doing anything wrong.

Then type the six-digit code from that email and choose a password. After that you can sign in at https://my.harwoodbandandorchestra.com/.

Why: the button doesn’t work on iPhones and iPads running iOS 16 or older.

If it has been more than 48 hours, the link has expired. On the computer or newer phone, go to the same site, choose First time here, and a new one is sent.

Get a new activation email: https://my.harwoodbandandorchestra.com/

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/activate\_button\_es.html

[Open the file](output/templates/activate_button_es.html) · web page, 4 KB

```
Si el botón Activate no hace nada 

 Abra el mismo correo en una computadora o en un teléfono más nuevo.

 El botón Activate

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Abra el mismo correo en una computadora, o en un teléfono más nuevo, y presione Activate ahí. Usted no está haciendo nada mal.

 Después escriba el código de seis dígitos que viene en ese correo y elija una contraseña. Con eso ya puede entrar en  my.harwoodbandandorchestra.com .

  Por qué:  el botón no funciona en iPhones y iPads con iOS 16 o anterior.

  Si ya pasaron más de 48 horas,  el enlace venció. En la computadora o el teléfono más nuevo, vaya al mismo sitio, elija First time here y le llegará uno nuevo.

    Pedir otro correo  
 
 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/activate\_button\_es.txt

[Open the file](output/templates/activate_button_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Abra el mismo correo en una computadora, o en un teléfono más nuevo, y presione Activate ahí. Usted no está haciendo nada mal.

Después escriba el código de seis dígitos que viene en ese correo y elija una contraseña. Con eso ya puede entrar en https://my.harwoodbandandorchestra.com/.

Por qué: el botón no funciona en iPhones y iPads con iOS 16 o anterior.

Si ya pasaron más de 48 horas, el enlace venció. En la computadora o el teléfono más nuevo, vaya al mismo sitio, elija First time here y le llegará uno nuevo.

Pedir otro correo: https://my.harwoodbandandorchestra.com/

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/activation.html

[Open the file](output/templates/activation.html) · web page, 5 KB

```
How to get a new activation email 

 Choose First time here again and a new one is sent.

 Getting your activation email

 Hi {{customer.first_name|there}},

 You can send yourself a new activation email any time.

  Look in your spam or junk folder first. The email comes from noreply@harwoodbandandorchestra.com, subject “Activate your Harwood account”.
 If it isn’t there, or the link has expired, go to  my.harwoodbandandorchestra.com  and choose  First time here  again.
 Type the email address on your rental account. The new email usually comes inside 10 minutes.
 Press Activate, type the six-digit code from that same email, and choose a password.
 
    Send me a new email  
 
  Why links stop working:  each one is good for 48 hours. Use the newest email, because the code and the link go together.

  Why an email may not come:  it only goes to the address on the rental account. The page doesn’t tell you if you typed a different one. If you have another address we might have on file, try that.

  Can’t get into that address any more?  The account holder can call us at  214-555-0140 , Monday to Friday, 9:00 to 5:30, or come to any store with photo ID, and we’ll change it.

 {{notice.en}}

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/activation.txt

[Open the file](output/templates/activation.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

You can send yourself a new activation email any time.

1. Look in your spam or junk folder first. The email comes from noreply@harwoodbandandorchestra.com, subject “Activate your Harwood account”.
2. If it isn’t there, or the link has expired, go to https://my.harwoodbandandorchestra.com/ and choose First time here again.
3. Type the email address on your rental account. The new email usually comes inside 10 minutes.
4. Press Activate, type the six-digit code from that same email, and choose a password.

Send me a new email: https://my.harwoodbandandorchestra.com/

Why links stop working: each one is good for 48 hours. Use the newest email, because the code and the link go together.

Why an email may not come: it only goes to the address on the rental account. The page doesn’t tell you if you typed a different one. If you have another address we might have on file, try that.

Can’t get into that address any more? The account holder can call us at 214-555-0140, Monday to Friday, 9:00 to 5:30, or come to any store with photo ID, and we’ll change it.

{{notice.en}}

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/activation\_es.html

[Open the file](output/templates/activation_es.html) · web page, 5 KB

```
Cómo recibir otro correo de activación 

 Elija First time here otra vez y le llegará uno nuevo.

 Su correo de activación

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Usted puede pedir otro correo de activación cuando quiera.

  Primero revise la carpeta de spam o correo no deseado. El correo viene de noreply@harwoodbandandorchestra.com con el asunto “Activate your Harwood account”.
 Si no está ahí, o si el enlace ya venció, vaya a  my.harwoodbandandorchestra.com  y elija  First time here  otra vez.
 Escriba el correo electrónico que está en su cuenta de renta. El correo nuevo casi siempre llega en menos de 10 minutos.
 Presione Activate, escriba el código de seis dígitos que viene en ese mismo correo y elija una contraseña.
 
    Pedir otro correo  
 
  Por qué vence el enlace:  cada uno sirve por 48 horas. Use siempre el correo más reciente, porque el código y el enlace van juntos.

  Por qué a veces no llega:  solo se manda al correo que está en la cuenta de renta. La página no avisa si escribió otro. Si tiene otra dirección que pueda estar en la cuenta, pruebe con esa.

  ¿Ya no tiene acceso a ese correo?  El titular puede llamar al  214-555-0140 , de lunes a viernes de 9:00 a 5:30, o ir a cualquier tienda con identificación con foto, y lo cambiamos.

 {{notice.es}}

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/activation\_es.txt

[Open the file](output/templates/activation_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Usted puede pedir otro correo de activación cuando quiera.

1. Primero revise la carpeta de spam o correo no deseado. El correo viene de noreply@harwoodbandandorchestra.com con el asunto “Activate your Harwood account”.
2. Si no está ahí, o si el enlace ya venció, vaya a https://my.harwoodbandandorchestra.com/ y elija First time here otra vez.
3. Escriba el correo electrónico que está en su cuenta de renta. El correo nuevo casi siempre llega en menos de 10 minutos.
4. Presione Activate, escriba el código de seis dígitos que viene en ese mismo correo y elija una contraseña.

Pedir otro correo: https://my.harwoodbandandorchestra.com/

Por qué vence el enlace: cada uno sirve por 48 horas. Use siempre el correo más reciente, porque el código y el enlace van juntos.

Por qué a veces no llega: solo se manda al correo que está en la cuenta de renta. La página no avisa si escribió otro. Si tiene otra dirección que pueda estar en la cuenta, pruebe con esa.

¿Ya no tiene acceso a ese correo? El titular puede llamar al 214-555-0140, de lunes a viernes de 9:00 a 5:30, o ir a cualquier tienda con identificación con foto, y lo cambiamos.

{{notice.es}}

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/buy.html

[Open the file](output/templates/buy.html) · web page, 5 KB

```
How to buy your instrument 

 Your price is on the Buy my instrument page, and the rent you’ve paid counts.

 Buying your instrument

 Hi {{customer.first_name|there}},

 Sign in and open the  Buy my instrument  page. It shows what is left to pay on yours, and you can buy it right there. You can also buy at any of our stores.

    See my price  
 
 How the price works

  All the rent you’ve paid counts toward the price, up to the full price. Care Plan charges and tax don’t count.
 If you buy before your rent covers the full price, we take 20 percent off what is left.
 Sales tax is added to what you pay.
 
 The account holder can buy at any time. We mail a letter of ownership within 10 working days of payment.

  First time on the new site?  Old passwords don’t work there. Choose First time here at  my.harwoodbandandorchestra.com  and follow the steps. It takes one email and a six-digit code.

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/buy.txt

[Open the file](output/templates/buy.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Sign in and open the Buy my instrument (https://my.harwoodbandandorchestra.com/buy) page. It shows what is left to pay on yours, and you can buy it right there. You can also buy at any of our stores.

See my price: https://my.harwoodbandandorchestra.com/buy

HOW THE PRICE WORKS

- All the rent you’ve paid counts toward the price, up to the full price. Care Plan charges and tax don’t count.
- If you buy before your rent covers the full price, we take 20 percent off what is left.
- Sales tax is added to what you pay.

The account holder can buy at any time. We mail a letter of ownership within 10 working days of payment.

First time on the new site? Old passwords don’t work there. Choose First time here at https://my.harwoodbandandorchestra.com/ and follow the steps. It takes one email and a six-digit code.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/buy\_es.html

[Open the file](output/templates/buy_es.html) · web page, 5 KB

```
Cómo comprar su instrumento 

 Su precio está en la página Buy my instrument, y la renta que ha pagado cuenta.

 Comprar su instrumento

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Entre a su cuenta y abra la página  Buy my instrument , “comprar mi instrumento”. Ahí ve cuánto le falta por pagar y lo puede comprar en ese momento. También lo puede comprar en cualquiera de nuestras tiendas.

    Ver mi precio  
 
 Cómo se calcula el precio

  Toda la renta que ha pagado cuenta para la compra, hasta el precio completo. El Care Plan y los impuestos no cuentan.
 Si compra antes de que su renta cubra el precio completo, le descontamos el 20 por ciento de lo que falta.
 Al pago se le suma el impuesto de venta.
 
 El titular de la cuenta puede comprar cuando quiera. Le mandamos por correo postal una carta de propiedad dentro de 10 días hábiles después del pago.

  ¿Es la primera vez que entra al sitio nuevo?  La contraseña de antes no sirve. En  my.harwoodbandandorchestra.com  elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/buy\_es.txt

[Open the file](output/templates/buy_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Entre a su cuenta y abra la página Buy my instrument (https://my.harwoodbandandorchestra.com/buy), “comprar mi instrumento”. Ahí ve cuánto le falta por pagar y lo puede comprar en ese momento. También lo puede comprar en cualquiera de nuestras tiendas.

Ver mi precio: https://my.harwoodbandandorchestra.com/buy

CÓMO SE CALCULA EL PRECIO

- Toda la renta que ha pagado cuenta para la compra, hasta el precio completo. El Care Plan y los impuestos no cuentan.
- Si compra antes de que su renta cubra el precio completo, le descontamos el 20 por ciento de lo que falta.
- Al pago se le suma el impuesto de venta.

El titular de la cuenta puede comprar cuando quiera. Le mandamos por correo postal una carta de propiedad dentro de 10 días hábiles después del pago.

¿Es la primera vez que entra al sitio nuevo? La contraseña de antes no sirve. En https://my.harwoodbandandorchestra.com/ elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/card.html

[Open the file](output/templates/card.html) · web page, 5 KB

```
How to change the card on your account 

 Open Payments in your account, or bring the card to any store.

 Changing your card

 Hi {{customer.first_name|there}},

 Sign in and open  Payments . Add the new card there. Autopay takes your monthly charge from the card in your account, so do it before your bill day.

    Change my card  
 
  Rather do it in person?  Bring the card to any of our  five stores  and we’ll change it with you.

  Don’t see a card there at all?  Some saved cards didn’t come across when we moved to the new site on January 5. Add it again and you’re set.

 Please never send a card number by email.

  First time on the new site?  Old passwords don’t work there. Choose First time here at  my.harwoodbandandorchestra.com  and follow the steps. It takes one email and a six-digit code.

 {{notice.en}}

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/card.txt

[Open the file](output/templates/card.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Sign in and open Payments (https://my.harwoodbandandorchestra.com/payments). Add the new card there. Autopay takes your monthly charge from the card in your account, so do it before your bill day.

Change my card: https://my.harwoodbandandorchestra.com/payments

Rather do it in person? Bring the card to any of our five stores (https://www.harwoodbandandorchestra.com/stores) and we’ll change it with you.

Don’t see a card there at all? Some saved cards didn’t come across when we moved to the new site on January 5. Add it again and you’re set.

Please never send a card number by email.

First time on the new site? Old passwords don’t work there. Choose First time here at https://my.harwoodbandandorchestra.com/ and follow the steps. It takes one email and a six-digit code.

{{notice.en}}

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/card\_es.html

[Open the file](output/templates/card_es.html) · web page, 5 KB

```
Cómo cambiar la tarjeta de su cuenta 

 Abra Payments en su cuenta, o lleve la tarjeta a cualquier tienda.

 Cambiar su tarjeta

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Entre a su cuenta y abra  Payments , “pagos”. Agregue ahí la tarjeta nueva. El pago automático se cobra a la tarjeta que está en su cuenta, así que hágalo antes de su día de cobro.

    Cambiar mi tarjeta  
 
  ¿Prefiere hacerlo en persona?  Lleve la tarjeta a cualquiera de nuestras  cinco tiendas  y la cambiamos con usted.

  ¿No ve ninguna tarjeta?  Algunas tarjetas guardadas no se pasaron al sitio nuevo el 5 de enero. Agréguela otra vez y listo.

 Por favor nunca mande un número de tarjeta por correo electrónico.

  ¿Es la primera vez que entra al sitio nuevo?  La contraseña de antes no sirve. En  my.harwoodbandandorchestra.com  elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

 {{notice.es}}

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/card\_es.txt

[Open the file](output/templates/card_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Entre a su cuenta y abra Payments (https://my.harwoodbandandorchestra.com/payments), “pagos”. Agregue ahí la tarjeta nueva. El pago automático se cobra a la tarjeta que está en su cuenta, así que hágalo antes de su día de cobro.

Cambiar mi tarjeta: https://my.harwoodbandandorchestra.com/payments

¿Prefiere hacerlo en persona? Lleve la tarjeta a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores) y la cambiamos con usted.

¿No ve ninguna tarjeta? Algunas tarjetas guardadas no se pasaron al sitio nuevo el 5 de enero. Agréguela otra vez y listo.

Por favor nunca mande un número de tarjeta por correo electrónico.

¿Es la primera vez que entra al sitio nuevo? La contraseña de antes no sirve. En https://my.harwoodbandandorchestra.com/ elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

{{notice.es}}

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/card\_number.html

[Open the file](output/templates/card_number.html) · web page, 4 KB

```
Please don’t email card numbers 

 Bring the card to any store, or add it under Payments.

 About your new card

 Hello,

 We can’t put a card on an account from an email. Here are the two safe ways to do it:

   At a store:  bring the card to any of our  five stores . We’ll add it with you, no computer needed.
  Online:  sign in and add it under  Payments .
 
 Please delete the email you sent, so the number isn’t sitting in your Sent folder.

  Why:  email isn’t a safe place for a card number. Please never send one to us that way.

 Want help? Call  214-555-0140 , Monday to Friday, 9:00 to 5:30. Please don’t leave the card number in a message.

 {{notice.en}}

 This is an automatic reply. One of us will also look at your message.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/card\_number.txt

[Open the file](output/templates/card_number.txt) · text, 1 KB

```
Hello,

We can’t put a card on an account from an email. Here are the two safe ways to do it:

- At a store: bring the card to any of our five stores (https://www.harwoodbandandorchestra.com/stores). We’ll add it with you, no computer needed.
- Online: sign in and add it under Payments (https://my.harwoodbandandorchestra.com/payments).

Please delete the email you sent, so the number isn’t sitting in your Sent folder.

Why: email isn’t a safe place for a card number. Please never send one to us that way.

Want help? Call 214-555-0140, Monday to Friday, 9:00 to 5:30. Please don’t leave the card number in a message.

{{notice.en}}

This is an automatic reply. One of us will also look at your message.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/card\_number\_es.html

[Open the file](output/templates/card_number_es.html) · web page, 4 KB

```
Por favor no mande números de tarjeta por correo 

 Lleve la tarjeta a cualquier tienda, o agréguela en Payments.

 Sobre su tarjeta nueva

 Hola:

 No podemos poner una tarjeta en una cuenta desde un correo electrónico. Hay dos formas seguras de hacerlo:

   En una tienda:  lleve la tarjeta a cualquiera de nuestras  cinco tiendas . La agregamos con usted, sin computadora.
  En línea:  entre a su cuenta y agréguela en  Payments .
 
 Por favor borre el correo que nos mandó, para que el número no se quede en su carpeta de enviados.

  Por qué:  el correo electrónico no es un lugar seguro para un número de tarjeta. Por favor nunca nos mande uno así.

 ¿Necesita ayuda? Llame al  214-555-0140 , de lunes a viernes de 9:00 a 5:30. Por favor no deje el número de la tarjeta en un mensaje.

 {{notice.es}}

 Esta es una respuesta automática. Uno de nosotros también verá su mensaje.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/card\_number\_es.txt

[Open the file](output/templates/card_number_es.txt) · text, 1 KB

```
Hola:

No podemos poner una tarjeta en una cuenta desde un correo electrónico. Hay dos formas seguras de hacerlo:

- En una tienda: lleve la tarjeta a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores). La agregamos con usted, sin computadora.
- En línea: entre a su cuenta y agréguela en Payments (https://my.harwoodbandandorchestra.com/payments).

Por favor borre el correo que nos mandó, para que el número no se quede en su carpeta de enviados.

Por qué: el correo electrónico no es un lugar seguro para un número de tarjeta. Por favor nunca nos mande uno así.

¿Necesita ayuda? Llame al 214-555-0140, de lunes a viernes de 9:00 a 5:30. Por favor no deje el número de la tarjeta en un mensaje.

{{notice.es}}

Esta es una respuesta automática. Uno de nosotros también verá su mensaje.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/email\_change.html

[Open the file](output/templates/email_change.html) · web page, 4 KB

```
Changing the email address on your account 

 The account holder can call us or come to a store with photo ID.

 Changing your email address

 Hi {{customer.first_name|there}},

 We can change it for you by phone or in a store. Either way is fine.

   By phone:  the account holder calls  214-555-0140 , Monday to Friday, 9:00 to 5:30. We’ll ask a few questions first.
  In a store:  the account holder comes to any of our  five stores  with photo ID.
 
 Once it’s changed, go to  my.harwoodbandandorchestra.com , choose First time here, and enter the new address. The activation email will go there.

  Why we can’t do it by email:  the sign-in link and code only go to the address on the account. Checking with you first keeps other people out of it.

 {{notice.en}}

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/email\_change.txt

[Open the file](output/templates/email_change.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

We can change it for you by phone or in a store. Either way is fine.

- By phone: the account holder calls 214-555-0140, Monday to Friday, 9:00 to 5:30. We’ll ask a few questions first.
- In a store: the account holder comes to any of our five stores (https://www.harwoodbandandorchestra.com/stores) with photo ID.

Once it’s changed, go to https://my.harwoodbandandorchestra.com/, choose First time here, and enter the new address. The activation email will go there.

Why we can’t do it by email: the sign-in link and code only go to the address on the account. Checking with you first keeps other people out of it.

{{notice.en}}

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/email\_change\_es.html

[Open the file](output/templates/email_change_es.html) · web page, 4 KB

```
Cómo cambiar el correo de su cuenta 

 El titular puede llamar o ir a una tienda con identificación con foto.

 Cambiar su correo electrónico

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Lo podemos cambiar por teléfono o en una tienda. Como le quede mejor.

   Por teléfono:  el titular de la cuenta llama al  214-555-0140 , de lunes a viernes de 9:00 a 5:30. Primero le haremos unas preguntas.
  En una tienda:  el titular va a cualquiera de nuestras  cinco tiendas  con identificación con foto.
 
 Cuando ya esté cambiado, vaya a  my.harwoodbandandorchestra.com , elija First time here y escriba el correo nuevo. Ahí le llegará el correo de activación.

  Por qué no lo hacemos por correo:  el enlace y el código para entrar solo se mandan al correo que está en la cuenta. Confirmar primero con usted evita que entre otra persona.

 {{notice.es}}

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/email\_change\_es.txt

[Open the file](output/templates/email_change_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Lo podemos cambiar por teléfono o en una tienda. Como le quede mejor.

- Por teléfono: el titular de la cuenta llama al 214-555-0140, de lunes a viernes de 9:00 a 5:30. Primero le haremos unas preguntas.
- En una tienda: el titular va a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores) con identificación con foto.

Cuando ya esté cambiado, vaya a https://my.harwoodbandandorchestra.com/, elija First time here y escriba el correo nuevo. Ahí le llegará el correo de activación.

Por qué no lo hacemos por correo: el enlace y el código para entrar solo se mandan al correo que está en la cuenta. Confirmar primero con usted evita que entre otra persona.

{{notice.es}}

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/login.html

[Open the file](output/templates/login.html) · web page, 6 KB

```
How to sign in to your Harwood account 

 Choose First time here and use the email address on your rental account.

 Signing in to the new site

 Hi {{customer.first_name|there}},

 You need to activate your account once. After that you’re set. There is no new account to create.

  Go to  my.harwoodbandandorchestra.com  and choose  First time here .
 Enter the email address on your rental account.
 Open the email from noreply@harwoodbandandorchestra.com, subject “Activate your Harwood account”. It usually comes inside 10 minutes. Check your spam folder too.
 Press Activate, type the six-digit code from that same email on the next page, and choose a password.
 
    Sign in for the first time  
 
  Why:  we moved every family account to a new site on January 5. Your rental, payments and bill day came across. Passwords did not, so the old one won’t work. Once you’re in, you can see your bill day, payments and statements there.

 If you get stuck

  The link is good for 48 hours. After that, choose First time here again and a new one is sent.
 Activate button does nothing on an older iPhone or iPad (iOS 16 or older)? Open the same email on a computer or a newer phone.
 Using a screen reader, or a keyboard with no mouse? The code page has a fault. Call  214-555-0140 , extension 118, Monday to Friday, 9:00 to 4:00, and Walter can activate your account for you.
 Can’t get into the email address on your account any more? The account holder can call us at  214-555-0140 , Monday to Friday, 9:00 to 5:30, or come to any store with photo ID, and we’ll change it.
 Ordering for a school? Stay on  orders.harwoodbandandorchestra.com  with the password you already have.
 
 {{notice.en}}

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/login.txt

[Open the file](output/templates/login.txt) · text, 2 KB

```
Hi {{customer.first_name|there}},

You need to activate your account once. After that you’re set. There is no new account to create.

1. Go to https://my.harwoodbandandorchestra.com/ and choose First time here.
2. Enter the email address on your rental account.
3. Open the email from noreply@harwoodbandandorchestra.com, subject “Activate your Harwood account”. It usually comes inside 10 minutes. Check your spam folder too.
4. Press Activate, type the six-digit code from that same email on the next page, and choose a password.

Sign in for the first time: https://my.harwoodbandandorchestra.com/

Why: we moved every family account to a new site on January 5. Your rental, payments and bill day came across. Passwords did not, so the old one won’t work. Once you’re in, you can see your bill day, payments and statements there.

IF YOU GET STUCK

- The link is good for 48 hours. After that, choose First time here again and a new one is sent.
- Activate button does nothing on an older iPhone or iPad (iOS 16 or older)? Open the same email on a computer or a newer phone.
- Using a screen reader, or a keyboard with no mouse? The code page has a fault. Call 214-555-0140, extension 118, Monday to Friday, 9:00 to 4:00, and Walter can activate your account for you.
- Can’t get into the email address on your account any more? The account holder can call us at 214-555-0140, Monday to Friday, 9:00 to 5:30, or come to any store with photo ID, and we’ll change it.
- Ordering for a school? Stay on https://orders.harwoodbandandorchestra.com/ with the password you already have.

{{notice.en}}

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/login\_es.html

[Open the file](output/templates/login_es.html) · web page, 6 KB

```
Cómo entrar a su cuenta de Harwood 

 Elija First time here y use el correo que está en su cuenta de renta.

 Cómo entrar al sitio nuevo

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Tiene que activar su cuenta una sola vez. Después ya puede entrar como siempre. No hay que crear una cuenta nueva.

  Vaya a  my.harwoodbandandorchestra.com  y elija  First time here  (primera vez aquí).
 Escriba el correo electrónico que está en su cuenta de renta.
 Abra el correo de noreply@harwoodbandandorchestra.com con el asunto “Activate your Harwood account”. Casi siempre llega en menos de 10 minutos. Revise también la carpeta de spam.
 Presione Activate, escriba en la página siguiente el código de seis dígitos que viene en ese mismo correo y elija una contraseña.
 
    Entrar por primera vez  
 
  Por qué:  el 5 de enero pasamos todas las cuentas de familias a un sitio nuevo. Su renta, sus pagos y su día de cobro ya están ahí. Las contraseñas no se pasaron, por eso la de antes no sirve.

 Si tiene problemas

  El enlace sirve por 48 horas. Después, elija First time here otra vez y le llegará uno nuevo.
 ¿El botón Activate no hace nada en un iPhone o iPad con iOS 16 o anterior? Abra el mismo correo en una computadora o en un teléfono más nuevo.
 ¿Usa un lector de pantalla, o solo el teclado sin ratón? La página del código tiene una falla. Llame al  214-555-0140 , extensión 118, de lunes a viernes de 9:00 a 4:00, y Walter puede activar su cuenta por teléfono.
 ¿Ya no tiene acceso al correo que está en su cuenta? El titular puede llamar al  214-555-0140 , de lunes a viernes de 9:00 a 5:30, o ir a cualquier tienda con identificación con foto, y lo cambiamos.
 
 {{notice.es}}

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/login\_es.txt

[Open the file](output/templates/login_es.txt) · text, 2 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Tiene que activar su cuenta una sola vez. Después ya puede entrar como siempre. No hay que crear una cuenta nueva.

1. Vaya a https://my.harwoodbandandorchestra.com/ y elija First time here (primera vez aquí).
2. Escriba el correo electrónico que está en su cuenta de renta.
3. Abra el correo de noreply@harwoodbandandorchestra.com con el asunto “Activate your Harwood account”. Casi siempre llega en menos de 10 minutos. Revise también la carpeta de spam.
4. Presione Activate, escriba en la página siguiente el código de seis dígitos que viene en ese mismo correo y elija una contraseña.

Entrar por primera vez: https://my.harwoodbandandorchestra.com/

Por qué: el 5 de enero pasamos todas las cuentas de familias a un sitio nuevo. Su renta, sus pagos y su día de cobro ya están ahí. Las contraseñas no se pasaron, por eso la de antes no sirve.

SI TIENE PROBLEMAS

- El enlace sirve por 48 horas. Después, elija First time here otra vez y le llegará uno nuevo.
- ¿El botón Activate no hace nada en un iPhone o iPad con iOS 16 o anterior? Abra el mismo correo en una computadora o en un teléfono más nuevo.
- ¿Usa un lector de pantalla, o solo el teclado sin ratón? La página del código tiene una falla. Llame al 214-555-0140, extensión 118, de lunes a viernes de 9:00 a 4:00, y Walter puede activar su cuenta por teléfono.
- ¿Ya no tiene acceso al correo que está en su cuenta? El titular puede llamar al 214-555-0140, de lunes a viernes de 9:00 a 5:30, o ir a cualquier tienda con identificación con foto, y lo cambiamos.

{{notice.es}}

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/repair.html

[Open the file](output/templates/repair.html) · web page, 6 KB

```
How to get your instrument repaired 

 Any of our five stores, or from school with a repair tag.

 Getting your instrument repaired

 Hi {{customer.first_name|there}},

 Bring the instrument to any of our  five stores . Please don’t try to fix it at home.

    See stores and hours  
 
 {{notice.en}}

 Sending it in from school

 You can do this if your school is on our  pick-up list . Print a repair tag at  my.harwoodbandandorchestra.com/repairs  and tie it to the case. Leave it in the band or orchestra hall by 8:30 a.m. on your school’s pick-up day. Pick-up has ended at Esperanza Elementary, Harmon Creek MS and Larkspur Elementary, so please use a store if that’s your school.

 What it costs

   With the Care Plan:  we repair damage from normal use and from accidents at no charge.
  Without it:  the shop gives you a written estimate and does nothing until you approve it.
  Not covered by the Care Plan:  things that wear out, like reeds, strings, valve oil, rosin and drum heads.
 
 How long it takes

 Most repairs take 5 to 7 working days from the day the shop has it. If yours will take longer than 5 working days, ask for a loaner of the same kind. Loaners are free while stock lasts.

 Need it by a certain day? Call  214-555-0140 , Monday to Friday, 9:00 to 5:30, before you bring it in.

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/repair.txt

[Open the file](output/templates/repair.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Bring the instrument to any of our five stores (https://www.harwoodbandandorchestra.com/stores). Please don’t try to fix it at home.

See stores and hours: https://www.harwoodbandandorchestra.com/stores

{{notice.en}}

SENDING IT IN FROM SCHOOL

You can do this if your school is on our pick-up list (https://www.harwoodbandandorchestra.com/routes). Print a repair tag at https://my.harwoodbandandorchestra.com/repairs and tie it to the case. Leave it in the band or orchestra hall by 8:30 a.m. on your school’s pick-up day. Pick-up has ended at Esperanza Elementary, Harmon Creek MS and Larkspur Elementary, so please use a store if that’s your school.

WHAT IT COSTS

- With the Care Plan: we repair damage from normal use and from accidents at no charge.
- Without it: the shop gives you a written estimate and does nothing until you approve it.
- Not covered by the Care Plan: things that wear out, like reeds, strings, valve oil, rosin and drum heads.

HOW LONG IT TAKES

Most repairs take 5 to 7 working days from the day the shop has it. If yours will take longer than 5 working days, ask for a loaner of the same kind. Loaners are free while stock lasts.

Need it by a certain day? Call 214-555-0140, Monday to Friday, 9:00 to 5:30, before you bring it in.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/repair\_es.html

[Open the file](output/templates/repair_es.html) · web page, 6 KB

```
Cómo reparar su instrumento 

 Cualquiera de las cinco tiendas, o desde la escuela con una etiqueta de reparación.

 Reparar su instrumento

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Lleve el instrumento a cualquiera de nuestras  cinco tiendas . Por favor no trate de arreglarlo en casa.

    Ver tiendas y horarios  
 
 {{notice.es}}

 Si lo quiere mandar desde la escuela

 Se puede si su escuela está en nuestra  lista de escuelas . Imprima una etiqueta de reparación en  my.harwoodbandandorchestra.com/repairs  y amárrela al estuche. Déjelo en el salón de banda u orquesta antes de las 8:30 a.m. del día que pasamos por su escuela. Ya no recogemos en Esperanza Elementary, Harmon Creek MS ni Larkspur Elementary. Si esa es su escuela, vaya a una tienda.

 Cuánto cuesta

   Con el Care Plan:  reparamos sin costo los daños por uso normal y por accidentes.
  Sin el Care Plan:  el taller le da un presupuesto por escrito y no hace nada hasta que usted lo apruebe.
  El Care Plan no cubre  lo que se gasta con el uso: cañas, cuerdas, aceite para válvulas, brea y parches de tambor.
 
 Cuánto tarda

 La mayoría de las reparaciones tardan de 5 a 7 días hábiles desde que el taller lo recibe. Si la suya va a tardar más de 5 días hábiles, pida un instrumento prestado del mismo tipo. Es gratis mientras haya disponibles.

 ¿Lo necesita para una fecha fija? Llame al  214-555-0140 , de lunes a viernes de 9:00 a 5:30, antes de traerlo.

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/repair\_es.txt

[Open the file](output/templates/repair_es.txt) · text, 2 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Lleve el instrumento a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores). Por favor no trate de arreglarlo en casa.

Ver tiendas y horarios: https://www.harwoodbandandorchestra.com/stores

{{notice.es}}

SI LO QUIERE MANDAR DESDE LA ESCUELA

Se puede si su escuela está en nuestra lista de escuelas (https://www.harwoodbandandorchestra.com/routes). Imprima una etiqueta de reparación en https://my.harwoodbandandorchestra.com/repairs y amárrela al estuche. Déjelo en el salón de banda u orquesta antes de las 8:30 a.m. del día que pasamos por su escuela. Ya no recogemos en Esperanza Elementary, Harmon Creek MS ni Larkspur Elementary. Si esa es su escuela, vaya a una tienda.

CUÁNTO CUESTA

- Con el Care Plan: reparamos sin costo los daños por uso normal y por accidentes.
- Sin el Care Plan: el taller le da un presupuesto por escrito y no hace nada hasta que usted lo apruebe.
- El Care Plan no cubre lo que se gasta con el uso: cañas, cuerdas, aceite para válvulas, brea y parches de tambor.

CUÁNTO TARDA

La mayoría de las reparaciones tardan de 5 a 7 días hábiles desde que el taller lo recibe. Si la suya va a tardar más de 5 días hábiles, pida un instrumento prestado del mismo tipo. Es gratis mientras haya disponibles.

¿Lo necesita para una fecha fija? Llame al 214-555-0140, de lunes a viernes de 9:00 a 5:30, antes de traerlo.

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/return.html

[Open the file](output/templates/return.html) · web page, 6 KB

```
How to return your instrument 

 Any of our five stores, no appointment. Here is what to bring and when the charges stop.

 Returning your instrument

 Hi {{customer.first_name|there}},

 Bring the instrument to any of our  five stores . It doesn’t matter which one you got it from, and you don’t need an appointment.

   Bring  the instrument, its case and everything that came in it: mouthpiece, ligature, neck strap, bow, shoulder rest. Anything missing is billed at the current shop price.
  Tell us  the account holder’s name.
  Keep the numbered return slip  we hand you. It shows the instrument came back.
  More than one instrument?  Bring them in the same trip.
 
    See stores and hours  
 
 {{notice.en}}

 When the charges stop

 Your rental ends the day we check the instrument in. You don’t need to cancel anything else. To avoid the next charge, get it to us no later than the day before your bill day. Your bill day is on your agreement and in your account. We don’t refund part of a month already charged.

 Sending it back from school

 This only works if your school is on our  pick-up list , so check there first. Pick-up has ended at Esperanza Elementary, Harmon Creek MS and Larkspur Elementary, so please use a store if that’s your school.

 If your school is on the list, start the return at  my.harwoodbandandorchestra.com/returns , print the return tag and tie it to the case. Leave it in the band or orchestra hall by 8:30 a.m. on your school’s pick-up day. Our driver can’t take a case with no tag, and your rental keeps going until the driver has it. A return slip is emailed when the driver scans it.

 Please don’t ship an instrument on your own.

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/return.txt

[Open the file](output/templates/return.txt) · text, 2 KB

```
Hi {{customer.first_name|there}},

Bring the instrument to any of our five stores (https://www.harwoodbandandorchestra.com/stores). It doesn’t matter which one you got it from, and you don’t need an appointment.

- Bring the instrument, its case and everything that came in it: mouthpiece, ligature, neck strap, bow, shoulder rest. Anything missing is billed at the current shop price.
- Tell us the account holder’s name.
- Keep the numbered return slip we hand you. It shows the instrument came back.
- More than one instrument? Bring them in the same trip.

See stores and hours: https://www.harwoodbandandorchestra.com/stores

{{notice.en}}

WHEN THE CHARGES STOP

Your rental ends the day we check the instrument in. You don’t need to cancel anything else. To avoid the next charge, get it to us no later than the day before your bill day. Your bill day is on your agreement and in your account. We don’t refund part of a month already charged.

SENDING IT BACK FROM SCHOOL

This only works if your school is on our pick-up list (https://www.harwoodbandandorchestra.com/routes), so check there first. Pick-up has ended at Esperanza Elementary, Harmon Creek MS and Larkspur Elementary, so please use a store if that’s your school.

If your school is on the list, start the return at https://my.harwoodbandandorchestra.com/returns, print the return tag and tie it to the case. Leave it in the band or orchestra hall by 8:30 a.m. on your school’s pick-up day. Our driver can’t take a case with no tag, and your rental keeps going until the driver has it. A return slip is emailed when the driver scans it.

Please don’t ship an instrument on your own.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/return\_es.html

[Open the file](output/templates/return_es.html) · web page, 6 KB

```
Cómo devolver su instrumento 

 Cualquiera de las cinco tiendas, sin cita. Qué llevar y cuándo se deja de cobrar.

 Cómo devolver su instrumento

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Lleve el instrumento a cualquiera de nuestras  cinco tiendas . No importa en cuál lo rentó y no necesita cita.

   Lleve  el instrumento, su estuche y todo lo que venía adentro: boquilla, abrazadera, correa, arco, soporte de hombro. Lo que falte se cobra al precio actual del taller.
  Díganos  el nombre del titular de la cuenta.
  Guarde el recibo de devolución numerado  que le damos. Es la prueba de que lo entregó.
  ¿Más de un instrumento?  Tráigalos en el mismo viaje.
 
    Ver tiendas y horarios  
 
 {{notice.es}}

 Cuándo se deja de cobrar

 La renta termina el día que recibimos el instrumento. No tiene que cancelar nada más. Para que no le hagan el próximo cobro, entréguelo a más tardar el día antes de su día de cobro. Ese día está en su contrato y en su cuenta. No devolvemos parte de un mes que ya se cobró.

 Si lo quiere devolver desde la escuela

 Solo se puede si su escuela está en nuestra  lista de escuelas , así que revise ahí primero. Ya no recogemos en Esperanza Elementary, Harmon Creek MS ni Larkspur Elementary. Si esa es su escuela, vaya a una tienda.

 Si su escuela está en la lista, empiece la devolución en  my.harwoodbandandorchestra.com/returns , imprima la etiqueta y amárrela al estuche. Déjelo en el salón de banda u orquesta antes de las 8:30 a.m. del día que pasamos por su escuela. El chofer no puede llevarse un estuche sin etiqueta, y la renta sigue hasta que el chofer lo tenga. Cuando lo escanea, le llega un recibo por correo electrónico.

 Por favor no mande el instrumento por paquetería por su cuenta.

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/return\_es.txt

[Open the file](output/templates/return_es.txt) · text, 2 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Lleve el instrumento a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores). No importa en cuál lo rentó y no necesita cita.

- Lleve el instrumento, su estuche y todo lo que venía adentro: boquilla, abrazadera, correa, arco, soporte de hombro. Lo que falte se cobra al precio actual del taller.
- Díganos el nombre del titular de la cuenta.
- Guarde el recibo de devolución numerado que le damos. Es la prueba de que lo entregó.
- ¿Más de un instrumento? Tráigalos en el mismo viaje.

Ver tiendas y horarios: https://www.harwoodbandandorchestra.com/stores

{{notice.es}}

CUÁNDO SE DEJA DE COBRAR

La renta termina el día que recibimos el instrumento. No tiene que cancelar nada más. Para que no le hagan el próximo cobro, entréguelo a más tardar el día antes de su día de cobro. Ese día está en su contrato y en su cuenta. No devolvemos parte de un mes que ya se cobró.

SI LO QUIERE DEVOLVER DESDE LA ESCUELA

Solo se puede si su escuela está en nuestra lista de escuelas (https://www.harwoodbandandorchestra.com/routes), así que revise ahí primero. Ya no recogemos en Esperanza Elementary, Harmon Creek MS ni Larkspur Elementary. Si esa es su escuela, vaya a una tienda.

Si su escuela está en la lista, empiece la devolución en https://my.harwoodbandandorchestra.com/returns, imprima la etiqueta y amárrela al estuche. Déjelo en el salón de banda u orquesta antes de las 8:30 a.m. del día que pasamos por su escuela. El chofer no puede llevarse un estuche sin etiqueta, y la renta sigue hasta que el chofer lo tenga. Cuando lo escanea, le llega un recibo por correo electrónico.

Por favor no mande el instrumento por paquetería por su cuenta.

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/school\_login.html

[Open the file](output/templates/school_login.html) · web page, 4 KB

```
Where schools sign in to order 

 Use orders.harwoodbandandorchestra.com with the password you already have.

 School ordering hasn’t moved

 Hi {{customer.first_name|there}},

 Go to  orders.harwoodbandandorchestra.com  and sign in with the password you already have. You can order there as usual.

    Go to school ordering  
 
  Why:  the new site is for family rental accounts. It won’t take a school login, and First time here won’t work for you. Schools and directors stay on the ordering site until March 30.

  Password not working on the ordering site either?  Reply and tell us. We’ll reset it for you.

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/school\_login.txt

[Open the file](output/templates/school_login.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Go to https://orders.harwoodbandandorchestra.com/ and sign in with the password you already have. You can order there as usual.

Go to school ordering: https://orders.harwoodbandandorchestra.com/

Why: the new site is for family rental accounts. It won’t take a school login, and First time here won’t work for you. Schools and directors stay on the ordering site until March 30.

Password not working on the ordering site either? Reply and tell us. We’ll reset it for you.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/size.html

[Open the file](output/templates/size.html) · web page, 4 KB

```
How to change to another size 

 Any store, no appointment, no exchange fee. Your rent credit moves with you.

 Changing size

 Hi {{customer.first_name|there}},

 Bring your player and the instrument you have now to any of our  five stores . We’ll measure and change it there. You don’t need an appointment.

    See stores and hours  
 
 {{notice.en}}

  There is no exchange fee, and you can change size as often as your player needs. This goes for violins, violas and cellos.
 The rent you’ve paid moves with you and still counts toward buying.
 The monthly charge may change with the size. The store will tell you before you agree.
 
 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/size.txt

[Open the file](output/templates/size.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Bring your player and the instrument you have now to any of our five stores (https://www.harwoodbandandorchestra.com/stores). We’ll measure and change it there. You don’t need an appointment.

See stores and hours: https://www.harwoodbandandorchestra.com/stores

{{notice.en}}

- There is no exchange fee, and you can change size as often as your player needs. This goes for violins, violas and cellos.
- The rent you’ve paid moves with you and still counts toward buying.
- The monthly charge may change with the size. The store will tell you before you agree.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/size\_es.html

[Open the file](output/templates/size_es.html) · web page, 4 KB

```
Cómo cambiar a otro tamaño 

 Cualquier tienda, sin cita y sin costo por el cambio. Su crédito de renta se conserva.

 Cambiar de tamaño

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Vaya con la persona que toca y con el instrumento que tiene ahora a cualquiera de nuestras  cinco tiendas . Ahí medimos y hacemos el cambio. No necesita cita.

    Ver tiendas y horarios  
 
 {{notice.es}}

  El cambio no tiene costo y lo puede hacer cada vez que haga falta. Esto es para violines, violas y violonchelos.
 La renta que ha pagado se pasa al otro instrumento y sigue contando para comprarlo.
 El cobro mensual puede cambiar según el tamaño. La tienda se lo dice antes de que usted acepte.
 
 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/size\_es.txt

[Open the file](output/templates/size_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Vaya con la persona que toca y con el instrumento que tiene ahora a cualquiera de nuestras cinco tiendas (https://www.harwoodbandandorchestra.com/stores). Ahí medimos y hacemos el cambio. No necesita cita.

Ver tiendas y horarios: https://www.harwoodbandandorchestra.com/stores

{{notice.es}}

- El cambio no tiene costo y lo puede hacer cada vez que haga falta. Esto es para violines, violas y violonchelos.
- La renta que ha pagado se pasa al otro instrumento y sigue contando para comprarlo.
- El cobro mensual puede cambiar según el tamaño. La tienda se lo dice antes de que usted acepte.

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/statements.html

[Open the file](output/templates/statements.html) · web page, 4 KB

```
Where to find your statements and receipts 

 Everything from January 2025 on is in your account.

 Statements and receipts

 Hi {{customer.first_name|there}},

 Sign in and open  Statements . Everything from January 2025 on is there, receipts included.

    See my statements  
 
  Need something older than January 2025?  Reply and tell us which months. Billing keeps those and will send them to you.

  First time on the new site?  Old passwords don’t work there. Choose First time here at  my.harwoodbandandorchestra.com  and follow the steps. It takes one email and a six-digit code.

 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/statements.txt

[Open the file](output/templates/statements.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Sign in and open Statements (https://my.harwoodbandandorchestra.com/statements). Everything from January 2025 on is there, receipts included.

See my statements: https://my.harwoodbandandorchestra.com/statements

Need something older than January 2025? Reply and tell us which months. Billing keeps those and will send them to you.

First time on the new site? Old passwords don’t work there. Choose First time here at https://my.harwoodbandandorchestra.com/ and follow the steps. It takes one email and a six-digit code.

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/statements\_es.html

[Open the file](output/templates/statements_es.html) · web page, 4 KB

```
Dónde ver sus estados de cuenta y recibos 

 Todo desde enero de 2025 está en su cuenta.

 Estados de cuenta y recibos

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Entre a su cuenta y abra  Statements , “estados de cuenta”. Ahí está todo desde enero de 2025, también los recibos.

    Ver mis estados de cuenta  
 
  ¿Necesita algo de antes de enero de 2025?  Conteste este correo y díganos qué meses. Esos los tiene Billing y se los manda.

  ¿Es la primera vez que entra al sitio nuevo?  La contraseña de antes no sirve. En  my.harwoodbandandorchestra.com  elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/statements\_es.txt

[Open the file](output/templates/statements_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Entre a su cuenta y abra Statements (https://my.harwoodbandandorchestra.com/statements), “estados de cuenta”. Ahí está todo desde enero de 2025, también los recibos.

Ver mis estados de cuenta: https://my.harwoodbandandorchestra.com/statements

¿Necesita algo de antes de enero de 2025? Conteste este correo y díganos qué meses. Esos los tiene Billing y se los manda.

¿Es la primera vez que entra al sitio nuevo? La contraseña de antes no sirve. En https://my.harwoodbandandorchestra.com/ elija First time here y siga los pasos. Le llegará un correo con un código de seis dígitos.

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/stores.html

[Open the file](output/templates/stores.html) · web page, 12 KB

```
Our stores and hours 

 Addresses, phone numbers and hours for all five stores.

 Stores and hours

 Hi {{customer.first_name|there}},

 Here are our five stores. All of them are closed on Sundays, and Mesquite is closed on Mondays too.

 {{notice.en}}

 Dallas (main store and repair shop)
 2940 Irving Blvd, Dallas, TX 75247
 214-555-0140 
   Monday  9:00 to 6:00 
  Tuesday to Friday  9:00 to 6:00 
  Saturday  10:00 to 4:00 
  Sunday  Closed 
 
 Garland
 1175 W Walnut St, Garland, TX 75040
 972-555-0162 
   Monday  10:00 to 6:30 
  Tuesday to Friday  10:00 to 6:30 
  Saturday  10:00 to 4:00 
  Sunday  Closed 
 
 Plano
 2205 K Ave, Plano, TX 75074
 972-555-0175 
   Monday  10:00 to 6:30 
  Tuesday to Friday  10:00 to 6:30 
  Saturday  10:00 to 5:00 
  Sunday  Closed 
 
 Arlington
 1420 S Cooper St, Arlington, TX 76013
 817-555-0128 
   Monday  10:00 to 6:30 
  Tuesday to Friday  10:00 to 6:30 
  Saturday  10:00 to 4:00 
  Sunday  Closed 
 
 Mesquite
 1910 N Galloway Ave, Mesquite, TX 75149
 972-555-0119 
   Monday  Closed 
  Tuesday to Friday  10:00 to 6:30 
  Saturday  10:00 to 4:00 
  Sunday  Closed 
 
    Stores and hours online  
 
 This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/stores.txt

[Open the file](output/templates/stores.txt) · text, 1 KB

```
Hi {{customer.first_name|there}},

Here are our five stores. All of them are closed on Sundays, and Mesquite is closed on Mondays too.

{{notice.en}}

DALLAS (MAIN STORE AND REPAIR SHOP)
2940 Irving Blvd, Dallas, TX 75247
214-555-0140
Monday: 9:00 to 6:00
Tuesday to Friday: 9:00 to 6:00
Saturday: 10:00 to 4:00
Sunday: Closed

GARLAND
1175 W Walnut St, Garland, TX 75040
972-555-0162
Monday: 10:00 to 6:30
Tuesday to Friday: 10:00 to 6:30
Saturday: 10:00 to 4:00
Sunday: Closed

PLANO
2205 K Ave, Plano, TX 75074
972-555-0175
Monday: 10:00 to 6:30
Tuesday to Friday: 10:00 to 6:30
Saturday: 10:00 to 5:00
Sunday: Closed

ARLINGTON
1420 S Cooper St, Arlington, TX 76013
817-555-0128
Monday: 10:00 to 6:30
Tuesday to Friday: 10:00 to 6:30
Saturday: 10:00 to 4:00
Sunday: Closed

MESQUITE
1910 N Galloway Ave, Mesquite, TX 75149
972-555-0119
Monday: Closed
Tuesday to Friday: 10:00 to 6:30
Saturday: 10:00 to 4:00
Sunday: Closed

Stores and hours online: https://www.harwoodbandandorchestra.com/stores

This is an automatic answer. If it doesn’t fit your question, just reply and one of us will read it.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```

## templates/stores\_es.html

[Open the file](output/templates/stores_es.html) · web page, 12 KB

```
Nuestras tiendas y horarios 

 Direcciones, teléfonos y horarios de las cinco tiendas.

 Tiendas y horarios

 Hola, {{customer.first_name|gracias por escribirnos}}:

 Estas son nuestras cinco tiendas. Todas cierran los domingos, y Mesquite también cierra los lunes.

 {{notice.es}}

 Dallas (tienda principal y taller)
 2940 Irving Blvd, Dallas, TX 75247
 214-555-0140 
   Lunes  9:00 a 6:00 
  Martes a viernes  9:00 a 6:00 
  Sábado  10:00 a 4:00 
  Domingo  Cerrado 
 
 Garland
 1175 W Walnut St, Garland, TX 75040
 972-555-0162 
   Lunes  10:00 a 6:30 
  Martes a viernes  10:00 a 6:30 
  Sábado  10:00 a 4:00 
  Domingo  Cerrado 
 
 Plano
 2205 K Ave, Plano, TX 75074
 972-555-0175 
   Lunes  10:00 a 6:30 
  Martes a viernes  10:00 a 6:30 
  Sábado  10:00 a 5:00 
  Domingo  Cerrado 
 
 Arlington
 1420 S Cooper St, Arlington, TX 76013
 817-555-0128 
   Lunes  10:00 a 6:30 
  Martes a viernes  10:00 a 6:30 
  Sábado  10:00 a 4:00 
  Domingo  Cerrado 
 
 Mesquite
 1910 N Galloway Ave, Mesquite, TX 75149
 972-555-0119 
   Lunes  Cerrado 
  Martes a viernes  10:00 a 6:30 
  Sábado  10:00 a 4:00 
  Domingo  Cerrado 
 
    Ver tiendas y horarios  
 
 Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

  Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247    214-555-0140
```

## templates/stores\_es.txt

[Open the file](output/templates/stores_es.txt) · text, 1 KB

```
Hola, {{customer.first_name|gracias por escribirnos}}:

Estas son nuestras cinco tiendas. Todas cierran los domingos, y Mesquite también cierra los lunes.

{{notice.es}}

DALLAS (TIENDA PRINCIPAL Y TALLER)
2940 Irving Blvd, Dallas, TX 75247
214-555-0140
Lunes: 9:00 a 6:00
Martes a viernes: 9:00 a 6:00
Sábado: 10:00 a 4:00
Domingo: Cerrado

GARLAND
1175 W Walnut St, Garland, TX 75040
972-555-0162
Lunes: 10:00 a 6:30
Martes a viernes: 10:00 a 6:30
Sábado: 10:00 a 4:00
Domingo: Cerrado

PLANO
2205 K Ave, Plano, TX 75074
972-555-0175
Lunes: 10:00 a 6:30
Martes a viernes: 10:00 a 6:30
Sábado: 10:00 a 5:00
Domingo: Cerrado

ARLINGTON
1420 S Cooper St, Arlington, TX 76013
817-555-0128
Lunes: 10:00 a 6:30
Martes a viernes: 10:00 a 6:30
Sábado: 10:00 a 4:00
Domingo: Cerrado

MESQUITE
1910 N Galloway Ave, Mesquite, TX 75149
972-555-0119
Lunes: Cerrado
Martes a viernes: 10:00 a 6:30
Sábado: 10:00 a 4:00
Domingo: Cerrado

Ver tiendas y horarios: https://www.harwoodbandandorchestra.com/stores

Esta es una respuesta automática. Si no responde a su pregunta, conteste este correo y una persona lo leerá.

Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247  214-555-0140
```
