def main():
    name = (input("What is your name? ")).title().strip()
    print("Hello " + name + "!")
    height = float(input("what is your height(in meter)? "))
    print("OK")
    weight = float(input("what is your weight (in Kg)? "))
    print("Okay")
    f = height * height
    e = round(weight / f, 2)
    if e < 18.5:
        print(f"{name}, Work on your health. \n You are underweight. \n Your BMI is,{e}")

    elif 18.5 <= e <= 24.9:
        print(f"{name}, Congratulation\n You are healthy. \n Your BMI is,{e}")
    elif 25.0 <= e <= 29.9:
        print(f"{name}, Work on your health \n You are Over weight \n Your BMI is,{e}")
    else:
        print(f"{name}, Work on your health\n You are Obese \n Your BMI is,{e}")
    v = input("Do you want to see BMI table (yes/no)? ")

    if v == "yes":
        print("Underweight: Below 18.5.\n Healthy weight: 18.5–24.9.\n Overweight: 25.0–29.9.\n Obese: 30.0 and above.")


main()
