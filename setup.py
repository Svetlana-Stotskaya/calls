#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name = "calls",
    version = "0.0.1",
    packages = find_packages("."),
    scripts = ["bin/calls.py"],
    url = "https://github.com/Svetlana-Stotskaya/calls",
    license = "Apache-2.0",
    author = "Svetlana Stotskaya",
    author_email = "stotskaya.syu@edu.spbstu.ru",
    description = "Программа, позволяющая записывать контакты и адреса в адресную книгу, хранить, изменять и удалять их.",
    include_package_data = True,
    install_requires = ["argparse", "json"]
)
