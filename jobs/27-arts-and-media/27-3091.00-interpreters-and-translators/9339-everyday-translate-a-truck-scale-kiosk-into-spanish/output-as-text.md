# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## rollon\_driver.es\_US.po

[Open the file](output/rollon_driver.es_US.po) · PO file, 20 KB

```
# RollOn Kiosk 4.2 - driver screens, ticket, pole sign and text messages.
# Spanish for the United States (es_US).
# Copyright (C) 2026 Pumpkin Creek Scale & Controls
#
# Notes from Jesse
# ----------------
# "max" counts every character, spaces included, with the blanks filled in.
# Anything longer gets cut off at the edge, it does not wrap or shrink.
# Body text wraps by itself, so no line breaks needed.
# Longest thing that goes in each blank:
#   truck 6, ticket 6, driver 16, commodity 24, site 22, phone 14,
#   weight / gross / tare / net 7, pit 2, n 2, time / open / close 8
# Screens, ticket printer and pole sign all have the full Spanish letters,
# capitals with accents too, and the opening marks.
# Text messages are different. The carrier passes e-acute, n-tilde, u-umlaut
# and the opening marks, but a, i, o or u with an accent splits it into two
# messages, so write those four plain. Whatever fills the blanks
# gets cleaned up by the kiosk.
# The ticket prints in the language the driver picked. The office copy is
# always English.
# The pole sign swaps between English and Spanish until a driver picks a
# language, then shows only that one.
#
msgid ""
msgstr ""
"Project-Id-Version: RollOn Kiosk 4.2\n"
"Report-Msgid-Bugs-To: jesse@pumpkincreekscale.com\n"
"POT-Creation-Date: 2026-02-10 15:42-0700\n"
"PO-Revision-Date: 2026-02-18 12:00-0700\n"
"Last-Translator: \n"
"Language-Team: Spanish (United States)\n"
"Language: es_US\n"
"MIME-Version: 1.0\n"
"Content-Type: text/plain; charset=UTF-8\n"
"Content-Transfer-Encoding: 8bit\n"
"Plural-Forms: nplurals=2; plural=(n != 1);\n"

#. ===== Start screen =====
#. Title line, max 28.
#: screens/start.py:22
msgid "Welcome"
msgstr "Le damos la bienvenida"

#. Title line, max 28. First thing the driver reads. The truck is the thing pulling on.
#: screens/start.py:31
msgid "Pull all the way on and stop"
msgstr "Suba todo el camión y pare"

#. Body text, max 96.
#: screens/start.py:32
msgid "Every axle has to be on the platform, front and back."
msgstr "Todos los ejes deben quedar sobre la plataforma, los de adelante y los de atrás."

#. Bottom line, max 44.
#: screens/start.py:34
msgid "Press ENTER when you are stopped"
msgstr "Cuando se detenga, oprima ACEPTAR"

#. Bottom line, max 44. The English start screen carries this line in Spanish so a Spanish reader can find the language key. On the Spanish start screen it has to do the same job for an English reader.
#: screens/start.py:36
msgid "Para español, oprima ESPAÑOL"
msgstr "For English, press ENGLISH"

#. strftime pattern for the date on the start screen: Tuesday, February 10, 2026. Day and month names come from the system in the right language. Put the pieces in the order and with the words a Spanish reader expects.
#: screens/start.py:40
#, no-python-format
msgid "%A, %B %-d, %Y"
msgstr "%A %-d de %B de %Y"

#. strftime pattern, 12-hour clock. Stays as it is so it matches the clock in the office.
#: screens/start.py:41
#, no-python-format
msgid "%-I:%M %p"
msgstr "%-I:%M %p"

#. Title line, max 28.
#: screens/start.py:55
msgid "The office is closed"
msgstr "La oficina está cerrada"

#. Body text, max 96.
#: screens/start.py:56
#, python-format
msgid "Open %(open)s to %(close)s. After hours call %(phone)s."
msgstr "Abrimos de %(open)s a %(close)s. Fuera de ese horario, llame al %(phone)s."

#. Bottom line, max 44.
#: screens/base.py:18
msgid "Press ENTER to go on"
msgstr "Oprima ACEPTAR para seguir"

#. Bottom line, max 44.
#: screens/base.py:19
msgid "Press CANCEL to go back"
msgstr "Oprima CANCELAR para regresar"

#. Bottom line, max 44.
#: screens/base.py:20
msgid "Press CLEAR to fix a number"
msgstr "Oprima BORRAR para corregir un número"

#. Bottom line, max 44.
#: screens/base.py:21
msgid "Press the number of your choice"
msgstr "Oprima el número de su opción"

#. Bottom line, max 44.
#: screens/base.py:22
msgid "Use the arrows to see more"
msgstr "Use las flechas para ver más"

#. Bottom line, max 44.
#: screens/base.py:23
msgid "ENTER = Yes   CANCEL = No"
msgstr "ACEPTAR = Sí   CANCELAR = No"

#. ===== Weighing in =====
#. Title line, max 28. Small heading over every screen on the way in.
#: screens/weigh_in.py:14
msgid "Weighing in"
msgstr "Pesaje de entrada"

#. Title line, max 28.
#: screens/weigh_in.py:20
msgid "Type your truck number"
msgstr "Escriba su número de camión"

#. Title line, max 28.
#: screens/weigh_in.py:27
msgid "Type your PIN"
msgstr "Escriba su PIN"

#. Body text, max 96.
#: screens/weigh_in.py:28
msgid "It is the four-digit number the office gave you. Forgot it? Press HELP."
msgstr "Es el número de cuatro dígitos que le dio la oficina. ¿Se le olvidó? Oprima AYUDA."

#. Title line, max 28. Shown over the driver name and truck number.
#: screens/weigh_in.py:36
msgid "Is this you?"
msgstr "¿Es usted?"

#. Body text, max 96. Drivers are men and women.
#: screens/weigh_in.py:37
#, python-format
msgid "Good to see you again, %(driver)s."
msgstr "Qué gusto verle de nuevo, %(driver)s."

#. Title line, max 28.
#: screens/weigh_in.py:45
msgid "What are you hauling?"
msgstr "¿Qué carga trae?"

#. List line, max 24. Commodity list. The same word prints on the ticket.
#: data/commodities.py
msgid "Yellow corn"
msgstr "Maíz amarillo"

#. List line, max 24. Commodity list. The same word prints on the ticket. The office calls it HRW.
#: data/commodities.py
msgid "Hard red winter wheat"
msgstr "Trigo rojo duro invierno"

#. List line, max 24. Commodity list. The same word prints on the ticket.
#: data/commodities.py
msgid "Proso millet"
msgstr "Mijo proso"

#. List line, max 24. Commodity list. The same word prints on the ticket. White dry bean, sold by class.
#: data/commodities.py
msgid "Great Northern beans"
msgstr "Frijol Great Northern"

#. List line, max 24. Commodity list. The same word prints on the ticket.
#: data/commodities.py
msgid "Pinto beans"
msgstr "Frijol pinto"

#. List line, max 24. Commodity list. The same word prints on the ticket.
#: data/commodities.py
msgid "Black beans"
msgstr "Frijol negro"

#. List line, max 24. Commodity list. The same word prints on the ticket. Dry bean class, LRK on the office side. There is no dark red kidney at any site.
#: data/commodities.py
msgid "Light red kidney beans"
msgstr "Frijol riñón rojo claro"

#. List line, max 24. Commodity list. The same word prints on the ticket. Seed, for oil.
#: data/commodities.py
msgid "Sunflowers"
msgstr "Girasol"

#. List line, max 24. Commodity list. The same word prints on the ticket.
#: data/commodities.py
msgid "Sugar beets"
msgstr "Betabel azucarero"

#. List line, max 24. Last line of the commodity list. Calls the office.
#: data/commodities.py
msgid "Something else"
msgstr "Otra cosa"

#. Title line, max 28.
#: screens/weigh_in.py:61
msgid "Whose load is it?"
msgstr "¿De quién es la carga?"

#. Field label, max 20. Where the load came from: a field at harvest, a storage bin the rest of the year. The driver types a number.
#: screens/weigh_in.py:68
msgid "Field or bin"
msgstr "Parcela o silo"

#. Title line, max 28. Two growers share the load, usually landlord and tenant. Nothing to do with split beans.
#: screens/weigh_in.py:74
msgid "Is this load split?"
msgstr "¿La carga es de dos dueños?"

#. Body text, max 96.
#: screens/weigh_in.py:75
msgid "Press ENTER if it belongs to two growers. You will pick the second one next."
msgstr "Oprima ACEPTAR si la carga es de dos productores. En seguida va a escoger al segundo."

#. Title line, max 28.
#: screens/weigh.py:12
msgid "Hold still, reading weight"
msgstr "No se mueva, leyendo peso"

#. Title line, max 28.
#: screens/weigh.py:19
msgid "Weight locked in"
msgstr "Peso registrado"

#. Field label, max 20.
#: screens/weigh.py:24
msgid "Gross weight"
msgstr "Peso bruto"

#. Field label, max 20. The empty truck.
#: screens/weigh.py:25
msgid "Tare weight"
msgstr "Tara"

#. Field label, max 20.
#: screens/weigh.py:26
msgid "Net weight"
msgstr "Peso neto"

#. Big number on the screen. The unit is lb in both languages.
#: screens/weigh.py:30
#, python-format
msgid "%(weight)s lb"
msgstr "%(weight)s lb"

#. Body text, max 96.
#: screens/route.py:15
#, python-format
msgid "There is %(n)d truck ahead of you at the pit."
msgid_plural "There are %(n)d trucks ahead of you at the pit."
msgstr[0] "Hay %(n)d camión delante de usted en la fosa."
msgstr[1] "Hay %(n)d camiones delante de usted en la fosa."

#. Body text, max 96.
#: screens/route.py:18
#, python-format
msgid "The wait is about %(n)d minute."
msgid_plural "The wait is about %(n)d minutes."
msgstr[0] "La espera es de más o menos %(n)d minuto."
msgstr[1] "La espera es de más o menos %(n)d minutos."

#. Title line, max 28. The probe is the arm that takes a grain sample out of the load.
#: screens/route.py:24
msgid "Stop at the probe first"
msgstr "Pare primero en la sonda"

#. Body text, max 96.
#: screens/route.py:25
msgid "Roll your tarp back. Stay in the cab until the arm is all the way up."
msgstr "Abra la lona. Quédese en la cabina hasta que el brazo haya subido por completo."

#. Title line, max 28. The pit is the floor grate where the truck dumps.
#: screens/route.py:31
#, python-format
msgid "Go to pit %(pit)s"
msgstr "Vaya a la fosa %(pit)s"

#. ===== Weighing out =====
#. Title line, max 28. Small heading over every screen on the way out.
#: screens/weigh_out.py:14
msgid "Weighing out"
msgstr "Pesaje de salida"

#. Title line, max 28.
#: screens/weigh_out.py:21
msgid "Did you get it all out?"
msgstr "¿Descargó todo?"

#. List line, max 24. The truck is empty.
#: screens/weigh_out.py:22
msgid "Yes, I am empty"
msgstr "Sí, ya está vacío"

#. List line, max 24.
#: screens/weigh_out.py:23
msgid "No, some is still on"
msgstr "No, todavía queda carga"

#. Body text, max 96.
#: screens/weigh_out.py:27
msgid "Press HELP before you weigh. The office has to mark this as a part load."
msgstr "Oprima AYUDA antes de pesar. La oficina tiene que marcar esto como carga parcial."

#. Title line, max 28. The ticket, sent to the driver's phone.
#: screens/weigh_out.py:35
msgid "Want it by text too?"
msgstr "¿Boleta también por mensaje?"

#. Field label, max 20.
#: screens/weigh_out.py:36
msgid "Cell number"
msgstr "Número de celular"

#. List line, max 24.
#: screens/weigh_out.py:38
msgid "Text it to me"
msgstr "Sí, por mensaje"

#. List line, max 24. The driver does not want the text.
#: screens/weigh_out.py:39
msgid "Paper is fine"
msgstr "No, solo en papel"

#. Body text, max 96.
#: screens/weigh_out.py:46
#, python-format
msgid "Printing %(n)d copy."
msgid_plural "Printing %(n)d copies."
msgstr[0] "Imprimiendo %(n)d copia."
msgstr[1] "Imprimiendo %(n)d copias."

#. Title line, max 28.
#: screens/weigh_out.py:50
msgid "Take your ticket"
msgstr "Tome su boleta"

#. Body text, max 96.
#: screens/weigh_out.py:51
msgid "You are all set. Drive safe."
msgstr "Listo, ya terminó. Maneje con cuidado."

#. ===== Printed ticket =====
#. Ticket full line, max 42. Centered at the top.
#: print/ticket.py:20
msgctxt "ticket"
msgid "SCALE TICKET"
msgstr "BOLETA DE BÁSCULA"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Ticket no."
msgstr "Boleta núm."

#. Ticket label, max 14. Date and time the truck weighed in.
#: print/ticket.py
msgctxt "ticket"
msgid "In"
msgstr "Entrada"

#. Ticket label, max 14. Date and time the truck weighed out.
#: print/ticket.py
msgctxt "ticket"
msgid "Out"
msgstr "Salida"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Truck"
msgstr "Camión"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Driver"
msgstr "Chofer"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Grower"
msgstr "Productor"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Commodity"
msgstr "Producto"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Field/bin"
msgstr "Parcela/silo"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "Pit"
msgstr "Fosa"

#. Ticket label, max 14. Prints in the large type with the pounds beside it.
#: print/ticket.py
msgctxt "ticket"
msgid "GROSS"
msgstr "BRUTO"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "TARE"
msgstr "TARA"

#. Ticket label, max 14.
#: print/ticket.py
msgctxt "ticket"
msgid "NET"
msgstr "NETO"

#. Ticket label, max 14. Corn, wheat, millet. The number is followed by bu.
#: print/ticket.py
msgctxt "ticket"
msgid "Net bushels"
msgstr "Bushels netos"

#. Ticket label, max 14. Beans and sunflowers. cwt is hundredweight, 100 lb, and prints that way in both languages.
#: print/ticket.py
msgctxt "ticket"
msgid "Net cwt"
msgstr "Neto en cwt"

#. Ticket label, max 14. Percent.
#: print/ticket.py
msgctxt "ticket"
msgid "Moisture"
msgstr "Humedad"

#. Ticket label, max 14. Pounds per bushel.
#: print/ticket.py
msgctxt "ticket"
msgid "Test weight"
msgstr "Peso/bushel"

#. Ticket label, max 14. Percent. What the cleaner takes out: chaff, dirt, weed seed.
#: print/ticket.py
msgctxt "ticket"
msgid "Dockage"
msgstr "Impurezas"

#. Ticket label, max 14. Percent. Beans broken in half.
#: print/ticket.py
msgctxt "ticket"
msgid "Splits"
msgstr "Frijol partido"

#. Ticket label, max 14. Percent. Foreign material.
#: print/ticket.py
msgctxt "ticket"
msgid "Foreign mat."
msgstr "Mat. extraña"

#. Ticket full line, max 42.
#: print/ticket.py:71
msgctxt "ticket"
msgid "Driver signature"
msgstr "Firma del chofer"

#. Ticket full line, max 42. A settlement is the sheet the grower gets paid on.
#: print/ticket.py:74
msgctxt "ticket"
msgid "Grades are preliminary. Not a settlement."
msgstr "Calidad preliminar. No es liquidación."

#. Ticket full line, max 42.
#: print/ticket.py:75
msgctxt "ticket"
msgid "Keep this copy for your records."
msgstr "Guarde esta copia como comprobante."

#. Ticket full line, max 42. Stamped across the top when the office prints it again.
#: print/ticket.py:80
msgctxt "ticket"
msgid "REPRINT"
msgstr "REIMPRESIÓN"

#. Ticket full line, max 42. Stamped across a ticket that no longer counts.
#: print/ticket.py:81
msgctxt "ticket"
msgid "VOID"
msgstr "ANULADA"

#. ===== Pole sign =====
#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "STOP"
msgstr "ALTO"

#. Pole sign, max 12, capitals. An axle is still off the back of the platform, or it is this truck's turn to come on.
#: io/polesign.py
msgctxt "sign"
msgid "PULL FORWARD"
msgstr "AVANCE"

#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "BACK UP"
msgstr "RETROCEDA"

#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "HOLD STILL"
msgstr "NO SE MUEVA"

#. Pole sign, max 12, capitals. Another truck is on the scale.
#: io/polesign.py
msgctxt "sign"
msgid "WAIT"
msgstr "ESPERE"

#. Pole sign, max 12, capitals. Weight is saved, drive off the platform.
#: io/polesign.py
msgctxt "sign"
msgid "GO AHEAD"
msgstr "PUEDE SALIR"

#. Pole sign, max 12, capitals.
#: io/polesign.py
#, python-format
msgctxt "sign"
msgid "PIT %(pit)s"
msgstr "FOSA %(pit)s"

#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "TOO HEAVY"
msgstr "MUY PESADO"

#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "SEE OFFICE"
msgstr "A LA OFICINA"

#. Pole sign, max 12, capitals.
#: io/polesign.py
msgctxt "sign"
msgid "SCALE CLOSED"
msgstr "CERRADO"

#. ===== When something goes wrong =====
#. Title line, max 28.
#: screens/errors.py:12
msgid "The weight is still moving"
msgstr "El peso sigue cambiando"

#. Body text, max 96.
#: screens/errors.py:13
msgid "Set your brake, take your foot off the pedal and wait. Wind can do this too."
msgstr "Ponga el freno, quite el pie del pedal y espere. El viento también puede mover el peso."

#. Title line, max 28.
#: screens/errors.py:18
msgid "You are not all the way on"
msgstr "Parte del camión está fuera"

#. Body text, max 96.
#: screens/errors.py:19
msgid "One axle is off the platform. Watch the sign and ease forward or back."
msgstr "Un eje quedó fuera de la plataforma. Fíjese en el letrero y avance o retroceda despacio."

#. Title line, max 28.
#: screens/errors.py:24
msgid "Too heavy for this scale"
msgstr "Muy pesado para la báscula"

#. Body text, max 96.
#: screens/errors.py:25
#, python-format
msgid "It only goes to %(weight)s lb. Stay in your truck and press HELP."
msgstr "Solo pesa hasta %(weight)s lb. No se baje del camión y oprima AYUDA."

#. Title line, max 28.
#: screens/errors.py:30
msgid "The scale is not at zero"
msgstr "La báscula no está en cero"

#. Body text, max 96.
#: screens/errors.py:31
msgid "There is mud, ice or snow on the platform. Press HELP and wait for the yard crew."
msgstr "Hay lodo, hielo o nieve en la plataforma. Oprima AYUDA y espere al personal del patio."

#. Title line, max 28.
#: screens/errors.py:36
msgid "We do not know that truck"
msgstr "No reconocemos ese camión"

#. Body text, max 96.
#: screens/errors.py:37
msgid "Check the number and type it again, or press HELP to get it added."
msgstr "Revise el número y escríbalo otra vez, u oprima AYUDA para que lo agreguen."

#. Title line, max 28.
#: screens/errors.py:42
msgid "That PIN does not match"
msgstr "Ese PIN no coincide"

#. Body text, max 96.
#: screens/errors.py:43
#, python-format
msgid "You have %(n)d try left."
msgid_plural "You have %(n)d tries left."
msgstr[0] "Le queda %(n)d intento."
msgstr[1] "Le quedan %(n)d intentos."

#. Title line, max 28.
#: screens/errors.py:50
msgid "Already weighed in"
msgstr "Ya tiene pesaje de entrada"

#. Body text, max 96. Open means the truck has not weighed out yet.
#: screens/errors.py:51
#, python-format
msgid "Truck %(truck)s is still open on ticket %(ticket)s. Are you weighing out?"
msgstr "El camión %(truck)s sigue con la boleta %(ticket)s abierta. ¿Viene al pesaje de salida?"

#. Title line, max 28.
#: screens/errors.py:57
msgid "Out of paper"
msgstr "Se acabó el papel"

#. Body text, max 96.
#: screens/errors.py:58
msgid "Your weight is saved. Pick up your ticket at the office."
msgstr "Su peso ya quedó registrado. Recoja su boleta en la oficina."

#. Title line, max 28.
#: screens/errors.py:63
msgid "No connection"
msgstr "Sin conexión"

#. Body text, max 96.
#: screens/errors.py:64
msgid "Go ahead and weigh. The ticket prints now and the office gets its copy later."
msgstr "Puede pesar sin problema. La boleta se imprime ahora y la oficina recibe su copia después."

#. Title line, max 28. Nobody has touched a key for a while.
#: screens/errors.py:70
msgid "Still there?"
msgstr "¿Sigue ahí?"

#. Body text, max 96.
#: screens/errors.py:71
#, python-format
msgid "Starting over in %(n)d second."
msgid_plural "Starting over in %(n)d seconds."
msgstr[0] "Vamos a empezar de nuevo en %(n)d segundo."
msgstr[1] "Vamos a empezar de nuevo en %(n)d segundos."

#. Title line, max 28. The driver backed out before the weight was saved.
#: screens/errors.py:77
msgid "Ticket canceled"
msgstr "Boleta cancelada"

#. Title line, max 28.
#: screens/help.py:10
msgid "Help is on the way"
msgstr "Ya viene la ayuda"

#. Body text, max 96.
#: screens/help.py:11
msgid "Stay in your truck. Talk into the speaker or wait for someone to come out."
msgstr "No se baje del camión. Hable donde dice HABLE AQUÍ o espere a que salga alguien."

#. ===== Text messages =====
#. Text message, max 160.
#: io/sms.py:22
#, python-format
msgid "%(site)s: Truck %(truck)s, ticket %(ticket)s, %(commodity)s. Gross %(gross)s, tare %(tare)s, net %(net)s lb. Questions? %(phone)s"
msgstr "%(site)s: Camion %(truck)s, boleta %(ticket)s, %(commodity)s. Bruto %(gross)s, tara %(tare)s, neto %(net)s lb. ¿Preguntas? %(phone)s"

#. Text message, max 160. Goes out an hour after the truck weighs in.
#: io/sms.py:31
#, python-format
msgid "%(site)s: Truck %(truck)s weighed in at %(time)s but not out. Please cross the scale again before you leave. Questions? %(phone)s"
msgstr "%(site)s: Camion %(truck)s, entrada %(time)s, sin pesaje de salida. Por favor pase otra vez por la bascula antes de irse. ¿Preguntas? %(phone)s"

#. Text message, max 160.
#: io/sms.py:40
#, python-format
msgid "%(site)s: We corrected ticket %(ticket)s. The new net is %(net)s lb. Stop by the office for a new copy. Questions? %(phone)s"
msgstr "%(site)s: Corregimos la boleta %(ticket)s. El nuevo peso neto es %(net)s lb. Pase a la oficina por una copia nueva. ¿Preguntas? %(phone)s"
```

