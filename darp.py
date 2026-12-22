#!/usr/bin/env python
from __future__ import print_function, unicode_literals
##############################################################################
# Script to powercycle outlets on Raritan PDU's                              #
##############################################################################
__author__  = 'Arshia Sasson'                                                #
__date__    = '20-Dec-2026'                                                  #
__version__ = '0.0.1'                                                        #
##############################################################################
#   DATE   | VERSION |  AUTHOR  | CHANGELOG                                  #
#----------|---------|----------|--------------------------------------------#
# 26-12-18 |  0.0.1  | asasson  | Initial draft                              #
##############################################################################
#               MIT LICENSE - Copyright (c) 2026 Arshia Sasson               #
##############################################################################
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import subprocess
import re

def get_arp():
    result = subprocess.check_output(["arp", "-a"], universal_newlines = True)
    arp_table = {}
    pattern = r"^\s*(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F:-]{17})\s+"
    
    for line in result.splitlines():
        match = re.match(pattern, line)
        if match:
            ip = match.group(1)
            mac = match.group(2).lower()
            arp_table[ip] = mac
        
    return arp_table
    

def print_arp(table):
    print("{:<18} {}".format("IP Address", "MAC Address"))
    print("-"*38)
    for ip, mac in sorted(table.items()):
        print("{:<18} {}".format(ip, mac))
    

def main():
    print("================ Initial ARP Scan ================")
    before = get_arp()
    print_arp(before)
    
    input("Connect your device and press Enter to run ARP again: ")
    
    print("================ Initial ARP Scan ================")
    after = get_arp()
    print_arp(after)

    print("=================== New Devices ==================")
    new_devices = {ip:mac for ip, mac in after.items() if ip not in before}
    if new_devices:
        print_arp(new_devices)
    else:
        print("No new devices found.")

    print("================ Changed Devices =================")
    changed_devices = {ip:(before[ip], mac) for ip, mac in after.items() if ip in before and before[ip]!=mac}
    if changed_devices:
        for i,(o,n) in changed_devices.items():
            print("{}: {} -> {}".format(i,o,n))
    else:
        print("No MAC changes detected.")
    

if __name__ == '__main__':
    main()
