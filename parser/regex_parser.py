import re


class RegexParser:

    def search(self, pattern, text):
        m = re.search(pattern, text, re.I)
        return m.group(1).strip() if m and m.lastindex else (m.group().strip() if m else None)

    def parse(self, text):

        data = {}

        data["policy_number"] = self.search(
            r"Policy\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)", text
        )

        data["phone"] = self.search(
            r"(\+?\d[\d\s\-]{8,15})", text
        )

        data["email"] = self.search(
            r"[\w\.-]+@[\w\.-]+\.\w+", text
        )

        data["total_premium"] = self.search(
            r"Total\s*Premium\s*[:\-]?\s*([\d,\.]+)", text
        )

        data["service_tax"] = self.search(
            r"(?:Service\s*Tax|GST)\s*[:\-]?\s*([\d,\.]+)", text
        )

        data["sum_assured"] = self.search(
            r"Sum\s*Assured\s*[:\-]?\s*([\d,\.]+)", text
        )

        data["premium_mode"] = self.search(
            r"Premium\s*Mode\s*[:\-]?\s*(\w+)", text
        )

        return data
