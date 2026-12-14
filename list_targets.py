#!/bin/python3
"""
Module to list supported boards for arm-image-installer.
"""

import os
import pprint
import re

def printboards(boards):
    """
    Format and print the list of boards.
    """
    print(f"{re.sub(r"'|[)]|[(]|^ ", '', pprint.pformat(f'{boards}', width=80))}\n")

os.chdir("boards.d")

allwinner = ""
am625 = ""
qcom = ""
rk3xxx = ""
other = ""

for entry in sorted(os.listdir('.')):

    if os.path.islink(entry):
        real_path = os.path.realpath(entry)
        base_name = os.path.basename(real_path)
        if 'AllWinner' == base_name:
            allwinner += f"{entry} "
        elif 'am625' == base_name:
            am625 += f"{entry} "
        elif 'qcom' == base_name:
            qcom += f"{entry} "
        elif base_name.startswith('rk3'):
            # all rk3* SoCs (rk3xxx, rk35xx, ...) are Rockchip devices
            rk3xxx += f"{entry} "
        else:
            if entry != 'none':
                other += f"{entry} "


print("AllWinner Devices:")
printboards(allwinner)

print("TI am625 Devices:")
printboards(am625)

print("QCom Devices:")
printboards(qcom)

print("Rockchips Devices:")
printboards(rk3xxx)

print("Other Devices:")
printboards(other)
