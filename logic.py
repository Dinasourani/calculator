class Calc:
    def __init__(self, num1, operator, num2):
        self.num1 = float(num1)
        self.num2 = float(num2)
        self.operator = operator


class Login:
    def __init__(self):
        self.history = []

    # -----------------------------
    # تبدیل رشته به لیست
    # -----------------------------
    def parse(self, inputt):
        lst = []
        num = ""

        for ch in inputt:
            if ch.isdigit():
                num += ch
            else:
                if num != "":
                    lst.append(float(num))
                    num = ""
                if ch in "+-*/":
                    lst.append(ch)

        if num != "":
            lst.append(float(num))

        return lst

    # -----------------------------
    # محاسبه
    # -----------------------------
    def hesab(self, lst):

        # مرحله 1: * و /
        i = 1
        while i < len(lst) - 1:

            if lst[i] in ("*", "/"):

                calc = Calc(lst[i - 1], lst[i], lst[i + 1])

                if calc.operator == "*":
                    result = calc.num1 * calc.num2
                else:
                    result = calc.num1 / calc.num2 if calc.num2 != 0 else 0

                lst[i - 1] = result
                del lst[i:i + 2]

                i = 1
            else:
                i += 1

        # مرحله 2: + و -
        result = lst[0]

        for i in range(1, len(lst) - 1, 2):

            calc = Calc(result, lst[i], lst[i + 1])

            if calc.operator == "+":
                result += calc.num2
            elif calc.operator == "-":
                result -= calc.num2

        self.history.append(result)
        return result

    # -----------------------------
    # ذخیره تاریخچه
    # -----------------------------
    def save_history(self,result,expression):
        with open("history.txt", "w") as f:
            for item in self.history:
                f.write(str(item) + "\n")

    # -----------------------------
    # خواندن تاریخچه
    # -----------------------------
    def load_history(self):
        try:
            with open("history.txt", "r") as f:
                return f.readlines()
        except FileNotFoundError:
            return []
