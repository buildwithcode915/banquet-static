# Shyama Utsav Hall print files

- [Current editable A4 quotation](quotation/Shyama-Quotation-A4.pptx) includes the cancellation clause and website QR.
- [QR image](quotation/Hall-QR.png) and the A4 quotation link directly to https://shyamautsavhall.navdeepraushan.in/. The back of the business card includes this same QR image and the printed domain.
- [Business card artwork](business-card/shyama-utsav-hall-business-card.svg), [print PDF](business-card/shyama-utsav-hall-business-card.pdf) and [preview](business-card/shyama-utsav-hall-business-card-preview.png).

Other quotation files include design drafts, placement mockups and the reference image. The Windows PowerPoint script in quotation/work recreates the early draft only. Run it from that directory after installing the website dependencies. Edit the current PowerPoint directly for printing.

To rebuild the card on Windows, install Node, Chrome, Python and Playwright (npm install --no-save --package-lock=false playwright), then run build_card.py from the repository root. The preview script needs Pillow and the two PDF pages rendered as qa-1.png and qa-2.png in the card folder.