## RollOn\_Driver\_Guide\_ES.docx

[Open the file](output/RollOn_Driver_Guide_ES.docx) · Word document, 62 KB

Para básculas camioneras de autoservicio. Versión 4.2, febrero de 2026.

Esta guía le explica paso a paso cómo pesar al entrar, descargar y pesar al salir por su cuenta, sin bajarse de la cabina. Toma unos dos minutos de entrada y otros dos de salida. Después de un par de cargas ya no va a necesitar la guía.

#### Lo que tiene enfrente

(picture: Frente del kiosco RollOn con las partes marcadas de la A a la J)

| **A** | Pantalla                | Le dice qué hacer, un paso a la vez.                                     |
|-------|-------------------------|--------------------------------------------------------------------------|
| **B** | Teclas de números       | Para su número de camión, su PIN y lo que escoja de una lista.           |
| **C** | Flechas                 | Suben y bajan cuando la lista no cabe en la pantalla.                    |
| **D** | **ACEPTAR**, verde      | Sí, o siguiente.                                                         |
| **E** | **BORRAR**, amarilla    | Borra el número que está escribiendo para que empiece de nuevo.          |
| **F** | **CANCELAR**, roja      | No, o regresar.                                                          |
| **G** | **ENGLISH / ESPAÑOL**   | Cambia el idioma. Oprímala cuando quiera, no pierde lo que lleva hecho.  |
| **H** | **AYUDA**, azul         | Llama a la oficina de la báscula.                                        |
| **I** | Bocina, **HABLE AQUÍ**  | Cuando conteste la oficina, hable aquí mismo. No hace falta gritar.      |
| **J** | Salida de la **BOLETA** | Por aquí sale su boleta. Espere a que termine de salir antes de jalarla. |

