if msvcrt.kbhit():
    key = msvcrt.getch().decode("utf-8")
    print(key)