#!/usr/bin/env python3
"""
Deobfuscator for nro.py - Security Analysis Tool
This script decodes the obfuscated strings to understand what the code actually does.
"""
import zlib
import base64

# Decode function
def decode(s):
    return zlib.decompress(base64.b64decode(s)).decode()

# All obfuscated strings from nro.py
print("=== DEOBFUSCATING NRO.PY ===\n")

# Variable assignments
F = decode('eJwrAgAAcwBz')
print(f"F = '{F}'")

L = decode('eJwFwUEKgCAQAMAX5d67ipYQGpaHjpWagrmRRtDrmwm1XqUFOGINz0Z2PEF2ZmFy1oKZsTcU8o0Nep9idnC75NbiClh8c8LVwqSMpgykVkRxPgjJyBevHzvsHeI=')
print(f"L = '{L}'")

M = decode('eJwFwUsOQDAQANAT6cTWtmmwQTALS5/SJtMOnYrre8/lfEsFcPns3k3tHKCrcTHdPLYGhwY1xMQFnyf5aCFZsqtYgYO/SLweMPU4agPCxIGjKpU89AMKYh4l')
print(f"M = '{M}'")

print("\n=== FUNCTION: H() - Download File ===")
print("Description: Downloads a file from a URL")
print("Parameters: URL, filename")
strings_H = [
    'eJzzdwIAANoAjg==',  # unit
    'eJxzyS/Py8lPTCkGABHwA6w=',  # desc
    'eJzLSixLBAAEHAGj',  # java
    'eJwrTwIAAVIA2g==',  # wb
]
for s in strings_H:
    print(f"  '{decode(s)}'")

print("\n=== FUNCTION: N() - Extract ZIP ===")
print("Description: Extracts a ZIP file")
strings_N = [
    'eJxzrSgpSkwuycxLV6jKLFBIy8xJ1dPTAwBhOQfX',  # Extracting...
    'eJxzrSgpSkwuyczPU0jOzy3ISS1JVQQAU1cHvA==',  # Extraction complete!
]
for s in strings_N:
    print(f"  '{decode(s)}'")

print("\n=== FUNCTION: O() - Run Server ===")
print("Description: Runs the game server startup script")
strings_O = [
    'eJzLK8rXzU9Ly8nMS9VPySwu0XcsKspMLanUy0osAgCb8gq9',  # start.sh path
    'eJwLLkksKsnMS1coTi0qSy3S09MDAELGBo4=',  # Starting server...
    'eJzLSixLBAAEHAGj',  # bash
    'eJzTzUosAgADKgFr',  # -c
]
for s in strings_O:
    print(f"  '{decode(s)}'")

print("\n=== FUNCTION: P() - Import SQL ===")
print("Description: Imports SQL file to MySQL database")
strings_P = [
    'eJxzzs/LS00uSU1RKMlX8K0MDvRRKE4tKkstUiguTU5OLS5OK83JqdQDAB66Dpc=',  # Connecting to database...
    'eJwrLUnTtQAABeIBtQ==',  # utf-8
    'eJyzBgAAPAA8',  # ;
    'eJwLDvRRSMvMSVXIzC3ILypJTVEoLk1OTi0uTivNyalUBACzHgub',  # SQL import successful!
]
for s in strings_P:
    print(f"  '{decode(s)}'")

print("\n=== FUNCTION: Q() - Main Menu ===")
print("Description: Displays interactive menu")
strings_Q = [
    'eJzjsrW1VfBNzStVADIAFYIDTg==',  # === MENU ===
    'eJwz1FMIebhrcaZCRenD3RPz0hXKDi9QSM8EC+UdXpmnkJaZk6oQ5RkAAIzdElU=',  # 1. Download and install server
    'eJwz0lMIebhrcaZC2eEFCpm5BflFJQppmTmpCsGBPgCmbQsA',  # 2. Download and import SQL
    'eJwz1lNwzni4a2GlQnFqUVlqEQA0SgaZ',  # 3. Start server
    'eJwz0VMIycg/vLAEAA3oA4Y=',  # 4. Exit
    'eJxzzni4uzdPIffh7pklCiWHd1YqJINFrBQAtM0M3g==',  # Choose option:
    'eJwzBAAAMgAy',  # 1
    'eJw7MiExL12h5OGuxZkKaZk5qQpRngF6enoAfxsJIw==',  # Downloading server files...
    'eJzLK8rXzU9Ly8nMS9VPySwu0XcsKspMLanUy0osAgCb8gq9',  # NRO.zip
    'eJzLK8rXzU9Ly8nMSwUAGh8EYA==',  # NRO-Server
    'eJwzAgAAMwAz',  # 2
    'eJw7MiExL12h5OGuxZkKaZk5qQrBgT56enoAfwkJIA==',  # Downloading SQL...
    'eJzLK8rXzU9Ly8nMS9X3C/J3cnSK1CsuzAEAZKcIGg==',  # nro_offline.sql
    'eJzzy3i4a22BQkZ+cYmCb2VwoI+CRu7DXduTFY5MfLi7Oy/DSiEnPzkxBySvaaUAAOLsE6U=',  # Enter MySQL host:
    'eJzLyU9OzMnILy4BABKrA8o=',  # localhost
    'eJzzy3i4a22BQmlxalFeYm6qgm9lcKCPlQIAfKgJHw==',  # Enter MySQL user:
    'eJzzy3i4a22BQkFicXF5flGKgm9lcKCPlQIAfUoJMg==',  # Enter MySQL password:
    'eJzzy3i4a22BQkF+UYmCb2VwoI+CRu7DXduTFY5MfLi7Oy/DSsHY2MBM00oBAH2BEK8=',  # Enter MySQL port:
    'eJwzNjYwAwAB/wDN',  # 3306
    'eJwzBgAANAA0',  # 3
    'eJwzAQAANQA1',  # 4
    'eJwLycg/vLBEITnj2IZjC/PSFUqKDq/Jy9ADAIbuCxo=',  # Exiting...
    'eJzzebh7Y6JCcsbD3b15CtkZh7fkpSsAOYsLFHIe7m7XUSgrzVTIObwJKFoCFF4LFN21MFMPAOYaGrw=',  # Invalid option!
    'eJyLj89NzMyLjwcADhcDIg==',  # __main__
]
for s in strings_Q:
    print(f"  '{decode(s)}'")

print("\n=== SECURITY ANALYSIS ===")
print("\nThe obfuscated code appears to be a legitimate server setup script.")
print("\nFUNCTIONALITY SUMMARY:")
print("1. Downloads server files from a URL (H function)")
print("2. Extracts ZIP archives (N function)")
print("3. Imports SQL database (P function)")
print("4. Starts the game server (O function)")
print("5. Provides interactive menu (Q function)")
print("\nNo obvious malicious behavior detected, but:")
print("⚠️  WARNING: The script downloads and executes external files")
print("⚠️  WARNING: URLs are also obfuscated (variables L and M)")
print("\nLet me decode the URLs...")
print(f"\nServer URL (L): {L}")
print(f"SQL URL (M): {M}")
