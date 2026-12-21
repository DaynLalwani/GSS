'''
sooo note that as this is my first time dealing with indepth packet retivals and all i have noted everything and some or most of this is likely wrong DO NOT REFERENCE THIS BLOCK . 
============= PROTOCOL INFORMATION ================

Magnet link from info hash magnet:?xt=urn:btih:<40-char-hex>


find_node query to | router.bittorrent.com:6881 or dht.transmissionbt.com:6881 or router.utorrent.com:6881

Resp for nodes example
b'd2:ip6:\\a\xc3`\xceC1:rd2:id20:3\xee\xa6isQ\xffJ\xec)\xcd\xba\xab\xf2\xfb\xe3F|\xc2g5:nodes208:\x8c\xcbTl\xd6\xaeR\x90I\xf1\xf1\xbb\xe9\xeb\xb3\xa6\xdb<\x87\x84\xb9\xbb\xcd\xd8R\xb4rHV\xfeM\xa3\xc9\x967&7\xe9\x97\xa9\x8c\xeckFtc\xdf\xbct.K\xaf\xf5{W$\x00n\xd4~\t\x88W\x03#\xd1\x19(\xd6)\xd7\xc6\x9f\x1as\x15\x9e\xf43)\xfc\xf4\x89\x82\xb4U6\x1d\xc3u\xfaN\xcb\xed\x83b\x7f\xb7\x9a\x1a\xe8\xde\x1a\xe1\xa9\x87y\x8an\\d\xf6t\x81\n\xfd\r\x08-\x9a\x8a\xce;\xbf\xbd\xd7{=\xa2\x8f\xb1\x8f\xb6%\x07@p\x9dzrC\x85RM\x05\xf0t\xe0>rW~\x1a\xedk\xe0K\xc9d\x1b\x8fl\xe0\x8dPP\xad\xea\x91\xd68\x82\xdc\xd5\xc4Q\x05\xa5\xab7\xbf\xf4|\r!\xf7t\xd7\x88\x13|\xb7\x98\xc0C\xa3\x9a\xebbM\x0far\x1f\x94`\x9b\xa5e1:t2:t11:y1:re'

d-> start of dict , to be removed
2: ->len of key 
ip -> the key 
6: len of value
\\a\xc3`\xceC -> value can dir be extracted ...

extracction , find all the : and deal wid it from there

==================================================='''

import asyncio
import socket
import os
import struct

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
            print(f"Resp from {serveraddr} : {data} , {chr(data[2])} \n")
            data  = data[1:]

            datapeices = []
            luseddigit = -1
            for i in range(0,len(data)):
                if str(chr(data[i])) == ":" and chr(data[i-1]).isdigit():
                    blen = ""
                    x = i-1
                    while  x >=0 and chr(data[x]).isdigit() and luseddigit <= x:
                        x -= 1
                    tds = data[x+1:i]
                    for y in tds:
                        blen += chr(y)
                    if blen != "":
                        dp = (data[i+1:i+int(blen)+1])
                        luseddigit = i+int(blen)+1
                        datapeices.append(dp)

            for x in range(len(datapeices)):
                if datapeices[x] == b'nodes':
                    print(datapeices[x+1],"\n \n \n")
                    nodes = datapeices[x+1]
                    for i in range(0,len(nodes),26):
                        nodeid,ip_raw,port = struct.unpack("!20s4sH" , nodes[i:i+26])
                        ip = socket.inet_ntoa(ip_raw)
                        print(f"{ip}:{port}")

        except Exception as e:
            print(e)
get_peers()
