#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_archive_creation.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/08 11:58:15 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/25 12:19:17 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


class NoFile(Exception):
    def __init__(self, message: str = "Usage: ft_ancient_text <file>") -> None:
        super().__init__(message)


def add_character(content: str) -> str:
    lines: list[str] = content.splitlines()
    modified_lines: list[str] = []
    for line in lines:
        new_line: str = line + '#'
        modified_lines.append(new_line)
    result: str = "\n".join(modified_lines)
    print(f"{result}")
    print()
    print("---")
    return result


def save_file(content: str) -> None:
    print()
    print("Transform data:")
    print("---")
    print()
    modified = add_character(content)
    file_name: str = input("Enter new file name(or empty): ")
    if (file_name == ''):
        print("Not saving data.")
        return
    else:
        print(f"Saving data to '{file_name}'..")
        file2: typing.IO[str] = open(file_name, 'w')
        file2.write(modified)
        file2.close()
        print(f"Data saved in file '{file_name}'.")


if __name__ == "__main__":
    print("=== Cyber Archives Recovery ===")
    try:
        if (len(sys.argv) < 2):
            raise NoFile
        if (len(sys.argv) == 2):
            print(f"Accessing file '{sys.argv[1]}'")
            print("---")
            print()
        try:
            file_name = sys.argv[1]
            file: typing.IO[str] = open(sys.argv[1], "r")
            content: str = file.read()
            print(content)
            print("---")
            print()
            message = file.close()
            if (message is None):
                print(f"File '{sys.argv[1]}' closed")
            save_file(content)
        except (FileNotFoundError, PermissionError) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
    except NoFile as error:
        print(f"Error: '{error}'")
