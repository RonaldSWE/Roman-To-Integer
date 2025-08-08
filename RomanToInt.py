def romanToInt(romanInput):
    #! All roman unit with integer equivalent values
    roman = {"M": 1000,
            "D": 500,
            "C": 100,
            "L": 50,
            "X": 10,
            "V": 5,
            "I": 1}
    
    #! Result
    resultInt = 0

    #! Go from 0 to len-1 if integer equivalent is greater than
    #! the next element then add it else subtract it

    for i in range(0, len(romanInput) - 1):
        if roman[romanInput[i]] < roman[romanInput[i + 1]]:
            resultInt -= roman[romanInput[i]]
        else:
            resultInt += roman[romanInput[i]]
    return resultInt + roman[romanInput[-1]]

#! Take roman as input from user
roman = input("Enter roman numeral(Pls only capitals): ")

#! Print the integer
print(f"Integer equivalent is: {romanToInt(roman)}")