#### Antes de subir a la báscula

- Tenga a la mano su número de camión y su PIN de cuatro dígitos. Si es su primera vez aquí, pase a la oficina a registrarse antes de cargar.

- Sepa de quién es el grano y de qué parcela o silo salió.

- Quítele al camión el lodo, el hielo y la nieve antes de llegar a la báscula. Lo que deje en la plataforma se lo pesan al que sigue.

- Si alguien viene con usted, que esté en la cabina las dos veces que pese, o fuera las dos veces. Un ayudante de 200 libras que se baja en la fosa se convierte en 200 libras de grano en la boleta.

- Suba a 5 millas por hora (8 km/h) o menos y frene suave. Los frenazos en la plataforma maltratan la báscula y su carga.

- Un camión a la vez. Espere detrás de la línea blanca hasta que el letrero del poste diga **AVANCE**.

#### Pesaje de entrada

1.  Avance despacio hasta que el letrero diga **ALTO**. Todos los ejes deben quedar sobre la plataforma. Ponga el freno de estacionamiento y quite el pie del pedal.

2.  Oprima **ENGLISH / ESPAÑOL** si quiere cambiar el idioma. Luego oprima **ACEPTAR**.

3.  En **Escriba su número de camión**, ponga el número y oprima **ACEPTAR**. Haga lo mismo en **Escriba su PIN**.

