# Insurance Document Financial Field Parser

---

# Objective

The objective of this assignment is to design and implement an automated parser capable of extracting important financial and policy-related fields from insurance documents provided in multiple formats such as:

- PDF (text-based)
- Scanned PDF
- Images (JPG/PNG)

The system should reliably identify and extract structured information and return it in machine-readable format (JSON).

---

#  Document 1 — Parsing Approach

## Overall Strategy

Insurance documents are semi-structured rather than fully structured.  
Therefore, a single technique (only NLP) is not reliable.

To ensure **high accuracy, robustness, and scalability**, I designed a **Hybrid Parsing Architecture** combining:

1. Text Extraction
2. Regex + Rule-based Matching
3. NLP (Named Entity Recognition)

---

# Step 1 — Text Extraction

Different documents store text differently:

| Type | Method Used |
|-------|-------------|
| Normal PDF | pdfplumber |
| Complex PDF | PyMuPDF |
| Scanned PDF/Image | OCR (Tesseract) |

### Why multiple extractors?
Some PDFs do not contain embedded text. OCR ensures extraction works even for scanned documents.

Flow:

pdfplumber → if empty → PyMuPDF → if empty → OCR

---

# Step 2 — Regex / Rule-Based Parsing (Primary Method)

Most insurance fields follow predictable patterns:

Examples:
- Policy Number → alphanumeric format
- Email → standard pattern
- Phone → digits
- Premium → currency/number
- Tax → numeric

### Fields extracted using Regex:

- Policy Number
- Phone
- Email
- Premium Amounts
- Tax Amounts
- Dates

### Why Regex?

Advantages:
Very fast  
Deterministic  
High precision  
No external API cost  
Perfect for structured fields  

Regex is ideal for predictable financial formats.


# Step 4 — NLP (spaCy)

Used for:

- Organization names
- Person names
- Addresses

### Why NLP?
Regex cannot reliably capture semantic entities like company names.

spaCy Named Entity Recognition helps extract:
- ORG
- PERSON
- DATE