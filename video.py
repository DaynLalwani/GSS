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


GET .TORRENT From IPs

COntact via TCP , Bittorrent handshake , BEP10 and BEP9 handshakes

BIttorrent handshake

0 -> b"19" 
1...19 -> b"BitTorrent protocol"
20...27 -> b"0000000" 8x0 s , nothing here ig
28...47 _>infohash
48...67(:/) ->peerid


QUERY 2 : EP10

0..4 _> length of packet
4..5 -> 0x14 for protocol i think
5...6 -> 0x00 anagin for handshake i thkn
the rest is a bencoded dict with certain params

==================================================='''

import asyncio
import socket
import os
import struct
from concurrent.futures import ThreadPoolExecutor
import threading
import time

avail_node_find_url = ["router.bittorrent.com" , "dht.transmissionbt.com" , "router.utorrent.com"]
selected_node_find_url = "router.bittorrent.com"
selected_node_find_port = "6881"
nodeid = os.urandom(20) 
infohash_placeholder = bytes.fromhex("def7006974f228ca39c44c806a0fb839a0469c97") #Linux iso :)

placehodler_query = b"d1:ad2:id20:"+nodeid+b"9:info_hash20:"+infohash_placeholder+b"e1:q9:get_peers1:t2:t11:y1:qe"

to_search_for_vals = [("router.bittorrent.com","6881")]

multithreadding_batch_size = 8
per_req_batch_size = 32

max_depth = 5000
def get_values_or_something(peer_ipport,ipportlist,output_list):
    with socket.socket(socket.AF_INET , socket.SOCK_DGRAM) as sock:
        sock.settimeout(1)
        
        d_recv_list = []
        try:
            for ip,port in ipportlist:  
                sock.sendto(placehodler_query , (ip , int(port)))

            timeout = time.monotonic()+ 3.0

            while True:
                left = timeout - time.monotonic()
                if left < 0:
                    break
                try:
                    d , serveraddr = sock.recvfrom(4096)
                    d_recv_list.append(d)
                except socket.timeout:
                    break
                except Exception as e:
                    print(e)

            sock.close()
            for data in d_recv_list:
                tr = []
                cl = []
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
                        nodes = datapeices[x+1]
                        for i in range(0,len(nodes),26):
                            rnodeid,ip_raw,port = struct.unpack("!20s4sH" , nodes[i:i+26])
                            ip = socket.inet_ntoa(ip_raw)
                            tr.append((ip,port))
                            peer_ipport.append((ip,port))
                    if datapeices[x] == b'values':
                        clients = datapeices[x+1]
                        for i in range(0,len(clients) - 5,6):
                            #print("CLIENT FOUND WEE WOO ")
                            ipr,port = struct.unpack("!4sH",clients[i:i+6])
                            ip = socket.inet_ntoa(ipr)
                            cl.append((ip,port))

                
                output_list.append([tr,datapeices,data,cl])

        
        except Exception as e:
            print((str(e)+"\n") if str(e) != "timed out" else "" , end= "")
        return [[] , [] , [] , []]
        


ud = []
udp = []
def get_peers():
    peer_ipport = []
    clients = []
    searched = 0

    i = 0
    while i <= len(to_search_for_vals)-1:
        batch_size_current = per_req_batch_size if (multithreadding_batch_size * per_req_batch_size ) < len(to_search_for_vals) else 1
        optl = []
        cv = to_search_for_vals[i]
        threads = {}

        for thread_no in range(multithreadding_batch_size if multithreadding_batch_size < len(to_search_for_vals) else len(to_search_for_vals)):
            try:
                cvn = to_search_for_vals[i:i+batch_size_current]
                i += batch_size_current
            except Exception as e:
                cvn = [cv]
                i +=1
            threads[thread_no] = threading.Thread(target=get_values_or_something , args=(peer_ipport,cvn,optl))
            threads[thread_no].start()


        for th in threads:
            threads[th].join()

        #opt = get_values_or_something(peer_ipport,i[0],i[1])
        for opt in optl:
            tr,q,w,cl = opt[0] , opt[1] , opt[2] , opt[3]
            clients.extend(cl)
            ud.append(w)
            udp.append(q)
            for trv in tr:
                insearch = False
                for x in to_search_for_vals:
                    if trv[0] == x[0]:
                        insearch = True
                if not insearch:
                    to_search_for_vals.append(trv)
                searched +=1
        
        print(f"\r\033[K Searched [{i-1}/{max_depth}] nodes . Found : {str(len(clients))} clients ", end="",flush=True)
        if i > max_depth:
            break

    with open("tempout.txt","w") as file:
        file.write(str(ud))
    with open("tempoutp.txt" , "w") as file:
        file.write(str(udp))

    print(clients)
    print("\n \n \n FOUND PEERS : ",len(clients))

    rval = None
    for x in clients:
        if rval:
            break
        try :
            with socket.create_connection((x[0] , x[1]) , timeout=2) as link:

                def recv_all(sock,chunk_size = 4096):
                    data = bytearray()
                    while True:
                        try:
                            chunk = sock.recv(chunk_size)
                            if not chunk:
                               break
                            data.extend(chunk)
                        except socket.timeout :
                            break
                    return (bytes(data)) 


                def extract_BEP10_part(data) -> dict:
                    try :
                        import bencodepy
                        bittorrent_offset = 68
                        woheader = data[bittorrent_offset:]
                        length_of_thing = woheader[:4]
                        len_payload = 0
                        len_payload += int(length_of_thing[0]) * (256**3)
                        len_payload += int(length_of_thing[1]) * (256**2)
                        len_payload += int(length_of_thing[2]) * (256**1)
                        len_payload += int(length_of_thing[3]) 
                        cont = woheader[4:len_payload+4]
                        content = bencodepy.decode(cont[2:])

                        size = int(content[b"metadata_size"])
                        ut_metadata = content[b'm'][b'ut_metadata']
                        return size,ut_metadata
                        print("CONTENT -------------- \n " , content , "\n ----------------------" )
                        
                    except Exception as e:
                        print("Bencode decode error : ",e)
                        return
                    
                #Bit Torrent Handshake
                query1 = b"\x13" + b"BitTorrent protocol" + b"\x00\x00\x00\x00\x00\x10\x00\x00" + infohash_placeholder + nodeid

                link.sendall(query1)
                
                Bittorrent_Handshake = recv_all(link)
                if not Bittorrent_Handshake:
                    continue

                size_metadata  , ut_metadata = extract_BEP10_part(Bittorrent_Handshake)

                if not size_metadata or not ut_metadata:
                    continue

                def get_torrent_file_part(size_metadata , ut_metadata , piece , link):
                    payload = ((f"d8:msg_typei0e5:piecei{piece}ee").encode("ascii"))
                    header = struct.pack("!IBB" , 2+ len(payload) , 20 , ut_metadata)
                    link.sendall((header+payload))

                pices_req = size_metadata/16384
                if pices_req > (pices_req//1):
                    pices_req =int( pices_req//1 + 1.0)

                print("-----------------------------.torrent file---------------------")
                for pcno in range(0,pices_req):
                    get_torrent_file_part(size_metadata,ut_metadata,pcno,link)
                    print(link.recv(17000))

                break
                
        except socket.timeout:
            continue
        except Exception as e:
            print("Error :",e)

get_peers()