4.  La pantalla pregunta **¿Es usted?** Revise el nombre y el camión. Si están bien, oprima **ACEPTAR**. Si no, oprima **CANCELAR** e intente otra vez.

5.  En **¿Qué carga trae?**, oprima el número de lo que trae en el remolque. Si no lo ve, use las flechas, o escoja **Otra cosa** y la oficina le habla por la bocina.

6.  En **¿De quién es la carga?**, escoja al productor y luego escriba el número de la parcela o del silo. Si la carga es de dos productores, oprima **ACEPTAR** en **¿La carga es de dos dueños?** y escoja al segundo. La oficina calcula cuánto le toca a cada quien, usted no tiene que hacerlo.

7.  Espere mientras la pantalla diga **No se mueva, leyendo peso**. Cuando vea **Peso registrado**, esa parte ya quedó.

8.  La pantalla le dice a qué fosa ir. Cuando el letrero diga **PUEDE SALIR**, baje despacio de la báscula.

#### En la sonda y en la fosa

Si la pantalla dice **Pare primero en la sonda**, acérquese al puesto de la sonda y abra la lona. La sonda es un brazo que baja a la carga y saca una muestra. No se mueva hasta que el brazo haya subido por completo.

En la fosa, avance hasta que la tolva quede encima de la rejilla y espere a que el personal de la fosa le haga la seña antes de abrir la compuerta. Antes de irse, cierre la compuerta y vuelva a tapar con la lona.

