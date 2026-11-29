day=input("day>>")
match day:
    case "monday":
        print("it is a start in week")
    case "friday":
         print("day is almost weekend")
    case "saturday"|"sunday":
          print("it is weekend")
    case _:
         print("it is another week day")
            
            
        