# Hall bookings

The public website links to [Login](https://rms.navdeepraushan.in/login) in Rent Desk. RMS owns authentication, availability, bookings and deposits. The public site stores no customer records or login credentials.

1. Customers sign in or [create a customer account](https://rms.navdeepraushan.in/user/signup). After login, select **Hall bookings**. Give staff the account email and the 12-character reference shown there. The reference changes at midnight in India. Never provide a password.
2. Staff with hall management access open [Party Hall Bookings](https://rms.navdeepraushan.in/admin/party-halls) and select the EKANGAR DIH branch. Before the first booking, add Shyama Utsav Hall once with the confirmed guest capacity.
3. Select the hall, enter the organiser, account email, reference, guest count, start and end times in IST, charge and deposit. Confirm the booking and check for **Portal linked**. Incorrect references prevent the booking from being saved. Leave both account fields empty only for walk-ins. This version links accounts at creation only.
4. Customers see their linked records in the overview and Hall bookings section, including status changes. Staff can complete or cancel bookings from RMS.

## Deployment

Apply the RMS migration 2026_12_21_000001_create_hall_booking_accounts_table after a verified database backup, then release the RMS code before publishing the website link. Never reset the production database. For rollback, restore the previous website release and RMS code while retaining the account links table and its data.

Keep HTTPS active at https://shyamautsavhall.navdeepraushan.in/ for printed cards. Redirect that address if the public site moves.

## Quotation services

In RMS, select EKANGAR DIH and open Party Halls, Hall Bookings. Expand Quotation services beneath Shyama Utsav Hall, tick the offered items and save. Empty selections hide the section. The original A4 quotation remains a blank checklist.

The website reads the bilingual selection from HALL_SERVICES_FILE on each request. The local release uses the RMS private storage file hall-services/1-1.json for branch 1, hall 1. Only that selection is displayed. If moving hosts, provide the same file through a read-only mount and set the variable in the runtime environment. Changes to the file need no rebuild.
