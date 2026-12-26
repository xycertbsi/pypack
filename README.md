# pypack
A simple package manager writen in pure python.<br>
Core idea: create a python project and pack it easily!

## Using
### Building

Create a file, name it as: `pypack_package.toml` then follow down below: <br>
### **In Main_file by default is gona search for main.py!**
**Examples are in the examples/ folder!**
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
**Example:**
```bash
$ python3 pypack.py build examples/demo_package1/
[-] --- Packaging: examples/demo_package1
[-] Checking examples/demo_package1/pypack_package.toml...
[-] Extracted information: 
Name: test-pack
Description: Pack tester
Version: 1.0
Creator: xycert
Required Python version: 3.14>=
[!] --- Package: examples/demo_package1 -> test-pack_1.0.zip
[!] Now its ready to run! pypack run test-pack_1.0.zip
```

### Running
If you have a packaged/builded down project you can run it!
```
python3 pypack.py run test-pack_1.0.zip
```
**Example:**
```bash
$ python3 pypack.py run test-pack_1.0.zip
[-] --- Unpacking: test-pack_1.0.zip...
[-] Done unpacking...
[-] Checking pypack_package.toml...
[-] Creating venv: test-pack_1.0_venv
The template package is installed and run down!
```

You can run extracted/not builded down projects too!
```
python3 pypack.py run my_project
```
**Example:**
```bash
$ python3 pypack.py run test-pack_1.0
[-] Skipping unpacking.
[-] Checking pypack_package.toml...
The template package is installed and run down!
```