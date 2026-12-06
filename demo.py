from validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

results1 = validator1.validate_positive_integers(['5', '-2', '0', 'hello', '10'])
validator1.display_message()
print(results1)

results2 = validator2.validate_positive_integers(['3', '2.5', '-4', '8',])
validator2.display_message()
print(results2)