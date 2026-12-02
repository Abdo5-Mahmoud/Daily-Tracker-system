# Workspace Governance & Asset Classification: Lilium Launch 🗄️📦

## 1. Governance Principles & Strict Non-Destructive Directive

In accordance with strict workspace management directives, **NO existing files or directories have been deleted, moved, or renamed**. 

Instead, this document establishes a definitive governance classification for all repository files and product media assets related to the Flora Home Lilium floral arrangement launch on Amazon Egypt (`FL-LILY-PARENT`, ASINs `B0HNFBPLGG`, `B0HNFC2MDD`, `B0HNF8SBZ7`).

---

## 2. File Status Classification Taxonomy

Each file in `store/` is evaluated under four operational tiers (legacy `Plant30cm`, `EasyShip`, and `data/` items are now archived under `store/archive/`):
- **`Active`**: Authoritative operational documentation governing the current Lilium launch.
- **`Historical`**: Past benchmark research, market scans, or general business roadmaps retained for institutional memory.
- **`Stale`**: Outdated drafts whose numbers, assumptions, or dates no longer reflect current operations.
- **`Unsafe for Current Lilium Launch`**: Documents containing contradictory pricing, incorrect fulfillment methods, or obsolete campaigns that would cause financial or operational damage if executed today.

### Master Document Governance Table
| File Relative Path | Launch Relevance | Governance Status | Explicit Rationale & Usage Warning |
| :--- | :--- | :--- | :--- |
| `amazon-operations/AMAZON_LILY_LAUNCH_CONTROL.md` | Lilium Launch | **`Active`** | Master operational control dashboard and gatekeeper. |
| `amazon-operations/AMAZON_LILY_LISTING_FACT_CHECK.md` | Lilium Launch | **`Active`** | Authoritative fact-check and claims compliance register. |
| `amazon-operations/AMAZON_LILY_UNIT_ECONOMICS_TEMPLATE.md` | Lilium Launch | **`Active`** | Current financial model requiring live Seller Central fee preview inputs. |
| `amazon-operations/AMAZON_LILY_PPC_LAUNCH_PLAN.md` | Lilium Launch | **`Active`** | 3-campaign automatic discovery ad protocol with 10 EGP/day cap. |
| `amazon-operations/FBA_SHIPMENT_INBOUND_RECORD_19PCS.md` | Lilium Launch | **`Active`** | Live operational record for shipment `FBA15MRGNQSG` (pickup 3 Nov 2026). |
| `amazon-operations/AMAZON_EGYPT_LISTING_BLUEPRINT_LILIUM_VASE.md` | Lilium Launch | **`Active (With Caveats)`** | Base listing copy; superseded in fulfillment method (states Easy Ship instead of FBA) and washable claim. |
| `amazon-operations/AMAZON_PPC_LAUNCH_CAMPAIGN_SPEC.md` | Plant30cm | **`Unsafe for Current Lilium Launch`** | Targets obsolete Plant30cm SKU, assumes 189 EGP price, and attempts manual exact targeting without search-term evidence. |
| `amazon-operations/EASY_SHIP_VS_FBA_MASTER_REPORT.md` | Plant30cm | **`Historical`** | Comparative economics study from September 2026 based on 189 EGP Plant30cm; useful as architectural benchmark only. |
| `packaging-and-suppliers/FLORA_HOME_PACKAGING_AND_PRICING_REPORT.md` | Mixed | **`Historical / Stale`** | Valuable for Nile Packaging factory supplier contacts and carton specs (34×21×12 cm), but pricing models (199 EGP) are stale. |
| `amazon-operations/AMAZON_MARKET_AUDIT_FLOWER_VASES.md` | Vases Category | **`Historical`** | Market gap analysis from September 2026 (`BOUQ-001` at 279 EGP); valid for understanding customer breakage pain points. |
| `market-intelligence/SPONSORED_ADS_COMPETITOR_RADAR.md` | Competitor PPC | **`Historical`** | Snapshot of competitor PPC bids from October 2, 2026. |
| `market-intelligence/AMAZON_PAGE_ONE_RADAR_LOG.md` | SERP Monitor | **`Historical`** | Live search results radar log from October 17–18, 2026. |
| `amazon-operations/AMAZON_EGYPT_LISTING_BLUEPRINT_PLANT_30CM.md` | Plant30cm | **`Stale`** | Listing copy for the legacy 30cm green plant; completely unrelated to active Lilium flower launch. |
| `amazon-operations/COMPETITOR_BEST_SELLERS_RESEARCH_EG_US.md` | Market Research | **`Historical`** | In-depth teardown of top 5 US and Egyptian competitors; valid background context. |
| `STORE_GROWTH_PLAN.md` | Local Retail | **`Historical`** | 6-pillar strategic roadmap for Artiflora local retail and multi-channel expansion. |

