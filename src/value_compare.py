class ValueCompare:
    @staticmethod
    def compare_values(main_value: float, second_value: float, higher_is_better: bool,
                       negative_is_always_worse: bool = False) -> bool | None:

        if main_value is None and second_value is None:
            return None
        if main_value is None:
            return False
        if second_value is None:
            return True

        if main_value == second_value:
            return None

        if negative_is_always_worse:
            if main_value < 0 <= second_value:
                return False
            if main_value >= 0 > second_value:
                return True

        if higher_is_better:
            return main_value > second_value
        else:
            return main_value < second_value