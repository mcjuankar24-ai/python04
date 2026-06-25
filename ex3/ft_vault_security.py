#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_vault_security.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/08 15:58:29 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/08 16:24:46 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def secure_archive(filename: str,
                   action: str = "read",
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(filename, "r") as f:
                data: str = f.read()
            return True, data

        elif action == "write":
            with open(filename, "w") as f:
                f.write(content)
            return True, "Content successfully written to file"

        else:
            return False, "Invalid action"

    except Exception as error:
        return False, str(error)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "read"))

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", "read"))

    print("Using 'secure_archive' to read from a regular file:")

    # We must have this file created in order to work
    ok, data = secure_archive("test_file.txt", "read")
    print((ok, data))

    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_file.txt", "write", data))


if __name__ == "__main__":
    main()
