**From:** Thomas Carpenter, General Manager, Washita Basin Miners Cooperative
**To:** Linh Jimenez, Deep Fork Ledger Works (linh.jimenez@deepforkledger.com)
**Date:** Friday, April 3, 2026
**Subject:** Replacing settle.py, and the March settlement

Linh,

This is the job we talked about. Ronald Phillips wrote settle.py in 2023 and has since left. It only does Bitcoin, and nobody here wants to touch it. We opened the Scrypt pool on March 2, so we now have Litecoin and Dogecoin to settle as well, under Amendment 2.

I need three things:

1. A code base that replaces settle.py and settles all three coins. Noah Guzman will look after it. He is our only IT person and knows Python, so please use Python and the standard library only, with tests he can run with one command. The board expects to offer full pay-per-share to some members this fall and may add a fourth coin next year. Don't build either one, but Noah should be able to add them without reworking what you wrote.

2. The March settlement, run from the new code.

3. A note to me, two pages at most. Tell me how the code is laid out, what March pays in each coin, and anything the board or I should know or decide before payments go out.

January and February are closed and paid. The new code has to reproduce those two files exactly.

portal_export.py and fee_scenarios.py belong to other people and have to keep working without changes. Noah's README covers those and the data files.

On March: the Litecoin block we found on the 19th was orphaned. Gloria Tucker, our bookkeeper, has written off the Dogecoin block that came from the same share along with it.

Please send back:

- washita_settlement.zip, with the code, the tests and the data files in place so it runs as unzipped
- settlement_2026-03.json, in the same layout as the closed months
- note_to_thomas.docx

I need it by Friday, April 10. I'll be out at the well sites until then with no signal. If something isn't clear, go with your best reading and tell me what you assumed.

Thank you,

Thomas Carpenter