---

## 3. Product Media Assets Audit & Classification

Media files located in `store/store-marketing/AmazonProducts/2nd_P` have been thoroughly inspected and categorized under four visual audit standards:
- **`Listing-ready`**: High-resolution, properly isolated, compliant with Amazon image standards.
- **`Needs physical verification`**: Requires verification for AI-generated artifacts or lighting distortion.
- **`Source evidence`**: Raw workshop photos, packaging proof, or physical labeling records.
- **`Unrelated`**: Assets not belonging to the active Lilium catalog.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        2ND_P PRODUCT ASSET CLASSIFICATION MATRIX                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### Root Directory Assets (`store-marketing/AmazonProducts/2nd_P/`)
| File Name | File Size | Classification | Technical Assessment & Amazon Usage |
| :--- | :--- | :--- | :--- |
| `WhatsApp Image 2026-10-23 at 9.01.05 PM.jpeg` | 111.8 KB | **`Source evidence`** | Physical FNSKU barcode sheet resting on laptop keyboard + live Seller Central screen. Essential audit trail. |
| `WhatsApp Image 2026-10-23 at 9.01.05 PM (1).jpeg` | 148.5 KB | **`Source evidence`** | Printed ATS Partnered Carrier Master Shipping Label (`Box 1 of 2 - 8.2kg`, Order `FBA15MRGNQSG`, AWB `AEG3238380616`). |

---

### Variation 1 Assets: Bubble Pattern (`2nd_P/var1/`)
*Child ASIN: `B0HNFBPLGG` | SKU: `FL-LILY-BUBBLE-WHT` | FNSKU: `X002PYHMVR`*

| File Relative Path | Size | Classification | Technical Assessment & Amazon Usage |
| :--- | :--- | :--- | :--- |
| `var1/processed/hero_white_isolated.jpg` | 343.8 KB | **`Listing-ready`** | **Main Image (Slot 1)**: Pure white background (`RGB 255, 255, 255`), centered, realistic shadow, excellent contrast, compliant. |
| `var1/processed/diagrams.png` | 1.39 MB | **`Listing-ready`** | **Dimension Card (Slot 2)**: Callout arrows showing 12.5 cm pot height, 8.7 cm base width, and 30 cm total height. |
| `var1/processed/WhatsApp Image 2026-10-17 at 8.30.09 PM.jpeg` | 151.0 KB | **`Listing-ready`** | **Lifestyle Context (Slot 3)**: High-resolution authentic executive desk scene alongside laptop, notebook, pen, and coffee cup. |
| `var1/processed/Gemini_Generated_Image_sra6nnsra6nnsra6.jpeg` | 2.20 MB | **`Needs physical verification`** | AI-rendered upscale of the desk scene. Petal texture and keyboard key lettering appear slightly smoothed/hallucinated. Do not use over authentic photo. |
| `var1/packaging.jpeg` | 202.1 KB | **`Source evidence`** | Raw workshop photo of Bubble unit sealed inside multi-layer protective bubble wrap. |
| `var1/WhatsApp Image 2026-10-15 at 2.59.48 PM (1–5).jpeg` | ~70–110 KB | **`Source evidence`** | Raw mobile camera angles of assembled Bubble arrangement in workshop. Retain as source data. |
| `var1/WhatsApp Image 2026-10-15 at 2.59.49 PM (1).jpeg` | 93.3 KB | **`Source evidence`** | Raw mobile workshop photo. |

---

### Variation 2 Assets: Fluted Origami Pattern (`2nd_P/var2/`)
*Child ASIN: `B0HNF8SBZ7` | SKU: `FL-LILY-FLUTED-WHT` | FNSKU: `X002PYHKQJ`*

