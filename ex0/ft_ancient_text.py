#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_ancient_text.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/05 17:55:49 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/25 12:17:56 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


class NoFile(Exception):
    def __init__(self, message: str = "Usage: ft_ancient_text <file>") -> None:
        super().__init__(message)


class TooManyArguments(Exception):
    def __init__(self, message: str = "Too many arguments. Arguments number"
                                      "should be 2.") -> None:
        super().__init__(message)


if __name__ == "__main__":
    print("=== Cyber Archives Recovery ===")
    try:
        if (len(sys.argv) < 2):
            raise NoFile
        if (len(sys.argv) == 2):
            print(f"Accessing file '{sys.argv[1]}'")
        if (len(sys.argv) > 2):
            raise TooManyArguments
        try:
            file_name: str = sys.argv[1]
            file: typing.IO[str] = open(file_name, "r")
            print("---\n")
            print(file.read())
            print("---")
            message = file.close()
            if (message is None):
                print(f"File '{sys.argv[1]}' closed")
        except (FileNotFoundError, PermissionError) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
    except NoFile as error:
        print(f"{error}")
