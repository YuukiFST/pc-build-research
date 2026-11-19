# 05 · Pichau and TerabyteShop: 750 W power supply prices

- **Source:** four store product pages the user sent (one Pichau, three TerabyteShop); the Pichau link carried an affiliate code (`affiliated_code=378a65`), dropped when reading
- **Read on:** 2026-11-19, through the user's Chrome (TerabyteShop refuses `curl` with HTTP 403)
- **Author:** the stores themselves; they sell the products, so the pages are price quotes, not reviews
- **Raw data:** `sources/sheets/20261119_psu-750w-store-prices/prices.tsv`

## Prices

| Unit | Part number | Rating (store page) | Store | List (R$) | **PIX (R$)** | Card (R$) | Warranty | Promotion and stock |
|---|---|---|---|---|---|---|---|---|
| Thermalright SG-750S | TR-SG750S | 80 Plus Gold, ATX 3.1, PCIe 5.1 | Pichau | 776.67 | **339.99** | 399.99 (12x 33.33) | 12 months | Black Friday, 11 days left; 30 available |
| Cooler Master MWE Gold 750 V3 | MPE-7506-ACAG-BBR | 80 Plus Gold, ATX 3.1 | TerabyteShop | 649.90 | **369.99** | 435.28 (12x 36.27) | **60 months** | Black November, 3 days left; 44 left, 2,405 sold |
| be quiet! System Power 11 U 750W | BP012U2 | 80 Plus **Bronze**, ATX 3.1 | TerabyteShop | 583.90 | **379.99** | 447.05 (12x 37.25) | **60 months** | Black November, 3 days left; 3 left |
| XPG Kyber 750W | KYBER750G-BKCTW | 80 Plus Gold, Cybenetics Gold, ATX 3.1 | TerabyteShop | 659.99 | **389.99** | 458.81 (12x 38.23) | 12 months | Black November, 3 days left; 4 left |

## Against the current picks (sheet 02, meupc.net, same day)

| Unit | PIX (R$) | vs Pichau Cluster 750W (R$ 445.99) | Bench test in this repo |
|---|---|---|---|
| Thermalright SG-750S | 339.99 | -106.00 (-23.8%) | none |
| Cooler Master MWE Gold 750 V3 | 369.99 | -76.00 (-17.0%) | none; other MWE models only (videos 104, 101, 122) |
| be quiet! System Power 11 U 750W | 379.99 | -66.00 (-14.8%) | none |
| XPG Kyber 750W | 389.99 | -56.00 (-12.6%) | none for this ATX 3.1 model; an earlier Kyber 750 failed TecLab (videos 93, 99) |
| Gamemax GX700 (pick, value) | 379.99 | -66.00 | video 112 |
| Rise Mode Zeus 650 (pick, value) | 354.90 | -91.09 | video 106 |

## Relevance to the build

- All four cost less than the Pichau Cluster 750W, and the MWE Gold 750 V3 and System Power 11 carry a 5-year warranty against the Cluster's 1 year at review (video 97).
- None has a bench test here, so none can replace the Cluster as the hot-room pick, which rests on its measured 69-75°C hotspot (video 97).
- XPG Kyber: TecLab's earlier Kyber 750 shut down repeatedly by over-temperature at 100% load with a hotspot near 149-150°C, and carried 85°C primary capacitors advertised as 105°C (videos 93, 99); the Kyber 850 lost ripple control at 50°C / 90 V (video 109).
  Whether the ATX 3.1 KYBER750G-BKCTW changed those parts is unknown.
- Cooler Master MWE: the MWE 650 White passed TecLab with 70 mV ripple at 800 W (video 104) and an MWE 650 Bronze passed (video 122), but an unnamed MWE burned in overload after passing 100-110% (video 101); none of these is the Gold 750 V3 (inference that results do not transfer).
- be quiet! System Power 11 is Bronze: more heat at the same load than the Gold units (general knowledge).
