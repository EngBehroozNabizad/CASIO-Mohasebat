# FX-CG50 engineering calculator test menu
# Each module exposes run(); imports are cached, but run() is called every time.

def pause():
    try:
        input("Press EXE to return to menu: ")
    except (EOFError, KeyboardInterrupt):
        print("PAUSE SKIPPED")


def run_module(choice):
    try:
        if choice == "1":
            import test00
            test00.run()
        elif choice == "2":
            import math01
            math01.run()
        elif choice == "3":
            import mat3
            mat3.run()
        elif choice == "4":
            import beam03
            beam03.run()
        else:
            print("Invalid selection")
    except ImportError as err:
        print("MODULE IMPORT ERROR")
        print(err)
    except KeyboardInterrupt:
        print("PROGRAM INTERRUPTED")
    except EOFError:
        print("INPUT INTERRUPTED")
    except Exception as err:
        print("PROGRAM ERROR")
        print(err)


def run():
    while True:
        print("")
        print("FX-CG50 TEST MENU")
        print("1 - Self test")
        print("2 - Math and input")
        print("3 - 3x3 matrix solver")
        print("4 - Beam equilibrium demo")
        print("0 - Exit")

        try:
            choice = input("Select 0-4: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("Menu stopped")
            return

        if choice == "0":
            print("EXIT")
            return

        if choice not in ("1", "2", "3", "4"):
            print("Invalid selection")
            pause()
            continue

        run_module(choice)
        pause()


# Casio Python launches selected scripts through an import statement.
# Direct invocation is intentional; do not wrap this in __name__ == "__main__".
run()
