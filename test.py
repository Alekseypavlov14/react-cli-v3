import os

# test creation
os.system("py react.py c MyButton ./_test") 

os.system("py react.py c MyButton1 ./_test -l=js -s=css -v=plain")
os.system("py react.py c MyButton2 ./_test -l=js -s=css -v=modules")
os.system("py react.py c MyButton3 ./_test -l=js -s=scss -v=plain")
os.system("py react.py c MyButton4 ./_test -l=js -s=scss -v=modules")

os.system("py react.py c MyButton5 ./_test -l=ts -s=css -v=plain")
os.system("py react.py c MyButton6 ./_test -l=ts -s=css -v=modules")
os.system("py react.py c MyButton7 ./_test -l=ts -s=scss -v=plain")
os.system("py react.py c MyButton8 ./_test -l=ts -s=scss -v=modules")

# test creation a duplicate
os.system("py react.py c MyButton ./_test") 

# test renaming
os.system("py react.py c OldNamedComponent ./_test") 

os.system("py react.py c OldNamedComponent1 ./_test -l=js -s=css -v=plain")
os.system("py react.py c OldNamedComponent2 ./_test -l=js -s=css -v=modules")
os.system("py react.py c OldNamedComponent3 ./_test -l=js -s=scss -v=plain")
os.system("py react.py c OldNamedComponent4 ./_test -l=js -s=scss -v=modules")

os.system("py react.py c OldNamedComponent5 ./_test -l=ts -s=css -v=plain")
os.system("py react.py c OldNamedComponent6 ./_test -l=ts -s=css -v=modules")
os.system("py react.py c OldNamedComponent7 ./_test -l=ts -s=scss -v=plain")
os.system("py react.py c OldNamedComponent8 ./_test -l=ts -s=scss -v=modules")

os.system("py react.py r OldNamedComponent ./_test NewNamedComponent") 

os.system("py react.py r OldNamedComponent1 ./_test NewNamedComponent1")
os.system("py react.py r OldNamedComponent2 ./_test NewNamedComponent2")
os.system("py react.py r OldNamedComponent3 ./_test NewNamedComponent3")
os.system("py react.py r OldNamedComponent4 ./_test NewNamedComponent4")

os.system("py react.py r OldNamedComponent5 ./_test NewNamedComponent5")
os.system("py react.py r OldNamedComponent6 ./_test NewNamedComponent6")
os.system("py react.py r OldNamedComponent7 ./_test NewNamedComponent7")
os.system("py react.py r OldNamedComponent8 ./_test NewNamedComponent8")

# test renaming to a duplicate
os.system("py react.py c FirstComponent ./_test") 
os.system("py react.py c SecondComponent ./_test")
os.system("py react.py r SecondComponent ./_test FirstComponent")
