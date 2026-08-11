class Solution:

    def smallestNumber(self, num: str, t: int) -> str:

        a = b = c = d = 0
        term = t
        while term % 2 == 0:
            a += 1
            term //= 2
        while term % 3 == 0:
            b += 1
            term //= 3
        while term % 5 == 0:
            c += 1
            term //= 5
        while term % 7 == 0:
            d += 1
            term //= 7

        if term > 1:
            return "-1"

        FACTORS = {
            "1": (0, 0, 0, 0),
            "2": (1, 0, 0, 0),
            "3": (0, 1, 0, 0),
            "4": (2, 0, 0, 0),
            "5": (0, 0, 1, 0),
            "6": (1, 1, 0, 0),
            "7": (0, 0, 0, 1),
            "8": (3, 0, 0, 0),
            "9": (0, 2, 0, 0),
        }


        def get_greedy_digits(req_a, req_b, req_c, req_d):
            digits = []
            digits.extend([5] * req_c)
            digits.extend([7] * req_d)

            n9, rem_b = req_b // 2, req_b % 2
            n8, rem_a = req_a // 3, req_a % 3

            digits.extend([9] * n9)
            digits.extend([8] * n8)

            if rem_b == 1 and rem_a == 2:
                digits.extend([2, 6])
            elif rem_b == 1 and rem_a == 1:
                digits.append(6)
            elif rem_b == 1 and rem_a == 0:
                digits.append(3)
            elif rem_b == 0 and rem_a == 2:
                digits.append(4)
            elif rem_b == 0 and rem_a == 1:
                digits.append(2)

            return digits


        def build_suffix(rem_len, req_a, req_b, req_c, req_d):
            digits = get_greedy_digits(req_a, req_b, req_c, req_d)
            ones_needed = rem_len - len(digits)
            if ones_needed < 0:
                return None
            res = [1] * ones_needed + digits
            res.sort()
            return "".join(map(str, res))


        if "0" not in num:
            cur_a = cur_b = cur_c = cur_d = 0
            for ch in num:
                f2, f3, f5, f7 = FACTORS[ch]
                cur_a, cur_b, cur_c, cur_d = (
                    cur_a + f2,
                    cur_b + f3,
                    cur_c + f5,
                    cur_d + f7,
                )
            if cur_a >= a and cur_b >= b and cur_c >= c and cur_d >= d:
                return num


        N = len(num)
        pref_a, pref_b, pref_c, pref_d = (
            [0] * (N + 1),
            [0] * (N + 1),
            [0] * (N + 1),
            [0] * (N + 1),
        )
        has_zero = [False] * (N + 1)

        for i in range(N):
            has_zero[i + 1] = has_zero[i] or (num[i] == "0")
            if not has_zero[i + 1]:
                f2, f3, f5, f7 = FACTORS[num[i]]
                pref_a[i + 1], pref_b[i + 1], pref_c[i + 1], pref_d[i + 1] = (
                    pref_a[i] + f2,
                    pref_b[i] + f3,
                    pref_c[i] + f5,
                    pref_d[i] + f7,
                )

        for i in range(N - 1, -1, -1):
            if has_zero[i]:
                continue

            rem_a, rem_b = max(0, a - pref_a[i]), max(0, b - pref_b[i])
            rem_c, rem_d = max(0, c - pref_c[i]), max(0, d - pref_d[i])
            rem_len = N - 1 - i

            for d_curr in range(int(num[i]) + 1, 10):
                f2, f3, f5, f7 = FACTORS[str(d_curr)]
                suf = build_suffix(
                    rem_len,
                    max(0, rem_a - f2),
                    max(0, rem_b - f3),
                    max(0, rem_c - f5),
                    max(0, rem_d - f7),
                )
                if suf is not None:
                    return num[:i] + str(d_curr) + suf


        target_len = max(N + 1, len(get_greedy_digits(a, b, c, d)))
        return build_suffix(target_len, a, b, c, d)