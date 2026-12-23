class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i, op in enumerate(operations):
            match op:
                case '+':
                    record.append(int(record[-1]) + int(record[-2]))
                case 'C':
                    record.pop()
                case 'D':
                    record.append(int(record[-1])*2)
                case _:
                    record.append(int(op))
        return sum(record)