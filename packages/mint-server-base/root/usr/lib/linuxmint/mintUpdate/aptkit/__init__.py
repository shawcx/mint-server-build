"""Headless placeholder for aptkit, private to mintUpdate.

aptUpdater.py imports aptkit at load time, but only the Update Manager GUI
uses it; mintupdate-cli calls apt-get. The real package needs GTK and runs a
root D-Bus daemon, so mint-server-base ships this instead. It is found first
because the script directory leads sys.path.
"""
