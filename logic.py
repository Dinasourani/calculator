class Calc:
    def init(self, num1, operator, num2):
        self.num1 = int(num1)
        self.num2 = int(num2)
        self.operator = operator


class Login:
    def init(self):
        self.history = []

    def parse(self, inputt):
        lst = []
        num = ""

        for ch in inputt:
            if ch.isdigit():
                num += ch
            else:
                if num != "":
                    lst.append(int(num))
                    num = ""
                lst.append(ch)

        if num != "":
            lst.append(int(num))

        return lst

    def hesab(self, lst):

        # مرحله 1: * و /
        i = 1
        while i < len(lst):

            if lst[i] in ("*", "/"):

                calc = Calc(lst[i - 1], lst[i], lst[i + 1])

                if calc.operator == "*":
                    result = calc.num1 * calc.num2
                else:
                    result = calc.num1 / calc.num2

                lst[i - 1] = result
                del lst[i:i + 2]
                i = 1
            else:
                i += 1

        # مرحله 2: + و -
        result = lst[0]

        for i in range(1, len(lst), 2):

            calc = Calc(result, lst[i], lst[i + 1])

            if calc.operator == "+":
                result += calc.num2
            elif calc.operator == "-":
                result -= calc.num2

        self.history.append(result)
        return result

    def save_history(self):
        with open("history.txt", "w") as f:
            for item in self.history:
                f.write(str(item) + "\n")

    def load_history(self):
        with open("history.txt", "r") as f:
            return f.readlines()