| File Relative Path | Size | Classification | Technical Assessment & Amazon Usage |
| :--- | :--- | :--- | :--- |
| `var2/processed/hero_white_isolated.jpg` | 329.5 KB | **`Listing-ready`** | **Main Image (Slot 1)**: Pure white background (`RGB 255, 255, 255`), sharp vertical origami fluting, gold ring clearly visible. |
| `var2/processed/diagrams.png` | 1.35 MB | **`Listing-ready`** | **Dimension Card (Slot 2)**: Proportional dimension card matching fluted pot specifications. |
| `var2/processed/WhatsApp Image 2026-10-17 at 8.28.21 PM (1).jpeg` | 183.9 KB | **`Listing-ready`** | **Lifestyle Context (Slot 3)**: Authentic desk setup featuring the Fluted variation next to laptop and notebook. |
| `var2/processed/packaging_bubble_isolated.jpg` | 327.5 KB | **`Listing-ready`** | **Packaging Security (Slot 4)**: Isolated white-background image showing the bubble-wrapped pot, proving transit protection. |
| `var2/packaging.jpeg` | 116.2 KB | **`Source evidence`** | Raw photo of bubble-wrapped fluted unit. |
| `var2/WhatsApp Image 2026-10-15 at 2.59.47 PM (2–3).jpeg` | ~80–117 KB | **`Source evidence`** | Raw workshop bench captures of Fluted arrangement. |
| `var2/WhatsApp Image 2026-10-15 at 2.59.48 PM.jpeg` | 85.6 KB | **`Source evidence`** | Raw workshop photo. |
| `var2/WhatsApp Image 2026-10-16 at 8.41.23 PM.jpeg` | 159.6 KB | **`Source evidence`** | Raw lighting test photo. |

---

### Variation 3 Assets: Diamond Honeycomb Pattern (`2nd_P/var3/`)
*Child ASIN: `B0HNFC2MDD` | SKU: `FL-LILY-DIAMOND-WHT` | FNSKU: `X002PYA6LF`*

| File Relative Path | Size | Classification | Technical Assessment & Amazon Usage |
| :--- | :--- | :--- | :--- |
| `var3/processed/hero_white_isolated.jpg` | 515.2 KB | **`Listing-ready`** | **Main Image (Slot 1)**: Pure white background (`RGB 255, 255, 255`), high definition diamond relief texture, centered, pristine. |
| `var3/processed/diagrams.png` | 2.14 MB | **`Listing-ready`** | **Dimension Card (Slot 2)**: High-resolution dimension diagram for the Diamond variation. |
| `var3/processed/WhatsApp Image 2026-10-17 at 8.28.21 PM.jpeg` | 166.3 KB | **`Listing-ready`** | **Lifestyle Context (Slot 3)**: Authentic desk setup featuring the Diamond textured pot. |
| `var3/packaging.jpeg` | 132.6 KB | **`Source evidence`** | Raw photo of bubble-wrapped diamond unit. |
| `var3/WhatsApp Image 2026-10-15 at 2.59.49 PM (2–4).jpeg` | ~90–95 KB | **`Source evidence`** | Raw workshop captures of Diamond variation. |
| `var3/WhatsApp Image 2026-10-15 at 2.59.50 PM (1–5).jpeg` | ~58–98 KB | **`Source evidence`** | Workshop lighting angle sequence. |
| `var3/WhatsApp Image 2026-10-15 at 2.59.51 PM.jpeg` | 103.1 KB | **`Source evidence`** | Workshop photo. |
| `var3/WhatsApp Image 2026-10-16 at 8.41.22 PM.jpeg` | 142.1 KB | **`Source evidence`** | Evening workshop lighting capture. |

---

## 4. Next Actions: Seller Central Manual Verification Checklist

The user must manually verify and confirm the following catalog media settings inside Seller Central (`Inventory > Manage All Inventory > Edit > Images`):

- [ ] **1. Main Hero Image Upload**:
  - For ASIN `B0HNFBPLGG`: Upload `var1/processed/hero_white_isolated.jpg` as MAIN.
  - For ASIN `B0HNF8SBZ7`: Upload `var2/processed/hero_white_isolated.jpg` as MAIN.
  - For ASIN `B0HNFC2MDD`: Upload `var3/processed/hero_white_isolated.jpg` as MAIN.
  - Confirm image zoom functions properly on amazon.eg (dimensions ≥ 1000px on longest side).
- [ ] **2. Secondary Image Sequence Upload**:
  - Upload `diagrams.png` to Slot 2 (PT01).
  - Upload respective authentic `WhatsApp` lifestyle desk image to Slot 3 (PT02).
  - For Fluted ASIN, upload `packaging_bubble_isolated.jpg` to Slot 4 (PT03).
- [ ] **3. Reject AI Hallucinations**:
  - Ensure `Gemini_Generated_Image_sra6nnsra6nnsra6.jpeg` is **NOT** uploaded to Seller Central to avoid policy warnings regarding synthetic product representations.
- [ ] **4. Check Image Suppression Dashboard (`Performance > Account Health > Listing Policy Violations`)**:
  - Confirm zero image quality suppression alerts exist across the 3 child listings.
