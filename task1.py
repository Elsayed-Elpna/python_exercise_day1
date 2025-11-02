while True :
  print("hello to my app for convert temperature")
  print("1. for celsius to fahrenheit")
  print("2. for fahrenheit to celsius")
  print("3. for celsius to kelvin")
  print("4. for kelvin to celsius")
  print("5. for exit")

    
  

  temperature = int(input("Enter the temperature: ").strip())
  if temperature == 0:
    print("****pls enter right value ****")
    continue
  elif temperature < 0:
    print("****pls enter right value ****")
    continue  

  menu_choice = int(input("Enter your choice: ").strip())
  if menu_choice == 1: 
    print(f"{temperature * 1.8 + 32} fahrenheit")
  elif menu_choice == 2:
    print(f" {((temperature - 32) / 1.8)} celsius")
  elif menu_choice == 3:
    print(f" {temperature + 273.15} kelvin")
  elif menu_choice == 4:
    print(f" {temperature - 273.15} celsius")
  elif menu_choice == 5:
    break
  else:
    print("pls enter right value")
  

  
