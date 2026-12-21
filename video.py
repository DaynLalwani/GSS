'''
sooo note that as this is my first time dealing with indepth packet retivals and all i have noted everything and some or most of this is likely wrong DO NOT REFERENCE THIS BLOCK . 
============= PROTOCOL INFORMATION ================

Magnet link from info hash magnet:?xt=urn:btih:<40-char-hex>


find_node query to | router.bittorrent.com:6881 or dht.transmissionbt.com:6881 or router.utorrent.com:6881



==================================================='''

import asyncio
import socket
import os

avail_node_find_url = ["router.bittorrent.com:6881" , "dht.transissionbt.com:6881" , "router.utorrent.com:6881"]
selected_node_find_url = "router.bittorrent.com"
selected_node_find_port = "6881"
nodeid = os.urandom(20) 
infohash_placeholder = bytes.fromhex("9df652ef1eaa93fe2fb8b58d40b351cd346e3525") #Jon wick i think
placehodler_query = b"d1:ad2:id20:"+nodeid+b"9:info_hash20:"+infohash_placeholder+b"e1:q9:get_peers1:t2:t11:y1:qe"


def get_peers():
    with socket.socket(socket.AF_INET , socket.SOCK_DGRAM) as sock:
        sock.settimeout(10)

        try:
            sock.sendto(placehodler_query , (selected_node_find_url , int(selected_node_find_port)))
            data , serveraddr = sock.recvfrom(4096)
            print(f"Resp from {serveraddr} : {data}")
        except Exception as e:
            print("Error : ",e)


get_peers()
