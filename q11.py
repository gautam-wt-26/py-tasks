def example():
    try:
        try:
            x = 10 / 0
        except ZeroDivisionError:
            print("Inner: division error")

        lst = [1, 2]
        print(lst[5])

    except IndexError:
        print("Outer: index error")
    except Exception as e:
        print("General error:", e)

example()