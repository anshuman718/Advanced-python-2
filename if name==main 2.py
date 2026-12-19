import importlib.util
from pathlib import Path

file_path = Path(__file__).with_name("if name==main.py")
spec = importlib.util.spec_from_file_location("if_name_main", file_path)
main_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_mod)

# Example: call something defined in that file
# main_mod.your_function()

main_mod.greatest_of_all_time()

# IT WILL NOT ONLY PRINT "muhammad Ali" BUT ALSO PRINT THE CONTENTS OF THE ROOT DIRECTORY AND "James bond" BECAUSE THE CODE IN if name==main.py IS EXECUTED WHEN IMPORTED.
# But after we used if ("__name__" == '__main__'): main() in if name==main.py, it will only print "Muhammad Ali" because the main function will not be executed when imported.
main_mod.main()  # This will call the main function from the imported module