@echo off
rem Windows 版假 CLI（無 WSL 時 test 用；POSIX 走同名無副檔名 sh）
python "%~dp0fake_cli.py" claude %*