[TABLE]

#### Pesaje de salida

1.  Vuelva a pasar por la misma báscula, igual que antes: un solo camión, todos los ejes arriba y el freno puesto.

2.  Escriba su número de camión y su PIN. El kiosco ya sabe que tiene una boleta abierta.

3.  En **¿Descargó todo?**, escoja **Sí, ya está vacío** o **No, todavía queda carga**. Si todavía queda carga, oprima **AYUDA** antes de pesar para que la oficina la marque como carga parcial.

4.  No se mueva hasta que el peso quede registrado.

5.  Si quiere la boleta en su teléfono, ponga su número de celular y escoja **Sí, por mensaje**. Si no, escoja **No, solo en papel**. De todos modos le damos la boleta impresa. Su compañía de teléfono puede cobrarle el mensaje.

6.  Tome su boleta. Salen dos copias, una para usted y otra para el productor. Espere a que el letrero diga **PUEDE SALIR** y ya se puede ir.

#### Cómo leer su boleta

| **En la boleta**   | **Qué quiere decir**                                                                                      |
|--------------------|-----------------------------------------------------------------------------------------------------------|
| **BRUTO**          | El camión y el grano juntos, de cuando entró.                                                             |
| **TARA**           | El camión vacío, de cuando salió.                                                                         |
| **NETO**           | El puro grano. Bruto menos tara.                                                                          |
| **Bushels netos**  | El peso neto convertido a bushels, para maíz, trigo y mijo. Un bushel de maíz son 56 lb. El de trigo, 60. |
| **Neto en cwt**    | El peso neto en cientos de libras (cwt), para frijol y girasol. Un cwt son 100 lb, no 100 kilos.          |
| **Humedad**        | Cuánta agua tiene el grano, en porcentaje.                                                                |
| **Peso/bushel**    | Cuántas libras pesa un bushel de esta carga. El grano lleno y limpio pesa más.                            |
| **Impurezas**      | Paja, tierra y semilla de maleza que va a quitar la limpiadora, en porcentaje.                            |
| **Frijol partido** | Frijoles partidos a la mitad, en porcentaje.                                                              |
| **Mat. extraña**   | Materia extraña: lo demás que no es del cultivo, como piedras, tallos u otro grano.                       |

