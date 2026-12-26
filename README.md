# pypack
A simple package manager writen in pure python.<br>
Core idea: create a python project and pack it easily!

## Using
### Building

Create a file, name it as: `pypack_package.toml` then follow down below: <br>
### **In Main_file by default is gona search for main.py!**

```toml
[info]
# These all the required informations
Name = "test-pack"
Description = "Pack tester"
Version = "1.0"
Creator = "xycert"
Python_version = "3.14>="
# These are optional:
#Main_file = "main.py"

# If the software not using any sort of pypi package you not need to write it down:
#pypi_depends = []
```
Build it:
```
python3 pypack.py build my_project
```
Result:
```bash
[-] --- Packaging: test-pack_1.0
[-] Checking test-pack_1.0/pypack_package.toml...
[-] Extracted information: 
Name: test-pack
Description: Pack tester
Version: 1.0
Creator: xycert
Required Python version: 3.14>=
[!] --- Package: test-pack_1.0 -> test-pack_1.0.zip
[!] Now its ready to run! pypack run test-pack_1.0.zip
```