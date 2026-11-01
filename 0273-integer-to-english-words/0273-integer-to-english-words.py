class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        one = [
            "",
            "One",
            "Two",
            "Three",
            "Four",
            "Five",
            "Six",
            "Seven",
            "Eight",
            "Nine",
            "Ten",
            "Eleven",
            "Twelve",
            "Thirteen",
            "Fourteen",
            "Fifteen",
            "Sixteen",
            "Seventeen",
            "Eighteen",
            "Nineteen",
        ]

        ten = [
            "",
            "",
            "Twenty",
            "Thirty",
            "Forty",
            "Fifty",
            "Sixty",
            "Seventy",
            "Eighty",
            "Ninety",
        ]

        def word(n):
            if n < 20:
                return one[n]
            if n < 100:
                return ten[n // 10] + (" " + one[n % 10] if n % 10 else "")
            return one[n // 100] + " Hundred" + (" " + word(n % 100) if n % 100 else "")

        ans = []
        for v, name in [
            (1000000000, "Billion"),
            (1000000, "Million"),
            (1000, "Thousand"),
            (1, ""),
        ]:
            if num >= v:
                x = num // v
                ans.append(word(x) + (" " + name if name else ""))
                num %= v

        return " ".join(ans)