La boleta no es un cheque. Dice **Calidad preliminar. No es liquidación.** El productor arregla cuentas con la oficina después. Si un número no le cuadra, dígalo antes de salir del patio. Es mucho más fácil corregirlo mientras el camión sigue ahí.

#### Lo que le dice el letrero

El letrero cambia entre inglés y español hasta que usted escoge el idioma en el kiosco. Después se queda en el suyo.

| **Letrero**      | **Qué hacer**                                                                    |
|------------------|----------------------------------------------------------------------------------|
| **ESPERE**       | Hay otro camión en la báscula. Quédese detrás de la línea blanca.                |
| **AVANCE**       | Le toca subir, o todavía falta que suba el eje de atrás.                         |
| **RETROCEDA**    | Se pasó. El eje de adelante quedó fuera de la plataforma.                        |
| **ALTO**         | Está en el lugar correcto. Pare ahí.                                             |
| **NO SE MUEVA**  | La báscula está pesando. No se mueva.                                            |
| **PUEDE SALIR**  | Su peso ya quedó registrado. Baje de la báscula.                                 |
| **MUY PESADO**   | Trae más peso del que aguanta la báscula. No se mueva de ahí y oprima **AYUDA**. |
| **A LA OFICINA** | Estaciónese donde no estorbe y vaya a la oficina.                                |
| **CERRADO**      | La báscula está cerrada, nadie está pesando. No suba.                            |

