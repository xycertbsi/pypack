import sys
import shutil
import tomllib
import os
import json

import venv
import subprocess

# cheat sheet:
# argv[0] = <file.py>
# argv[1] = <file.py> <this1>
# argv[2] = <file.py> <this1> <this2> 

class Messages():
    def info(self, msg: str, nbold: bool = True):
        print(f"[-]{' ---' if nbold else ''} {msg}")

    def problem(self, msg: str, nbold: bool = True):
        print(f"[!]{" ---" if nbold else ''} {msg}")

    def warning(self, msg: str, nbold: bool = True):
        print(f"[!]{' ---' if nbold else ''} {msg}")

# set Messages to global usage
msg = Messages()

def arg(arg_n: int) -> str:
    try:
        return sys.argv[arg_n]
    except IndexError as e:
        return None

def check_pkg_struct(pkg_name: str):
    pkg_file = f"{pkg_name}/pypack_package.toml"
    
    # check dir is exists
    if not (os.path.isdir(pkg_name)):
        msg.problem("Directory not exists!")
        sys.exit(0)

    # check package toml exists
    if not os.path.exists(pkg_file):
        msg.problem("pypack_package.toml is not exists!")
        sys.exit(0)

def readToml(packageDir: str):
    d = dict()

    # check pypack_package.toml's syntax
    try:
        with open(f"{packageDir}/pypack_package.toml", "rb") as f:
            d = tomllib.load(f)

    except tomllib.TOMLDecodeError as e:
        msg.problem(f"Something is wrong in pypack_package.toml:")
        print(e)
        sys.exit(0)

    except:
        msg.problem(f"Something went wrong in pypack_package.toml checking!")
        sys.exit(0)


    # req
    global pkg_name
    global pkg_dsc 
    global pkg_ver 
    global pkg_crea 
    global pkg_pyver

    # not req
    global pkg_main_file
    global pkg_pypi

    # check the variables
    try:
        pkg_name = d["info"]["Name"]
        pkg_dsc  = d["info"]["Description"]
        pkg_ver  = d["info"]["Version"]
        pkg_crea = d["info"]["Creator"]
        pkg_pyver= d["info"]["Python_version"]

    except KeyError as e:
        msg.problem(f"{e} is not definied in Package.toml!")
        sys.exit(0)

    except:
        msg.problem(f"Something went wrong in Package.toml checking!")
        sys.exit(0)

    # check pypi-depends definied or not
    if d.get("info").get("pypi_depends") != None:
        pkg_pypi = d.get("info").get("pypi_depends")
    else: pkg_pypi = None

    # check Main_file definied or not
    if d.get("info").get("Main_file") != None:
        pkg_main_file = d.get("info").get("Main_file")
    else: pkg_main_file = None

    return \
        pkg_name, \
        pkg_dsc, \
        pkg_ver, \
        pkg_crea, \
        pkg_pyver, \
        pkg_pypi, \
        pkg_main_file

# package managment

def build_handler():
    arg2 = arg(2)

    # check argument 1 its even definied
    if arg2 == None:
        msg.problem("Provide a directory to package!")
        sys.exit(0)

    # striping away the last slash
    if arg2.endswith("/"): arg2 = arg2.removesuffix("/")

    # check details in the package structure
    check_pkg_struct(arg2)

    # logging
    msg.info(f"Packaging: {arg2}")
    msg.info(f"Checking {arg2}/pypack_package.toml...", False)
    name, dsc, ver, crea, pyver, pypi, pkg_main_file = readToml(arg2)

    msg.info("Extracted information: ", False)
    print(f"Name: {name}")
    print(f"Description: {dsc}")
    print(f"Version: {ver}")
    print(f"Creator: {crea}")
    print(f"Required Python version: {pyver}")
    if pypi != None: print(f"Required PyPi packages: "); print(pypi)
    if pkg_main_file != None: print(f"Main file: {pkg_main_file}")

    try:
        shutil.make_archive(f"{name}_{ver}", 'zip', arg2)

    except:
        msg.problem("Something is happend during the archiveing!")
    
    msg.warning(f"Package: {arg2} -> {name}_{ver}.zip")
    msg.warning(f"Now its ready to run! pypack run {name}_{ver}.zip", False)

# TODO: nezd at
def run_handler():
    arg2 = arg(2)

    # check argument 1 its even definied
    if arg2 == None:
        msg.problem("Provide a package file to run!")
        sys.exit(0)

    # check the package exists
    if not os.path.exists(arg2):
        msg.problem("The package not exists!")
        sys.exit(0)

    arg2_unziped = arg2.rstrip(".zip")

    # check we already unpackaged it
    if os.path.exists(arg2_unziped):
        msg.info(f"Skipping unpacking.", False) 

    else:
        msg.info(f"Unpacking: {arg2}...")
        shutil.unpack_archive(arg2, arg2.strip(".zip"))
        msg.info(f"Done unpacking...", False)

    msg.info("Checking pypack_package.toml...", False)
    check_pkg_struct(arg2_unziped)
    name, dsc, ver, crea, pyver, pypi_pkgs, pkg_main_file = readToml(arg2_unziped)

    if pkg_main_file == None:
        pkg_main_file = "main.py"

    # create a venv for it
    pkg_venv = f"{arg2_unziped}_venv"
    if os.name == "nt": 
        python_exe = os.path.join(pkg_venv, "Scripts", "python.exe")
    else:
        python_exe = os.path.join(pkg_venv, "bin", "python")

    if not os.path.isdir(pkg_venv):
        msg.info(f"Creating venv: {pkg_venv}", False)
        venv.create(pkg_venv, with_pip=True)

        if pypi_pkgs != None:
            msg.info("Installing packages to the venv", False)
            for i in pypi_pkgs:
                subprocess.run([f"{python_exe}", "-m", "pip", "install", f"{i}"])

    subprocess.run([f"{python_exe}", f"{arg2_unziped}/{pkg_main_file}"])

def clear_handler():
    arg2 = arg(2)

    # check the arg2
    if arg2 == None:
        msg.problem("Provide a pypack_package.toml project!")
        sys.exit(0)

    # check its exists
    if not (os.path.isdir(arg2)):
        msg.problem("Directory not exists!")
        sys.exit(0)

    msg.info(f"Clearning out: {arg2}")
    shutil.rmtree(arg2)
    shutil.rmtree(f"{arg2}_venv")


def phelp():
    print("help placehorder")
    sys.exit(0)

def main_handler():
    argc = len(sys.argv)
    # argument cheat sheet
    # <file.py> <1> <2>
    if not argc > 1 or arg(1) == "help": phelp()

    elif arg(1) == "build":
        build_handler()

    elif arg(1) == "run":
        run_handler()

    elif arg(1) == "clear":
        clear_handler()

    else: msg.warning(f"Unknown command: {arg(1)}"); phelp()

if __name__ == "__main__": main_handler()