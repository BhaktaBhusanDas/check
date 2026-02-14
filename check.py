import sys, time, urllib.request, urllib.error, socket
for u in sys.argv[1:]:
    t=time.time()
    try:
        r=urllib.request.urlopen(u,timeout=5)
        print(u, r.getcode(), round(time.time()-t,3))
    except urllib.error.URLError as e:
        err = getattr(e,'reason',e)
        if isinstance(err, socket.gaierror): print(u, "DNS lookup failed", err)
        else: print(u, "ERR", err)