#### Cuando algo sale mal

| **La pantalla dice**            | **Qué hacer**                                                                                            |
|---------------------------------|----------------------------------------------------------------------------------------------------------|
| **El peso sigue cambiando**     | Revise que el freno esté puesto y que no esté pisando el pedal. Si hace viento, espere un minuto.        |
| **Parte del camión está fuera** | Fíjese en el letrero y avance o retroceda despacio hasta que diga **ALTO**.                              |
| **La báscula no está en cero**  | Hay lodo, hielo o nieve en la plataforma. Oprima **AYUDA**. No se baje a limpiarla.                      |
| **No reconocemos ese camión**   | Escriba el número otra vez. Si sigue sin aceptarlo, oprima **AYUDA** y ahí se lo agregan.                |
| **Ese PIN no coincide**         | Tiene tres intentos. Después, la oficina tiene que volver a darle acceso.                                |
| **Ya tiene pesaje de entrada**  | Le faltó el pesaje de salida de su carga anterior, o alguien puso su número por error. Oprima **AYUDA**. |
| **Se acabó el papel**           | Su peso está guardado. Recoja su boleta en la oficina.                                                   |
| **Sin conexión**                | Puede pesar sin problema. Todo se manda cuando vuelva la conexión.                                       |
| La pantalla está oscura         | Oprima cualquier tecla. A menos de 0 °F (−18 °C) puede tardar un minuto o algo así en prender.           |

#### ¿Necesita ayuda?

Para cualquier cosa de su carga, su boleta o su PIN, oprima **AYUDA** o pase a la oficina de la báscula.

Si lo que no sirve es el kiosco, llame a Pumpkin Creek Scale & Controls al (308) 555-0142, de lunes a viernes, de 7:00 a.m. a 5:30 p.m., hora de la montaña. Durante la cosecha, del 15 de agosto al 15 de noviembre, también contestamos los sábados. Cerramos en Memorial Day (último lunes de mayo), el 4 de julio, Labor Day (primer lunes de septiembre), el Día de Acción de Gracias (cuarto jueves de noviembre) y Navidad.
