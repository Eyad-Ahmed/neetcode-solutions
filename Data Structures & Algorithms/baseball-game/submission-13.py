class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i, op in enumerate(operations):
            if self.is_int(op):
                record.append(int(op))
            else:
                match op:
                    case '+':
                        record.append(int(record[-1]) + int(record[-2]))
                    case 'C':
                        record.pop()
                    case 'D':
                        record.append(int(record[-1])*2)
                    case _:
                        raise NotImplementedError(f'Invalid Operation "{op}" given!')
        return sum(record)

    @classmethod
    def is_int(cls, n : str):
        try:
            int(n)
            return True
        except ValueError:
            return False