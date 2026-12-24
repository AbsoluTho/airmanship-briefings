# Information missing or to check against the manuals

Open items for the Misc Key Topics pages. Tick an item when the manual page has been checked and the topic corrected.

- Started: 24 December 2026, version 1.73.0
- "Page" is the topic and page number in the app
- "Send" is the manual page needed to close the item

## Priority: wrong, missing or contradictory

- [ ] **VMO / MMO**
  - Page: none, left off on purpose (still in the full text, 8.3 Characteristic speeds)
  - Problem: the notes give 250 to 280 kt and M 0.76, which look like turbulence speeds
  - Send: FCOM Limitations, speeds, for CEO and NEO
- [ ] **EGT overlimit during engine start**
  - Page: Engine Start, Taxi and Parking, page 2 (value left off)
  - Problem: the notes say around 400 °C, which looks low
  - Send: FCOM Limitations, engine EGT limits, for CEO and NEO
- [ ] **LVTO minima, 200 m and 150 m**
  - Page: Low Visibility and Minima, page 7
  - Problem: both lines show the same runway lights, so one is probably incomplete
  - Send: OM-A 8.12.2.6 table
- [ ] **Alternate planning minima, first row**
  - Page: Flight Planning and Fuel, page 9
  - Problem: the visibility is not clear: 1 SM / 1,600 m, +800 m, 700 m outside the KSA
  - Send: OM-A table 8.1.6.5-1
- [ ] **NDB approaches**
  - Page: Approach Techniques, page 6
  - Problem: a lowest MDH of 300 ft is given, but NDB is not in the authorised list
  - Send: OM-A 8.9.27.6.11 and the OM-A 8 aerodrome operating minima
- [ ] **Weight version WV52**
  - Page: Aircraft Data, page 3
  - Problem: the notes do not say if it is CEO or NEO
  - Send: fleet list, or the FCOM / loadsheet of each type

## Based on line notes only: confirm

- [ ] **Upset recovery: angles and steps**
  - Page: Windshear and Upset, pages 9 to 12
  - Send: FCTM upset recovery and eQRH stall recovery
- [ ] **Overweight landing: the 5 percent rule**
  - Page: Takeoff, Landing and Runway, page 11
  - Send: eQRH / FCOM overweight landing
- [ ] **Hung start: EGT around 140 °C**
  - Page: Engine Start, Taxi and Parking, page 3
  - Send: FCOM engine start faults
- [ ] **Aircraft documents, check intervals and notices**
  - Page: ATL and Aircraft Documents, pages 2 and 3
  - Send: OM-A or GMM list of documents, and validity of the checks and notices
- [ ] **Special passengers: pregnancy, minors, wheelchairs, infants, animals**
  - Page: Security and Special Passengers, pages 8 to 11
  - Send: OM-A 8 carriage of special categories of passengers
- [ ] **Takeoff RVR 175 m outside the KSA**
  - Page: Low Visibility and Minima, page 2
  - Send: OpSpecs or bulletin
- [ ] **SIC under 100 h: visibility ¾ mile or 1,200 m**
  - Page: Command and Responsibilities, page 4
  - Send: OM-A 8.9.27.7.4
- [ ] **PIC-only airports, category B and C**
  - Page: Command and Responsibilities, page 6
  - Send: OM-C airport categories
- [ ] **TIBA: listening time and broadcast points**
  - Page: Airspace and Navigation, page 6
  - Problem: 5 min in the OM-A, 10 min in the notes
  - Send: Jeppesen or AIP TIBA pages
- [ ] **Aircraft dimensions, CEO and NEO**
  - Page: Aircraft Data, page 2
  - Send: FCOM DSC-20 principal dimensions
- [ ] **RVSM ground check: 20 ft between PFDs, 100 ft standby**
  - Page: Airspace and Navigation, page 2
  - Send: FCOM SOP altimeter tolerances

## Can change or waiting for an update

- [ ] **OEBs in force** (list of 12 September 2026)
  - Page: MEL, CDL and OEB, page 15
  - Send: current eQRH OEB list
- [ ] **MEL repair intervals and extensions**
  - Page: MEL, CDL and OEB, page 8
  - Send: MEL MI-00-05
- [ ] **De-icing worksheet, winter 2026/2027**
  - Page: De-icing Step by Step, all pages (based on winter 2025/2026)
  - Send: current worksheet and HOT tables
- [ ] **CAT II and LVTO authorisation**
  - Page: Low Visibility and Minima, index and page 11
  - Problem: the OM-A still says not authorised, update pending
  - Send: updated OM-A 8.12.2 and 8.1.5.2.1
- [ ] **New OFP after a ZFW increase**
  - Page: Flight Planning and Fuel, page 6
  - Problem: 1,000 kg in OM-A 8.1.9, 3,000 kg in the notes
  - Send: OM-A 8.1.9
- [ ] **ETD change: tolerance in minutes**
  - Page: Dispatch Release Amendments, page 4
  - Problem: the OM-A sections give no tolerance
  - Send: FDO answer or IOCC manual
- [ ] **One-engine taxi without APU**
  - Page: Aircraft Data, page 8
  - Problem: the eQRH lists it under Fire protection
  - Send: FCOM one-engine taxi
- [ ] **Autoflight mode logic: RWY TRK, constraint colours, CLB / DES**
  - Page: Automation and Flight Guidance, pages 5 to 9
  - Send: FCOM DSC-22 flight guidance

## Notes

- This repository is public: no photos of manual pages here. Send them in the chat.
- When an item is closed, correct the page in `tools/priority-pages`, correct the full text in `index.html`, and raise `PAGES_VERSION` in `sw.js` so devices download the new image.
