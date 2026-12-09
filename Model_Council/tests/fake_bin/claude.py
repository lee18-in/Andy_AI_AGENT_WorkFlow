"""Windows 用假 claude（無 WSL）：council.bin_argv 遇 .py 以 python 直跑，免經 cmd.exe 拆壞多行參數。"""
import os
import runpy
import sys

sys.argv = [sys.argv[0], "claude"] + sys.argv[1:]
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fake_cli.py"), run_name="__main__")
