class UserInputValidator:
    def validate_positive_integers(self, values):
        results = []

        for value in values:
            if value.isdigit():
                number = int(value)

                if number > 0:
                    results.append(number)

        return results

    def display_message(self):
        print("Validation completed.")
